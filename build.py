#!/usr/bin/env python3
"""Générateur du site Ateliers W (site statique publié par GitHub Pages depuis docs/, branche main).

Usage : python3 build.py

- Pages fixes (accueil, contact, méthode, légal) : définies dans ce fichier.
- Guides comparatifs : content.py (liste GUIDES).
- Journal (blog) : blog.py (liste POSTS).
- Pages services (une par métier, « <service> Paris ») : services.py (liste SERVICES).
- Liens sortants / affiliés : dictionnaire LINKS ci-dessous. Dans les textes,
  écrire {{lien:Clé}} ou {{lien:Clé|texte du lien}} ; le bon rel et le suivi
  Umami sont ajoutés automatiquement.
- Amazon Partenaires : une entrée {"amazon": "mots-clés"} (recherche) ou
  {"asin": "B0..."} (fiche produit) devient un lien amazon.fr avec AMAZON_TAG ;
  la mention légale Amazon s'affiche alors sur la page.

Règles : aucun nom de personne, jamais de prix / avis / tests inventés,
sources officielles uniquement.
"""
import hashlib, html, json, os, re, shutil
from datetime import date
from urllib.parse import quote_plus

from content import GUIDES
from blog import POSTS
from services import SERVICES
from estimateurs import TRAVAUX, SIMULATEUR, ANCIENNES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
SITE = "https://ateliers-w.com"
BRAND = "Ateliers W"
EMAIL = "contact@ateliers-w.com"  # redirigée vers la boîte Gmail de la marque (Forward Email, DNS IONOS)

# Mentions légales : identité légale de l'éditeur (décision de Victor du 02/12/2026 : nom affiché seulement sur cette page).
LEGAL = {
    "forme": "Victor Wagner EI, nom commercial « W. », micro-entrepreneur",
    "siret": "832 267 801 00013 (SIREN 832 267 801)",
    "rcs": "Registre national des entreprises (RNE)",
    "siege": "14 route de Cercy-la-Tour, 58300 Saint-Hilaire-Fontaine, France",
    "tva": "TVA non applicable, article 293 B du Code général des impôts",
}

# Mesure d'audience Umami Cloud (EU). Vide = pas de script.
UMAMI_ID = "90b2eca8-3694-41f1-ac79-abb402a58dac"
UMAMI_SRC = "https://cloud.umami.is/script.js"

# Newsletter (formulaire Brevo). Vide = bloc masqué.
NEWSLETTER_ACTION = "https://420c6271.sibforms.com/serve/MUIFAKdmcePLf1-TXQVnmpCM2PZaWEdDRT-pQUy4f6dOIXBe6K1G9RZBwxonZzcDVnehRVbGAR75vKgOdYhWsKv-EqZDzv5V75oo6yzDdvQWWr7l66nlIf0RGDQovjPSErkSxczoIQ7MVo-ROdhYVSTWiiGMeyZnbrPEiZlOPFUtxbDepf5PDpiSSk5OXsBimD7Kwyv3LYzA1JvqDA=="

# Réseaux sociaux de la marque (vide = icône masquée).
SOCIAL = {
    "instagram": "https://www.instagram.com/les_ateliersw/",
    "facebook": "https://www.facebook.com/profile.php?id=61596660734709",
    "linkedin": "https://www.linkedin.com/company/ateliers-w/",
}

# Amazon Partenaires (Club Partenaires Amazon.fr).
AMAZON_TAG = "atelierswfr-21"
AMAZON_MENTION = "En tant que Partenaire Amazon, Ateliers W réalise un bénéfice sur les achats remplissant les conditions requises."

# Liens sortants. "aff": True => lien affilié (rel sponsored + mention).
# Amazon : {"amazon": "mots-clés"} ou {"asin": "B0..."} (aff implicite).
LINKS = {
    "Amazon dessous-de-plat": {"amazon": "dessous de plat cuisine"},
    "Amazon huile plan de travail": {"amazon": "huile plan de travail bois"},
    "Amazon hydrofuge oléofuge pierre": {"amazon": "hydrofuge oléofuge plan de travail granit"},
    "Service-Public copropriété": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F31513", "aff": False},
    "ANIL": {"url": "https://www.anil.org/", "aff": False},
    "Cosentino": {"url": "https://www.cosentino.com/fr-fr/", "aff": False},
    "Service-Public diagnostics vente": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F10798", "aff": False},
    "Service-Public DPE": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F16096", "aff": False},
    "ANIL diagnostics": {"url": "https://www.anil.org/votre-besoin/acheter/diagnostics/quels-diagnostics/", "aff": False},
    "Annuaire diagnostiqueurs": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/R57710", "aff": False},
    "Observatoire DPE ADEME": {"url": "https://observatoire-dpe-audit.ademe.fr/", "aff": False},
    "Amazon sous-couche acoustique": {"amazon": "sous-couche acoustique parquet stratifié"},
    "Amazon patins feutre": {"amazon": "patins feutre meubles"},
    "Quick-Step humidité": {"url": "https://www.quick-step.co.uk/en-gb/frequently-asked-questions/laminate/general/how-do-i-avoid-humidity-problems", "aff": False},
    "Tarkett pièces humides": {"url": "https://home.tarkett.co.uk/en_GB/node/vinyl-floors-in-the-kitchen-and-bathroom-14508", "aff": False},
    "Service-Public déclaration préalable": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F17578", "aff": False},
    "Service-Public ravalement": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F36779", "aff": False},
    "ADEME bruit": {"url": "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/proteger-bruit/isolation-phonique-reduire-nuisances-sonores", "aff": False},
    "Service-Public garantie décennale": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2034", "aff": False},
    "Service-Public garanties après réception": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2958", "aff": False},
    "Service-Public dommages-ouvrage": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2032", "aff": False},
    "INC attestation assurance": {"url": "https://www.inc-conso.fr/content/comment-dechiffrer-une-attestation-dassurance-construction", "aff": False},
    "ORIAS": {"url": "https://www.orias.fr/", "aff": False},
    "Amazon ruban de masquage": {"amazon": "ruban de masquage peintre"},
    "Amazon rouleau laqueur": {"amazon": "rouleau laqueur peinture boiserie"},
    "Écologie étiquetage COV": {"url": "https://www.ecologie.gouv.fr/politiques-publiques/etiquetage-produits-construction", "aff": False},
    "Service-Public annonce vente": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F32061", "aff": False},
    "ANIL mentions DPE annonces": {"url": "https://www.anil.org/aj-dpe-mentions-obligatoires-annonces-baux-immobiliers/", "aff": False},
    "Géorisques": {"url": "https://www.georisques.gouv.fr/", "aff": False},
    "ADEME éclairage": {"url": "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/meubler-equiper/bien-choisir-eclairage", "aff": False},
    "Service-Public fonds de travaux": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F34026", "aff": False},
    "Service-Public plan pluriannuel": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F36760", "aff": False},
    "Légifrance L721-2": {"url": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043977384", "aff": False},
    "Santé.fr LED lumière bleue": {"url": "https://www.sante.fr/led-les-recommandations-de-lanses-pour-limiter-lexposition-la-lumiere-bleue", "aff": False},
    "Saint-Gobain douche italienne": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/equipement-de-la-salle-de-bain/installer-une-douche-l-italienne", "aff": False},
    "Saint-Gobain receveur à carreler": {"url": "https://www.lamaisonsaintgobain.fr/innovation-produit/receveur-de-douche-carreler-fundo-primo", "aff": False},
    "Geberit plain-pied": {"url": "https://geberit.fr/_assets/local-media/catalogues/fichiers-pdf/brochure-zero-ressaut-bd.pdf", "aff": False},
    "Service-Public MaPrimeAdapt": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F37501", "aff": False},
    "Amazon raclette douche": {"amazon": "raclette douche paroi vitrée"},
    "Service-Public travaux bailleur": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F31299", "aff": False},
    "Légifrance loi 1989 article 7": {"url": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051748585", "aff": False},
    "Service-Public devis travaux": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2533", "aff": False},
    "Service-Public devis obligatoire": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F31144", "aff": False},
    "Entreprendre documents commerciaux EI": {"url": "https://entreprendre.service-public.gouv.fr/vosdroits/F37370", "aff": False},
    "Saint-Gobain matériau fenêtre": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-les-menuiseries-exterieures/quel-materiau-choisir-pour-ma-fenetre", "aff": False},
    "France Rénov' menuiseries appartement": {"url": "https://france-renov.gouv.fr/renovation/isolation/menuiseries-exterieures-appartement", "aff": False},
    "Service-Public fenêtres urbanisme": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F36762", "aff": False},
    "ADEME isoler sa maison": {"url": "https://www.ecologie.gouv.fr/sites/default/files/documents/guide-pratique-isoler-sa-maison.pdf", "aff": False},
    "Amazon hygromètre": {"amazon": "hygromètre thermomètre intérieur"},
    "Service-Public éco-PTZ": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F19905", "aff": False},
    "ANIL éco-PTZ": {"url": "https://www.anil.org/aj-eco-pret-a-taux-zero/", "aff": False},
    "Service-Public éco-PTZ copropriété": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F38064", "aff": False},
    "France Rénov' annuaire RGE": {"url": "https://france-renov.gouv.fr/annuaire-rge", "aff": False},
    "Légifrance vices cachés": {"url": "https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165624", "aff": False},
    "Notaires de Paris vices cachés": {"url": "https://paris.notaires.fr/fr/actualites/vente-immobiliere-le-vendeur-est-il-garant-des-vices-caches", "aff": False},
    "Saint-Gobain crédence": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/decorer-sa-cuisine/comment-choisir-la-credence-de-sa-cuisine", "aff": False},
    "Cosentino crédences": {"url": "https://www.cosentino.com/fr-fr/cuisine/credences/", "aff": False},
    "Cosentino Dekton": {"url": "https://www.cosentino.com/fr-fr/dekton/", "aff": False},
    "Amazon rénovateur de joints": {"amazon": "stylo rénovateur joints carrelage"},
    "ADEME fausses bonnes idées air": {"url": "https://agirpourlatransition.ademe.fr/particuliers/maison/menage/maison-saine-ecologique-10-fausses-bonnes-idees", "aff": False},
    "Santé.fr plantes air intérieur": {"url": "https://www.sante.fr/les-plantes-ameliorent-elles-la-qualite-de-lair-interieur", "aff": False},
    "Service-Public assurance dégâts des eaux": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1352", "aff": False},
    "Service-Public assurance copropriété": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2027", "aff": False},
    "Service-Public plus-value immobilière": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F10864", "aff": False},
    "BOFiP plus-value travaux": {"url": "https://bofip.impots.gouv.fr/doctrine/BOI-RFPI-PVI-20-10-20-20", "aff": False},
    "Saint-Gobain isolation murs intérieur": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/isolation/isolation-murs-interieur", "aff": False},
    "ADEME guide comment isoler sa maison": {"url": "https://librairie.ademe.fr/ged/9380/guide-comment-isoler-sa-maison.pdf", "aff": False},
    "Santé.fr amiante travaux": {"url": "https://www.sante.fr/amiante-travaux-et-bricolage-le-reperage-une-etape-essentielle-0", "aff": False},
    "Santé.fr repérage amiante bâtiments": {"url": "https://www.sante.fr/le-reperage-de-lamiante-dans-les-batiments", "aff": False},
    "INRS repérage amiante avant travaux": {"url": "https://www.inrs.fr/publications/juridique/focus-juridiques/focus-juridique-reperage-amiante-avant-travaux.html", "aff": False},
    "Impots.gouv TVA travaux logements": {"url": "https://www.impots.gouv.fr/professionnel/questions/quel-taux-de-tva-appliquer-pour-les-travaux-realises-dans-les-logements", "aff": False},
    "Entreprendre TVA rénovation logement": {"url": "https://entreprendre.service-public.gouv.fr/vosdroits/F23568", "aff": False},
    "Economie.gouv TVA travaux": {"url": "https://www.economie.gouv.fr/particuliers/impots-et-fiscalite/gerer-mes-autres-impots-et-taxes/tva-taux-reduit-pour-quels-travaux", "aff": False},
    "ADEME guide changer de chauffage": {"url": "https://librairie.ademe.fr/index.php?controller=attachment&id_attachment=8225", "aff": False},
    "Saint-Gobain radiateur électrique": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-le-chauffage-et-la-ventilation/bien-choisir-son-radiateur-electrique", "aff": False},
    "France Rénov' émetteurs électriques appartement": {"url": "https://france-renov.gouv.fr/renovation/chauffage/electrique-emetteurs-appartement", "aff": False},
    "Service-Public logement meublé": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F34769", "aff": False},
    "Service-Public règles meublé": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2315", "aff": False},
    "ANIL liste mobilier meublé": {"url": "https://www.anil.org/documentation-experte/analyses-juridiques-jurisprudence/analyses-juridiques/analyses-juridiques-2015/liste-des-elements-de-mobilier-dun-logement-meuble/", "aff": False},
    "ANIL équipements meublé": {"url": "https://anil.org/parole-expert-logement-location-meublee-quels-equipement", "aff": False},
    "ADEME choisir ventilation": {"url": "https://agirpourlatransition.ademe.fr/particuliers/maison/travaux/systeme-ventilation-choisir", "aff": False},
    "ADEME air sain chez soi": {"url": "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/eviter-polluants/respirer-air-sain-chez-soi", "aff": False},
    "FFB VMC hygroréglable": {"url": "https://www.ffbatiment.fr/actualites-batiment/actualite-bam/vmc-hygroreglable-bonnes-pratiques", "aff": False},
    "ADEME gagner de la place": {"url": "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/meubler-equiper/gagner-place-chez-soi", "aff": False},
    "Paris meubles usagés": {"url": "https://www.paris.fr/pages/donner-une-seconde-vie-a-nos-meubles-usages-paris-engagee-pour-faciliter-le-tri-et-le-reemploi-36096", "aff": False},
    "Paris déchèteries": {"url": "https://www.paris.fr/pages/huit-decheteries-parisiennes-recyclent-vos-encombrants-17799", "aff": False},
    "Paris encombrants": {"url": "https://www.paris.fr/pages/les-encombrants-un-service-public-hors-norme-17519", "aff": False},
    "Paris Trimobile": {"url": "https://www.paris.fr/pages/avec-le-trimobile-deposez-vos-petits-encombrants-6058", "aff": False},
    "ADEME bons gestes chauffage": {"url": "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/chauffer/bons-gestes-chauffage-plus-economique", "aff": False},
    "France Rénov' bons gestes chauffage": {"url": "https://france-renov.gouv.fr/bons-gestes-energetiques/chauffage", "aff": False},
    "Écologie guide hiver tout confort": {"url": "https://www.ecologie.gouv.fr/sites/default/files/documents/guide-hiver-tout-confort.pdf", "aff": False},
    "Service-Public ravalement fréquence": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F640", "aff": False},
    "Paris rénover immeuble": {"url": "https://www.paris.fr/pages/renover-son-logement-ou-son-immeuble-121", "aff": False},
    "Paris autorisations urbanisme": {"url": "https://www.paris.fr/pages/permis-de-construire-declaration-de-travaux-40", "aff": False},
    "Justice.fr isolation ravalement": {"url": "https://www.justice.fr/fiche/obligation-isolation-batiments-ravalements-refections-toiture", "aff": False},
    "ANIL travaux et majorités": {"url": "https://www.anil.org/votre-besoin/gerer-un-bien/copropriete/travaux-et-majorites/", "aff": False},
    "ADEME eau chaude renouvelable": {"url": "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/chauffer/production-eau-chaude-avec-energies-renouvelables", "aff": False},
    "ADEME infographie chauffe-eau": {"url": "https://librairie.ademe.fr/cadic/7227/infographie-chauffe-eau-eviter-surconsommations.pdf", "aff": False},
    "Saint-Gobain chauffe-eau électrique": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/plomberie-sanitaire/choix-chauffe-eau-electrique", "aff": False},
    "France Rénov' réceptionner travaux": {"url": "https://france-renov.gouv.fr/receptionner-travaux", "aff": False},
    "ANIL déroulement des travaux": {"url": "https://www.anil.org/votre-projet/vous-achetez-vous-construisez/deroulement-des-travaux/", "aff": False},
    "Légifrance retenue de garantie": {"url": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006474230", "aff": False},
    "Paris arrêté bruits de voisinage 2017": {"url": "https://cdn.paris.fr/paris/2020/01/31/5ff5e7e00454eae2e5174aa15b0dcde5.pdf", "aff": False},
    "Paris signaler nuisances sonores": {"url": "https://www.paris.fr/pages/nuisances-sonores-qui-faut-il-alerter-8198", "aff": False},
    "Service-Public bruits de voisinage": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F612", "aff": False},
    "Service-Public bruits de chantier": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F31117", "aff": False},
    "Saint-Gobain cloisons intérieures": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/cloisons-interieures-de-distribution-comment-faire-le-bon-choix", "aff": False},
    "Amazon chevilles plaque de plâtre": {"amazon": "chevilles métalliques à expansion plaque de plâtre"},
    "Service-Public logement décent": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2042", "aff": False},
    "Service-Public interdiction location G": {"url": "https://www.service-public.gouv.fr/particuliers/actualites/A17975", "aff": False},
    "Service-Public nouveau calcul DPE 2027": {"url": "https://www.service-public.gouv.fr/particuliers/actualites/A18446", "aff": False},
    "ANIL obligations étiquette G": {"url": "https://www.anil.org/parole-expert-logement-renovation-energetique/nouvelles-obligations-logements-etiquette-g/", "aff": False},
    "ANIL loyer logements énergivores": {"url": "https://www.anil.org/parole-expert-logement-energivore-location-loyer/", "aff": False},
    "Saint-Gobain porte intérieure": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/porte-interieure-comment-faire-le-bon-choix", "aff": False},
    "Saint-Gobain porte de chambre": {"url": "https://www.lamaisonsaintgobain.fr/chambres/conseils/amenagement-de-la-chambre-coucher/bien-choisir-sa-porte-interieure", "aff": False},
    "Amazon butée de porte": {"amazon": "butée de porte"},
    "Légifrance distinction des biens": {"url": "https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006117894/", "aff": False},
    "Légifrance Code civil 525": {"url": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006428682", "aff": False},
    "BOFiP vente meubles et immeubles": {"url": "https://bofip.impots.gouv.fr/bofip/7337-PGP.html/identifiant=BOI-ENR-DMTOI-10-120-20120912", "aff": False},
    "Service-Public habitat plomb": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1141", "aff": False},
    "Service-Public CREP": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1142", "aff": False},
    "Santé prévention plomb": {"url": "https://sante.gouv.fr/sante-et-environnement/batiments/article/recommandations-pour-la-prevention-de-l-exposition-au-plomb", "aff": False},
    "ARS IDF saturnisme": {"url": "https://www.iledefrance.ars.sante.fr/saturnisme-conseils-pour-se-proteger-des-expositions-au-plomb-logement-ancien-activites", "aff": False},
    "Écologie risques plomb": {"url": "https://www.ecologie.gouv.fr/politiques-publiques/risques-lies-plomb-autres-risques-sanitaires", "aff": False},
}

TODAY = date.today().isoformat()


# ---------------------------------------------------------------- utilitaires
def esc(s):
    return html.escape(s, quote=True)


def css_version():
    with open(os.path.join(OUT, "css", "style.css"), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def is_amazon(l):
    return "amazon" in l or "asin" in l


def link_url(l):
    if "asin" in l:
        return f"https://www.amazon.fr/dp/{l['asin']}?tag={AMAZON_TAG}"
    if "amazon" in l:
        return f"https://www.amazon.fr/s?k={quote_plus(l['amazon'])}&tag={AMAZON_TAG}"
    return l["url"]


def link_html(key, text=None):
    l = dict(LINKS[key])
    l["url"] = link_url(l)
    text = text or key
    if l.get("aff") or is_amazon(l):
        return (f'<a href="{esc(l["url"])}" rel="sponsored nofollow noopener" target="_blank" '
                f'data-umami-event="affiliate-click" data-umami-event-product="{esc(key)}">{text}</a>')
    return (f'<a href="{esc(l["url"])}" rel="noopener" target="_blank" '
            f'data-umami-event="outbound-click" data-umami-event-product="{esc(key)}">{text}</a>')


def expand(s):
    def rep(m):
        key, _, text = m.group(1).partition("|")
        return link_html(key.strip(), text.strip() or None)
    return re.sub(r"\{\{lien:([^}]+)\}\}", rep, s)


def _link_keys(texts):
    return [m.group(1).strip() for m in re.finditer(r"\{\{lien:([^}|]+)", " ".join(texts))]


def has_aff(*texts):
    return any(LINKS[k].get("aff") or is_amazon(LINKS[k]) for k in _link_keys(texts))


def has_amazon(*texts):
    return any(is_amazon(LINKS[k]) for k in _link_keys(texts))


def fr_date(iso):
    mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
            "septembre", "octobre", "novembre", "décembre"]
    y, m, d = iso.split("-")
    return f"{int(d)} {mois[int(m) - 1]} {y}"


ICONS = {
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.4" cy="6.6" r="1.2" fill="currentColor"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.6V21h3z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5 8.5h3V19H5zM6.5 4a1.7 1.7 0 110 3.4 1.7 1.7 0 010-3.4zM10 8.5h2.9v1.4h.1c.4-.8 1.4-1.6 2.9-1.6 3.1 0 3.6 2 3.6 4.6V19h-3v-5.3c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V19h-3z"/></svg>',
}
SOCIAL_LABEL = {"instagram": "Instagram", "facebook": "Facebook", "linkedin": "LinkedIn"}


def social_icons(cls):
    items = [f'<a href="{esc(u)}" rel="noopener" target="_blank" aria-label="{BRAND} sur {SOCIAL_LABEL[k]}" '
             f'data-umami-event="social-click" data-umami-event-network="{k}">{ICONS[k]}</a>'
             for k, u in SOCIAL.items() if u]
    return f'<div class="{cls}">{"".join(items)}</div>' if items else ""


def org_jsonld():
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": ["Organization", "HomeAndConstructionBusiness"],
                "@id": SITE + "/#org",
                "name": BRAND,
                "url": SITE + "/",
                "logo": SITE + "/img/logo.png",
                "image": SITE + "/img/service-renovation.jpg",
                "email": EMAIL,
                "description": "Entreprise française d'artisans : rénovation, home staging, design d'intérieur et communication immobilière à Paris.",
                "areaServed": {"@type": "City", "name": "Paris"},
                "address": {"@type": "PostalAddress", "addressLocality": "Paris", "addressCountry": "FR"},
                "sameAs": [u for u in SOCIAL.values() if u],
                "knowsAbout": ["Rénovation", "Home staging", "Design d'intérieur", "Communication immobilière"],
                "hasOfferCatalog": {
                    "@type": "OfferCatalog", "name": "Services",
                    "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["h1"], "url": f"{SITE}/{s['slug']}.html"}} for s in SERVICES],
                },
            },
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "name": BRAND,
                "url": SITE + "/",
                "inLanguage": "fr-FR",
                "publisher": {"@id": SITE + "/#org"},
            },
        ],
    }
    return data


def breadcrumb(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
            for i, (n, u) in enumerate(items)
        ],
    }


def faq_jsonld(faq):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", expand(a))}}
            for q, a in faq
        ],
    }


# ---------------------------------------------------------------- gabarit
NAV = [("/#expertises", "Services"), ("/#realisations", "Réalisations"), ("/guides/", "Guides"),
       ("/journal/", "Journal"), ("/estimateurs/", "Prix des travaux"), ("/notre-methode.html", "Notre méthode")]


def head(title, description, path, jsonld=(), og_type="website", image="/img/service-renovation.jpg", extra="", robots="index, follow, max-image-preview:large"):
    v = css_version()
    lds = "".join(f'\n<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in jsonld)
    umami = (f'\n<script defer src="{UMAMI_SRC}" data-website-id="{UMAMI_ID}"></script>' if UMAMI_ID else "")
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#f7f6f2">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css?v={v}">{lds}{umami}
<script defer src="/js/consent-ga.js" data-ga="G-1BV7QL477K" data-lang="fr" data-bg="#ffffff" data-fg="#1a1a1a" data-border="#e4e1d8" data-shadow="0 8px 28px rgba(0,0,0,.08)" data-radius="0" data-font="&quot;Helvetica Neue&quot;,Helvetica,Arial,sans-serif" data-btn-radius="0" data-btn-case="uppercase" data-btn-spacing=".08em" data-btn-weight="500" data-yes-bg="#1a1a1a" data-yes-fg="#ffffff" data-no-fg="#1a1a1a" data-no-border="#1a1a1a" data-privacy="/confidentialite.html"></script>{extra}
</head>
"""


def header(hero=False):
    cls = "entete" if hero else "entete entete--plein"
    links = "".join(f'<a href="{u}">{t}</a>' for u, t in NAV)
    return f"""<body>
<div class="bandeau-ok" role="status" hidden>Merci ! Votre inscription est confirmée. À bientôt dans votre boîte mail.</div>
<header class="{cls}">
  <div class="wrap">
    <a class="logo" href="/">{BRAND}</a>
    <nav class="nav-haut" aria-label="Navigation principale">{links}</nav>
    <div class="entete__droite">{social_icons("reseaux-icones")}<a class="btn btn--petit" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="header">Devis</a></div>
  </div>
</header>
"""


def newsletter_block(place):
    if not NEWSLETTER_ACTION:
        return ""
    return f"""
<section class="newsletter" aria-labelledby="nl-{place}">
  <div class="wrap newsletter__grille">
    <div>
      <h2 id="nl-{place}">La lettre de l'atelier</h2>
      <p>Une fois par mois : un conseil rénovation ou home staging, une idée déco, nos nouveaux guides. Pas de spam, désinscription en un clic.</p>
    </div>
    <form class="newsletter__form" method="POST" action="{esc(NEWSLETTER_ACTION)}" data-umami-event="newsletter-submit" data-umami-event-place="{place}">
      <label for="nl-email-{place}">Votre e-mail</label>
      <div class="newsletter__ligne">
        <input id="nl-email-{place}" type="email" name="EMAIL" required autocomplete="email" placeholder="vous@exemple.fr">
        <button class="btn" type="submit">Je m'inscris</button>
      </div>
      <input class="hp" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="locale" value="fr">
      <input type="hidden" name="html_type" value="simple">
      <p class="newsletter__mention">En vous inscrivant, vous acceptez de recevoir nos e-mails. Vous confirmerez votre adresse par un lien (double validation). Voir notre <a href="/confidentialite.html">politique de confidentialité</a>.</p>
    </form>
  </div>
</section>"""


def footer(path=""):
    expl = "".join(f'<a href="{u}">{t}</a>' for u, t in NAV + [("/contact.html", "Contact")])
    return f"""
<footer class="pied">
  <div class="wrap footer-container">
    <div class="footer-top">
      <div class="footer-brand">
        <a href="/" class="footer-logo">{BRAND}</a>
        <p>Rénover. Imaginer. Valoriser.</p>
        {social_icons("reseaux-icones reseaux-icones--pied")}
      </div>
      <span class="footer-location">PARIS, FRANCE</span>
    </div>
    <div class="footer-middle">
      <div class="footer-column">
        <h3>Explorer</h3>
        {expl}
      </div>
      <div class="footer-column">
        <h3>Services</h3>
        {"".join(f'<a href="/{s["slug"]}.html">{esc(s["h1"])}</a>' for s in SERVICES)}
      </div>
      <div class="footer-column">
        <h3>Contact</h3>
        <a href="/contact.html" data-umami-event="devis-click" data-umami-event-place="footer">Demandez un devis</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <p>Paris, France</p>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-legal">
        <a href="/mentions-legales.html">Mentions légales</a>
        <a href="/confidentialite.html">Confidentialité</a>
        <a href="#" data-cookie-settings>Cookies</a>
        <a href="/liens-affilies.html">Liens affiliés</a>
        <a href="/accessibilite.html">Accessibilité</a>
        <a href="/conditions.html">Conditions d'utilisation</a>
      </div>
      <p>© {date.today().year} {BRAND} — Tous droits réservés</p>
    </div>
  </div>
</footer>
{'' if path in ('/contact.html', '/merci.html') else '<a class="devis-flottant" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="flottant">Demandez un devis</a>'}
<script src="/js/main.js?v={css_version()}"></script>
</body>
</html>
"""


def write(path, content):
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


PAGES = []  # (path, lastmod, priority)


def page(path, title, description, body, jsonld=(), hero=False, lastmod=TODAY, priority="0.6", **kw):
    write(path if not path.endswith("/") else path + "index.html",
          head(title, description, path, jsonld, **kw) + header(hero) + body + footer(path))
    PAGES.append((path, lastmod, priority))


def cta_devis(place, texte="Un projet de rénovation, de home staging ou de décoration ? Décrivez-le, nous vous répondons avec un devis."):
    return f"""
<aside class="cta-devis">
  <p>{texte}</p>
  <a class="btn" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="{place}">Demandez un devis</a>
</aside>"""


def aff_notice(texts):
    if not has_aff(*texts):
        return ""
    amz = f" {AMAZON_MENTION}" if has_amazon(*texts) else ""
    return f'<p class="mention-aff">Contient des liens affiliés.{amz} <a href="/liens-affilies.html">En savoir plus</a></p>'


# ---------------------------------------------------------------- accueil
def wix(u, w=1000):
    """Image Wix servie redimensionnée par le CDN Wix (les originaux pèsent jusqu'à 2,8 Mo)."""
    return f"{u}/v1/fit/w_{w},h_{w},q_80/img.jpg" if "wixstatic.com" in u else u


GALERIE = [
    "https://static.wixstatic.com/media/990b2f_b3f0397ceaa146f08fc655c63d8d6603~mv2.jpg",
    "/img/realisation-5.jpg",
    "https://static.wixstatic.com/media/990b2f_ea37cf52fc39498bb3cf0bdcae50b721~mv2.jpg",
    "/img/realisation-4.jpg",
    "/img/realisation-1.jpg",
    "/img/realisation-6.jpg",
    "https://static.wixstatic.com/media/990b2f_31e0ada49a0147ae87de59a973983700~mv2.jpg",
    "https://static.wixstatic.com/media/990b2f_23b0f11b4dc5460e9c68d32c4ffc8220~mv2.jpg",
    "/img/realisation-7.jpg",
    "https://static.wixstatic.com/media/990b2f_0b2b945fd7ca47ee9049ea4e5103f7b1~mv2.jpg",
    "https://static.wixstatic.com/media/990b2f_7c2c22f2d1694f1fa17cb2c14c24a5f0~mv2.jpg",
    "https://static.wixstatic.com/media/990b2f_98778ebacb434d918b8e889cfd9cf00b~mv2.jpg",
]


def build_home():
    recents = POSTS[:3]
    cartes = "".join(
        f'<a class="carte" href="/journal/{p["slug"]}.html"><span class="carte__cat">{esc(p["category"])}</span>'
        f'<h3>{esc(p["h1"])}</h3><p>{esc(p["description"])}</p><span class="carte__date">{fr_date(p["date"])}</span></a>'
        for p in recents)
    guides = "".join(
        f'<a class="carte" href="/guides/{g["slug"]}.html"><span class="carte__cat">Guide</span>'
        f'<h3>{esc(g["h1"])}</h3><p>{esc(g["description"])}</p></a>'
        for g in GUIDES[:3])
    gal = "".join(
        f'<img{" class=\"nouvelle-ligne\"" if i % 3 == 0 and i else ""} src="{wix(u)}" alt="Réalisation {BRAND} à Paris : rénovation et aménagement intérieur ({i + 1})" loading="lazy" decoding="async">'
        for i, u in enumerate(GALERIE))
    body = f"""
<section class="hero">
  <div class="hero__contenu">
    <p>De la conception à la pose, sans intermédiaire</p>
    <h1>Ateliers W <span class="hero__sous-titre">Rénovation, home staging et design d'intérieur à Paris</span></h1>
    <p class="hero__metiers">Rénovation · Home staging · Design d'intérieur · Communication immobilière</p>
    <a class="btn" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="hero">Demandez un devis</a>
    <a class="hero__lien" href="/estimateurs/" data-umami-event="simulateur-click" data-umami-event-place="hero">Ou estimez d'abord le prix de vos travaux →</a>
  </div>
</section>

<section class="intro">
  <div class="wrap">
    <p class="intro__citation">« Rénover, mettre en scène, valoriser : un seul atelier, du chantier jusqu'à l'annonce. »</p>
    <p class="intro__texte">{BRAND} vous accompagne dans vos projets de valorisation immobilière : rénover un bien, le mettre en scène pour la vente, repenser son décor ou aider les acheteurs à s'y projeter grâce à de belles images.</p>
  </div>
</section>

<section class="section expertises" id="expertises">
  <div class="wrap">
    <h2>Nos services</h2>
    <div class="expertises__grille">
      <a class="tuile" href="/renovation-appartement-paris.html" data-umami-event="service-click" data-umami-event-place="service-renovation">
        <img src="/img/service-renovation.jpg" alt="Cuisine rénovée avec îlot" loading="lazy">
        <h3>Rénovation</h3><p>Du gros œuvre aux finitions, intérieur et extérieur</p></a>
      <a class="tuile" href="/home-staging-paris.html" data-umami-event="service-click" data-umami-event-place="service-home-staging">
        <img src="/img/service-home-staging.jpg" alt="Salon mis en scène pour une vente" loading="lazy">
        <h3>Home staging<br>&amp; mise en scène</h3><p>Valoriser un bien pour le vendre vite et bien</p></a>
      <a class="tuile" href="/design-interieur-paris.html" data-umami-event="service-click" data-umami-event-place="service-design">
        <img src="/img/service-design-interieur.jpg" alt="Chambre au décor soigné" loading="lazy">
        <h3>Design<br>d'intérieur</h3><p>Couleurs, matières, plan et ambiance</p></a>
      <a class="tuile" href="/photos-immobilieres-paris.html" data-umami-event="service-click" data-umami-event-place="service-communication">
        <img src="/img/service-communication-immobiliere.jpg" alt="Séjour et cuisine ouverte photographiés pour une annonce" loading="lazy">
        <h3>Communication<br>immobilière</h3><p>Photos, annonce et visuels avant / après</p></a>
    </div>
  </div>
</section>

<section class="section entreprise" id="entreprise">
  <div class="wrap">
    <h2>Notre entreprise</h2>
    <div class="entreprise__grille">
      <img src="{wix("https://static.wixstatic.com/media/990b2f_128f53b0d23041e7aa7f744d688919c4~mv2.jpg", 1200)}" alt="{BRAND}, la rencontre des idées et du savoir-faire" loading="lazy">
      <div>
        <h3>La rencontre des idées et du savoir-faire</h3>
        <p>Entreprise française d'artisans, nous sommes spécialisés dans la construction, la rénovation et la transformation d'espaces intérieurs et extérieurs.<br>
        Nos services sur mesure s'adaptent à vos envies et donnent vie à vos idées, du plan à la réalisation.</p>
        <p class="entreprise__plus">Rénovation, home staging, design d'intérieur et communication immobilière : tout est réuni sous un même toit.</p>
        <a class="btn" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="entreprise">Demandez un devis</a>
        <a class="lien-fleche" href="/notre-methode.html">Notre méthode →</a>
      </div>
    </div>
  </div>
</section>

<section class="section" id="realisations">
  <div class="wrap">
    <h2>Nos réalisations</h2>
    <div class="galerie">{gal}</div>
  </div>
</section>

<section class="section conseils">
  <div class="wrap">
    <h2>Conseils &amp; guides</h2>
    <div class="cartes">{guides}{cartes}</div>
    <p class="centre"><a class="lien-fleche" href="/journal/">Tout le Journal →</a> <a class="lien-fleche" href="/guides/">Tous les guides →</a></p>
  </div>
</section>
{newsletter_block("accueil")}
"""
    ld = [org_jsonld()]
    page("/", f"Rénovation & home staging à Paris | {BRAND}",
         f"{BRAND}, entreprise de rénovation, home staging, design d'intérieur et communication immobilière à Paris. De la conception à la pose, sans intermédiaire.",
         body, ld, hero=True, priority="1.0")


# ---------------------------------------------------------------- contact
def build_contact():
    body = f"""
<main class="section contact contact-page">
  <div class="wrap">
    <h1 class="titre-page titre-page--clair">Demandez un devis</h1>
    <p class="contact__intro">Rénovation, home staging, design d'intérieur ou photos pour une annonce : décrivez votre projet (adresse ou arrondissement, surface, délais). Nous revenons vers vous rapidement.</p>
    <form action="https://formspree.io/f/xljglkry" method="POST" class="form-devis">
      <div><label for="nom">Nom</label><input id="nom" name="nom" type="text" required autocomplete="name"></div>
      <div><label for="email">E-mail*</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div><label for="tel">Téléphone</label><input id="tel" name="telephone" type="tel" autocomplete="tel"></div>
      <div><label for="service">Service</label>
        <select id="service" name="service">
          <option>Rénovation</option><option>Home staging</option><option>Design d'intérieur</option>
          <option>Communication immobilière</option><option>Autre / plusieurs</option>
        </select></div>
      <div><label for="message">Votre projet</label><textarea id="message" name="message" required></textarea></div>
      <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p class="contact__rgpd">Vos informations servent uniquement à répondre à votre demande. <a href="/confidentialite.html">Confidentialité</a></p>
      <div><button class="btn" type="submit">Envoyer</button></div>
      <p class="retour" role="status" aria-live="polite"></p>
    </form>
    <p class="contact__mail">Vous préférez l'e-mail ? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</main>"""
    page("/contact.html", f"Demandez un devis | {BRAND}",
         "Demandez un devis à Ateliers W pour votre rénovation, home staging, design d'intérieur ou communication immobilière à Paris.",
         body, [breadcrumb([("Accueil", "/"), ("Devis", "/contact.html")])], priority="0.8")



PHOTOS_BANDEAU = ["/img/realisation-4.jpg", "/img/realisation-5.jpg", "/img/realisation-1.jpg",
                  "/img/realisation-6.jpg", "/img/service-renovation.jpg", "/img/service-design-interieur.jpg"]


def bandeau(h1, crumbs, image="/img/realisation-4.jpg", kicker="", meta=""):
    """Bandeau photo en tête des pages de contenu (même esprit que l'accueil).
    Les images /img/og/ contiennent déjà du texte : on les remplace par une vraie photo."""
    if not image or image.startswith("/img/og/"):
        image = PHOTOS_BANDEAU[sum(map(ord, h1)) % len(PHOTOS_BANDEAU)]
    fil = " › ".join(f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in crumbs)
    k = f'<p class="bandeau-page__kicker">{esc(kicker)}</p>' if kicker else ""
    m = f'<p class="bandeau-page__meta">{meta}</p>' if meta else ""
    return f"""
<section class="bandeau-page" style="background-image:url('{image}')">
  <div class="wrap bandeau-page__contenu">
    <nav class="fil fil--clair" aria-label="Fil d'Ariane">{fil}</nav>
    {k}<h1>{h1}</h1>{m}
  </div>
</section>"""


# ---------------------------------------------------------------- pages simples
def simple(path, title, description, h1, content, crumb, priority="0.3"):
    body = f"""
{bandeau(h1, [("Accueil", "/"), (crumb, "")])}
<main class="section page-texte">
  <div class="wrap texte">
    {content}
  </div>
</main>"""
    page(path, title, description, body, [breadcrumb([("Accueil", "/"), (crumb, path)])], priority=priority, hero=True)


def build_static_pages():
    simple("/notre-methode.html", f"Notre méthode | {BRAND}",
           "Comment Ateliers W mène un projet : visite, conception, chantier sans intermédiaire, mise en scène et images. Et comment nous écrivons nos guides.",
           "Notre méthode", f"""
<p class="chapeau">{BRAND} est une entreprise française d'artisans basée à Paris. Nous réunissons sous un même toit la rénovation, le home staging, le design d'intérieur et la communication immobilière.</p>
<h2>Un seul interlocuteur, du plan à la pose</h2>
<ol class="etapes">
  <li><strong>Écoute et visite.</strong> Nous comprenons votre objectif : habiter mieux, louer, ou vendre vite et bien.</li>
  <li><strong>Conception.</strong> Plan, matériaux, couleurs et ambiance, avec un devis détaillé poste par poste.</li>
  <li><strong>Réalisation sans intermédiaire.</strong> Nos artisans réalisent les travaux, du gros œuvre aux finitions.</li>
  <li><strong>Mise en scène et images.</strong> Pour une vente ou une location : home staging, photos et visuels avant / après.</li>
</ol>
<h2>Comment nous écrivons nos guides et notre Journal</h2>
<ul>
  <li>Nous répondons à de vraies questions que se posent les propriétaires, acheteurs et vendeurs.</li>
  <li>Les règles (copropriété, urbanisme, aides) viennent de sources officielles, citées en bas de chaque article : Service-Public, ANIL, ministères, fabricants.</li>
  <li>Nous n'inventons ni prix, ni chiffres, ni avis clients. Quand un prix dépend du chantier, nous le disons.</li>
  <li>Certains liens vers des produits peuvent être des liens affiliés : ils sont signalés et ne changent jamais nos conseils. <a href="/liens-affilies.html">En savoir plus</a>.</li>
</ul>
{cta_devis("methode")}
""", "Notre méthode", priority="0.6")

    lg = LEGAL
    ident = "".join(f"<li>{lab} : {esc(v)}</li>" for lab, v in [
        ("Éditeur", lg["forme"]), ("SIRET", lg["siret"]), ("Immatriculation", lg["rcs"]),
        ("Adresse", lg["siege"]), ("TVA", lg["tva"])] if v)
    simple("/mentions-legales.html", f"Mentions légales | {BRAND}", "Mentions légales du site ateliers-w.com.",
           "Mentions légales", f"""
<h2>Éditeur du site</h2>
<ul>
  {ident}
  <li>Site : {BRAND}, conseil en décoration, home staging, design d'intérieur et guides pratiques.</li>
  <li>Contact : <a href="mailto:{EMAIL}">{EMAIL}</a></li>
  <li>Directeur de la publication : Victor Wagner</li>
</ul>
<h2>Hébergement</h2>
<p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — <a href="https://github.com" rel="noopener">github.com</a>.</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, photographies et visuels de ce site sont la propriété de {BRAND}, sauf mention contraire. Toute reproduction sans autorisation est interdite.</p>
<h2>Liens</h2>
<p>Le site contient des liens vers des sites tiers, dont certains liens affiliés signalés (voir <a href="/liens-affilies.html">Liens affiliés</a>). {BRAND} n'est pas responsable du contenu de ces sites.</p>
""", "Mentions légales")

    simple("/confidentialite.html", f"Politique de confidentialité | {BRAND}",
           "Comment Ateliers W traite vos données : demandes de devis, newsletter, mesure d'audience (Umami, et Google Analytics si vous l'acceptez).",
           "Politique de confidentialité", f"""
<p>Dernière mise à jour : {fr_date(TODAY)}.</p>
<h2>Responsable du traitement</h2>
<p>{BRAND} — <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Demandes de devis</h2>
<p>Le formulaire de devis recueille votre nom, votre e-mail, votre téléphone (facultatif) et la description de votre projet. Ces données servent uniquement à vous répondre et à établir un devis (base légale : mesures précontractuelles). Elles sont transmises par le service Formspree, puis conservées au maximum 3 ans après notre dernier échange.</p>
<h2>Prospection auprès des professionnels</h2>
<p>Nous pouvons écrire aux professionnels de l'immobilier (agences, marchands de biens, promoteurs) pour présenter nos services. Nous utilisons uniquement l'adresse e-mail professionnelle que l'entreprise publie elle-même (son site, son annuaire professionnel), avec le nom de l'entreprise et sa ville (base légale : notre intérêt légitime à faire connaître une offre en rapport avec votre activité). Nous envoyons au plus deux relances. Ces données sont conservées 3 ans après notre dernier échange, puis supprimées. Vous pouvez vous y opposer à tout moment en répondant « STOP » à l'un de nos messages ou en écrivant à <a href="mailto:{EMAIL}">{EMAIL}</a> : nous ne vous écrirons plus.</p>
<h2>Newsletter</h2>
<p>Si vous vous inscrivez à « La lettre de l'atelier », nous conservons votre adresse e-mail pour vous envoyer la lettre (base légale : votre consentement). L'inscription se fait en double validation : vous confirmez par un lien reçu par e-mail. Chaque e-mail contient un lien de désinscription ; votre adresse est alors supprimée de la liste d'envoi. L'envoi est assuré par Brevo (Sendinblue SAS, France), dont les serveurs sont situés dans l'Union européenne.</p>
<h2>Mesure d'audience</h2>
<p>Nous utilisons Umami Cloud (hébergement dans l'Union européenne) pour compter les visites et les clics de façon anonyme et agrégée, sans cookie ni donnée permettant de vous identifier.</p>
<p>Uniquement si vous l'acceptez (petite barre en bas de page), nous utilisons aussi Google Analytics 4 (Google Ireland Ltd / Google LLC) pour mieux comprendre la fréquentation du site. Google Analytics dépose des cookies (« _ga… », durée maximale 13 mois) et reçoit l'adresse de la page consultée (sans les paramètres de recherche), des informations sur votre navigateur et une localisation approximative ; Google Analytics 4 ne conserve pas votre adresse IP. Des données peuvent être transférées aux États-Unis dans le cadre du Data Privacy Framework UE–États-Unis. Si vous refusez, rien n'est chargé depuis Google. Votre choix est conservé 13 mois (accord) ou 6 mois (refus) ; vous pouvez le modifier à tout moment avec le lien « Cookies » en bas de chaque page. Voir les <a href="https://policies.google.com/privacy?hl=fr" rel="nofollow noopener" target="_blank">règles de confidentialité de Google</a>.</p>
<h2>Liens affiliés</h2>
<p>Lorsque vous cliquez sur un lien affilié, le site partenaire peut déposer ses propres cookies, selon sa propre politique de confidentialité.</p>
<h2>Vos droits</h2>
<p>Vous pouvez accéder à vos données, les rectifier, les supprimer, vous opposer à leur traitement ou retirer votre consentement en écrivant à <a href="mailto:{EMAIL}">{EMAIL}</a>. Vous pouvez aussi saisir la CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>).</p>
""", "Confidentialité")

    simple("/liens-affilies.html", f"Liens affiliés | {BRAND}",
           "Transparence : comment Ateliers W utilise les liens affiliés dans ses guides et articles.",
           "Liens affiliés", f"""
<p>Certains liens de nos guides et articles sont des liens affiliés : si vous achetez via ces liens, {BRAND} peut percevoir une commission, sans surcoût pour vous.</p>
<ul>
  <li>Ces liens sont signalés par la mention « Contient des liens affiliés » en haut de la page.</li>
  <li>Ils ne changent jamais nos conseils : nous recommandons des matériaux et produits pour leurs qualités, y compris quand il n'existe aucun lien affilié.</li>
  <li>Nous n'inventons ni prix, ni avis, ni tests. Les informations viennent des fabricants et de sources officielles, citées en bas de chaque page.</li>
</ul>
<h2>Amazon</h2>
<p>{AMAZON_MENTION}</p>
<p>Notre activité principale reste nos chantiers : rénovation, home staging, design d'intérieur et communication immobilière.</p>
""", "Liens affiliés")

    simple("/accessibilite.html", f"Accessibilité | {BRAND}", "Déclaration d'accessibilité du site ateliers-w.com.",
           "Accessibilité", f"""
<p>Nous voulons que ce site soit utilisable par tous : textes contrastés, images décrites, navigation au clavier, pages lisibles sur mobile.</p>
<p>Si vous rencontrez une difficulté pour accéder à un contenu, écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a> : nous vous répondrons et corrigerons le problème.</p>
""", "Accessibilité")

    simple("/conditions.html", f"Conditions d'utilisation | {BRAND}", "Conditions d'utilisation du site ateliers-w.com.",
           "Conditions d'utilisation du site", f"""
<p>Ce site présente les services de {BRAND} et publie des guides et articles d'information. Ces contenus sont généraux : ils ne remplacent ni un devis, ni l'avis d'un professionnel du droit pour un cas particulier.</p>
<p>Les prestations de {BRAND} (travaux, home staging, design, photographie) font l'objet d'un devis écrit. Les conditions de paiement, d'acompte, de délai et d'annulation sont précisées dans chaque devis signé.</p>
<p>Questions : <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""", "Conditions d'utilisation")


# ---------------------------------------------------------------- services
def build_services():
    for sv in SERVICES:
        f = lambda t: expand(t.replace("{BRAND}", BRAND))
        path = f"/{sv['slug']}.html"
        secs = "".join(f"<h2>{esc(h)}</h2>{f(c)}" for h, c in sv["sections"])
        faq = [(q, a.replace("{BRAND}", BRAND)) for q, a in sv["faq"]]
        autres = "".join(f'<li><a href="/{o["slug"]}.html">{esc(o["h1"])}</a></li>' for o in SERVICES if o is not sv)
        body = f"""
{bandeau(esc(sv['h1']), [("Accueil", "/"), ("Services", "/#expertises")], sv["image"], BRAND)}
<main class="section page-texte">
  <article class="wrap texte">
    {f(sv['intro'])}
    {cta_devis("service-" + sv['slug'] + "-haut", "Décrivez votre projet (adresse ou arrondissement, surface, délais) : nous vous répondons avec un devis.")}
    {secs}
    {faq_html(faq)}
    <section class="lies"><h2>Nos autres services</h2><ul>{autres}</ul></section>
    {cta_devis("service-" + sv['slug'])}
  </article>
</main>"""
        service_ld = {
            "@context": "https://schema.org", "@type": "Service",
            "name": sv["h1"], "serviceType": sv["name"], "description": sv["description"],
            "url": SITE + path, "image": SITE + sv["image"],
            "provider": {"@id": SITE + "/#org", "@type": "HomeAndConstructionBusiness", "name": BRAND, "url": SITE + "/"},
            "areaServed": {"@type": "City", "name": "Paris"},
        }
        page(path, sv["title"], sv["description"], body,
             [service_ld, faq_jsonld(faq), breadcrumb([("Accueil", "/"), (sv["name"], path)])],
             image=sv["image"], priority="0.9", hero=True)


# ---------------------------------------------------------------- guides
def sources_html(src):
    if not src:
        return ""
    li = "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in src)
    return f'<section class="sources"><h2>Sources</h2><ul>{li}</ul></section>'


def faq_html(faq):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{expand(a)}</div></details>" for q, a in faq)
    return f'<section class="faq"><h2>Questions fréquentes</h2>{items}</section>'


def build_guides():
    for g in GUIDES:
        texts = [g["intro"], g["verdict"], g["how_to_choose"]] + [o["body"] for o in g["options"]] + [a for _, a in g["faq"]]
        tableau = "".join(
            f'<tr><th scope="row">{esc(o["name"])}</th><td>{esc(o["best_for"])}</td><td>{esc(o["watch"])}</td></tr>'
            for o in g["options"])
        opts = "".join(f"""
<section class="option" id="{o['id']}">
  <h2>{esc(o['name'])}</h2>
  <p class="option__pour"><strong>Idéal pour :</strong> {esc(o['best_for'])}</p>
  {expand(o['body'])}
  <div class="pc"><div><h3>Points forts</h3><ul>{''.join(f'<li>{esc(x)}</li>' for x in o['pros'])}</ul></div>
  <div><h3>Points de vigilance</h3><ul>{''.join(f'<li>{esc(x)}</li>' for x in o['cons'])}</ul></div></div>
</section>""" for o in g["options"])
        related = [p for p in POSTS if p.get("guide") == g["slug"]]
        rel = ("<section class='lies'><h2>À lire aussi</h2><ul>" + "".join(
            f'<li><a href="/journal/{p["slug"]}.html">{esc(p["h1"])}</a></li>' for p in related) + "</ul></section>") if related else ""
        estims = [t for t in TRAVAUX if g["slug"] in t.get("guides", [])]
        rel = "".join(f'<aside class="encart-guide"><span>Simulateur de prix</span><a href="/estimateurs/?t={t["id"]}">Estimer le prix : {esc(t["label"].lower())} →</a></aside>' for t in estims) + rel
        body = f"""
{bandeau(esc(g['h1']), [("Accueil", "/"), ("Guides", "/guides/")], g.get("image", "/img/service-renovation.jpg"), "Guide comparatif", f"Mis à jour le {fr_date(g.get('updated', g['date']))} · {g['read']} min de lecture")}
<main class="section page-texte">
  <article class="wrap texte">
    {aff_notice(texts)}
    {expand(g['intro'])}
    <div class="verdict"><h2>En bref</h2>{expand(g['verdict'])}</div>
    <div class="tableau"><table><thead><tr><th>Option</th><th>Idéal pour</th><th>À surveiller</th></tr></thead><tbody>{tableau}</tbody></table></div>
    {opts}
    <section><h2>Comment choisir</h2>{expand(g['how_to_choose'])}</section>
    {faq_html(g['faq'])}
    {cta_devis("guide-" + g['slug'], g.get('cta', None) or "Vous rénovez votre cuisine, votre salle de bains ou tout un appartement à Paris ? Nous concevons et posons, sans intermédiaire.")}
    {rel}
    {sources_html(g.get('sources'))}
  </article>
</main>
{newsletter_block("guide")}"""
        path = f"/guides/{g['slug']}.html"
        ld = [
            {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["description"],
             "datePublished": g["date"], "dateModified": g.get("updated", g["date"]), "inLanguage": "fr-FR",
             "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
             "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
             "image": SITE + g.get("image", "/img/service-renovation.jpg")},
            breadcrumb([("Accueil", "/"), ("Guides", "/guides/"), (g["h1"], path)]),
            faq_jsonld(g["faq"]),
        ]
        page(path, g["title"], g["description"], body, ld, lastmod=g.get("updated", g["date"]), priority="0.8", hero=True,
             og_type="article", image=g.get("image", "/img/service-renovation.jpg"))

    cartes = "".join(
        f'<a class="carte" href="/guides/{g["slug"]}.html"><span class="carte__cat">Guide comparatif</span>'
        f'<h2>{esc(g["h1"])}</h2><p>{esc(g["description"])}</p></a>' for g in GUIDES)
    body = f"""
{bandeau("Guides comparatifs", [("Accueil", "/"), ("Guides", "")], "/img/service-design-interieur.jpg", "Bien choisir avant vos travaux")}
<main class="section page-texte">
  <div class="wrap">
    <p class="chapeau">Matériaux, finitions, aménagements : nos comparatifs pour choisir en connaissance de cause avant vos travaux. Pour les questions pratiques, voir aussi <a href="/journal/">le Journal</a> ; pour un ordre de prix, <a href="/estimateurs/">nos estimateurs</a>.</p>
    <div class="cartes">{cartes}</div>
  </div>
</main>
{newsletter_block("guides")}"""
    page("/guides/", f"Guides comparatifs rénovation et décoration | {BRAND}",
         "Comparatifs de matériaux, finitions et aménagements pour bien choisir avant vos travaux de rénovation à Paris.",
         body, [breadcrumb([("Accueil", "/"), ("Guides", "/guides/")])], priority="0.7", hero=True)


# ---------------------------------------------------------------- estimateurs
ZONES = [("paris", "Paris"), ("idf", "Île-de-France (hors Paris)"), ("autre", "Autre région")]
GAMMES = [("eco", "Éco"), ("standard", "Standard"), ("haut", "Haut de gamme")]


def build_estimateurs():
    S = SIMULATEUR
    path = S["path"]
    data = {t["id"]: {
        "unite": t["unite"], "unites": t.get("unites", t["unite"]), "quantite": t["quantite"], "defaut": t["defaut"],
        "zone_note": t["zone_note"], "methode": t["methode"],
        "sources": [[a, u] for a, u in t["sources"]],
        "guides": [[g["slug"], g["h1"]] for g in GUIDES if g["slug"] in t.get("guides", [])],
        "types": [{"id": x["id"], "label": x["label"], "prix": x["prix"], "note": x.get("note", "")} for x in t["types"]],
    } for t in TRAVAUX}
    travaux = "".join(f'<option value="{t["id"]}">{esc(t["label"])}</option>' for t in TRAVAUX)
    gammes = "".join(
        f'<label class="estim__radio"><input type="radio" name="gamme" value="{g}"{" checked" if g == "standard" else ""}> {l}</label>'
        for g, l in GAMMES)
    aides = " · ".join(f'<a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a>' for t, u in S["aides"])
    body = f"""
{bandeau(esc(S['h1']), [("Accueil", "/"), ("Simulateur de prix", "")], "/img/service-renovation.jpg", "Avant de demander un devis", f"Chiffres mis à jour le {fr_date(S['maj'])}")}
<main class="section page-texte">
  <article class="wrap texte">
    {S['intro']}
    <form class="estim" id="estim" onsubmit="return false">
      <label class="estim__champ">Travaux
        <select name="travaux">{travaux}</select></label>
      <label class="estim__champ">Précision
        <select name="type"></select></label>
      <label class="estim__champ"><span id="estim-qlabel">Surface (m²)</span>
        <input type="number" name="surface" min="1" max="2000" step="1" value="20" inputmode="numeric"></label>
      <fieldset class="estim__champ estim__gammes" id="estim-gammes"><legend>Gamme</legend>{gammes}</fieldset>
    </form>
    <section class="estim__resultat" id="estim-resultat" aria-live="polite">
      <p class="estim__chiffre" id="estim-chiffre"></p>
      <p class="estim__detail" id="estim-detail"></p>
      <p class="estim__detail" id="estim-zone"></p>
      <p class="estim__avertissement"><strong>Estimation indicative.</strong> Seul un devis établi après visite du chantier fait foi.</p>
      <a class="btn" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="estimateur">Demandez un devis précis</a>
      <div class="estim__sources">
        <p><strong>Comment c'est calculé.</strong> <span id="estim-methode"></span></p>
        <p><strong>Sources</strong> (consultées le {fr_date(S['maj'])}) :</p>
        <ul id="estim-sources"></ul>
        <p><strong>Aides publiques :</strong> {aides}</p>
        <p id="estim-guides"></p>
      </div>
    </section>
    {faq_html(S['faq'])}
  </article>
</main>
<script>
(function(){{
  var D={json.dumps(data, ensure_ascii=False)};
  var f=document.getElementById('estim'), $=function(i){{return document.getElementById(i);}};
  var eur=function(n){{return Math.round(n).toLocaleString('fr-FR')+'\\u00a0€';}};
  var arr=function(n){{return n<1000?Math.round(n/10)*10:Math.round(n/100)*100;}};
  var esc=function(x){{var e=document.createElement('span');e.textContent=x;return e.innerHTML;}};
  function travaux(keepQ){{
    var T=D[f.travaux.value];
    f.type.innerHTML=T.types.map(function(x){{return '<option value="'+x.id+'">'+esc(x.label)+'</option>';}}).join('');
    $('estim-qlabel').textContent=T.quantite;
    if(!keepQ) f.surface.value=T.defaut;
    $('estim-methode').innerHTML=T.methode;
    $('estim-sources').innerHTML=T.sources.map(function(s){{return '<li><a href="'+s[1]+'" rel="noopener" target="_blank">'+esc(s[0])+'</a></li>';}}).join('');
    $('estim-guides').innerHTML=T.guides.length?'<strong>Pour bien choisir :</strong> '+T.guides.map(function(g){{return '<a href="/guides/'+g[0]+'.html">'+esc(g[1])+'</a>';}}).join(' · '):'';
  }}
  function maj(){{
    var T=D[f.travaux.value], X=T.types.filter(function(x){{return x.id===f.type.value;}})[0]||T.types[0];
    var g=(f.querySelector('input[name=gamme]:checked')||{{}}).value, s=parseFloat(f.surface.value), c=$('estim-chiffre'), d=$('estim-detail');
    $('estim-zone').textContent=T.zone_note;
    $('estim-gammes').style.display=(X.prix&&!X.prix.tous)?'':'none';
    var p=X.prix&&(X.prix[g]||X.prix.tous);
    if(!p){{c.textContent='Pas d\\u2019estimation pour ce cas';d.textContent=X.note||'La source ne couvre pas ce cas : nous préférons ne pas donner de chiffre.';return;}}
    if(!(s>0)){{c.textContent='';d.textContent='Indiquez une quantité.';return;}}
    var u=s>1?T.unites:T.unite, nog='';
    if(p[0]===p[1]){{c.textContent='Environ '+eur(arr(p[0]*s));d.textContent='Soit environ '+p[0].toLocaleString('fr-FR')+'\\u00a0€ par '+T.unite+', pour '+s+' '+u+'.'+nog;}}
    else{{c.textContent=eur(arr(p[0]*s))+' à '+eur(arr(p[1]*s));d.textContent='Soit '+p[0].toLocaleString('fr-FR')+' à '+p[1].toLocaleString('fr-FR')+'\\u00a0€ par '+T.unite+', pour '+s+' '+u+'.'+nog;}}
  }}
  var q=new URLSearchParams(location.search).get('t'); if(q&&D[q]) f.travaux.value=q;
  travaux(false); maj();
  f.travaux.addEventListener('change',function(){{travaux(false);maj();}});
  f.addEventListener('input',maj); f.addEventListener('change',maj);
}})();
</script>"""
    ld = [breadcrumb([("Accueil", "/"), ("Simulateur de prix", path)]), faq_jsonld(S["faq"])]
    page(path, S["title"], S["description"], body, ld, lastmod=S["maj"], priority="0.8", hero=True)
    # anciennes pages séparées : redirection vers le simulateur, travaux présélectionné (hors sitemap)
    for slug, tid in ANCIENNES.items():
        cible = f"/estimateurs/?t={tid}"
        write(f"/estimateurs/{slug}.html", f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Simulateur de prix de travaux | {BRAND}</title>
<meta name="robots" content="noindex, follow"><link rel="canonical" href="{SITE}/estimateurs/">
<meta http-equiv="refresh" content="0; url={cible}"></head>
<body><p><a href="{cible}">Le simulateur de prix de travaux</a></p></body></html>
""")


# ---------------------------------------------------------------- journal
def build_blog():
    guides_by_slug = {g["slug"]: g for g in GUIDES}
    for i, p in enumerate(POSTS):
        texts = [p["answer"], p["body"]] + [a for _, a in p["faq"]]
        g = guides_by_slug.get(p.get("guide"))
        guide_box = (f'<aside class="encart-guide"><span>Guide lié</span><a href="/guides/{g["slug"]}.html">{esc(g["h1"])} →</a></aside>' if g else "")
        autres = [q for q in POSTS if q["slug"] != p["slug"]][:3]
        lies = ("<section class='lies'><h2>À lire aussi</h2><ul>" + "".join(
            f'<li><a href="/journal/{q["slug"]}.html">{esc(q["h1"])}</a></li>' for q in autres) + "</ul></section>") if autres else ""
        body = f"""
{bandeau(esc(p['h1']), [("Accueil", "/"), ("Journal", "/journal/"), (p['category'], "")], p.get("image", "/img/service-renovation.jpg"), "Le Journal de l'atelier", f"{fr_date(p['date'])} · {esc(p['category'])} · {p['read']} min de lecture")}
<main class="section page-texte">
  <article class="wrap texte">
    {aff_notice(texts)}
    <div class="reponse"><span class="reponse__titre">La réponse courte</span>{expand(p['answer'])}</div>
    {expand(p['body'])}
    {guide_box}
    {faq_html(p['faq'])}
    {cta_devis("journal-" + p['slug'])}
    {lies}
    {sources_html(p.get('sources'))}
  </article>
</main>
{newsletter_block("journal")}"""
        path = f"/journal/{p['slug']}.html"
        ld = [
            {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["h1"], "description": p["description"],
             "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "inLanguage": "fr-FR",
             "articleSection": p["category"],
             "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
             "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
             "image": SITE + p.get("image", "/img/service-renovation.jpg")},
            breadcrumb([("Accueil", "/"), ("Journal", "/journal/"), (p["h1"], path)]),
            faq_jsonld(p["faq"]),
        ]
        page(path, p["title"], p["description"], body, ld, lastmod=p.get("updated", p["date"]), priority="0.7", hero=True,
             og_type="article", image=p.get("image", "/img/service-renovation.jpg"))

    cartes = "".join(
        f'<a class="carte" href="/journal/{p["slug"]}.html"><span class="carte__cat">{esc(p["category"])}</span>'
        f'<h2>{esc(p["h1"])}</h2><p>{esc(p["description"])}</p><span class="carte__date">{fr_date(p["date"])}</span></a>'
        for p in POSTS)
    body = f"""
{bandeau("Le Journal de l'atelier", [("Accueil", "/"), ("Journal", "")], "/img/realisation-5.jpg", "Conseils rénovation, home staging et déco")}
<main class="section page-texte">
  <div class="wrap">
    <p class="chapeau">Rénovation, copropriété, home staging, décoration : des réponses claires aux questions que l'on se pose avant de faire des travaux ou de vendre. Pour comparer les matériaux, voir <a href="/guides/">nos guides</a>.</p>
    <div class="cartes">{cartes}</div>
  </div>
</main>
{newsletter_block("journal-index")}"""
    page("/journal/", f"Journal : conseils rénovation, home staging et déco | {BRAND}",
         "Le Journal d'Ateliers W : conseils pratiques sur la rénovation, la copropriété, le home staging et la décoration à Paris.",
         body, [breadcrumb([("Accueil", "/"), ("Journal", "/journal/")])], priority="0.8", hero=True)


# ---------------------------------------------------------------- sitemap & robots
def build_sitemap():
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>\n"
                   for p, lm, pr in PAGES)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def build_404():
    body = """
<main class="section page-texte"><div class="wrap texte">
<h1 class="titre-page">Page introuvable</h1>
<p>Cette page n'existe pas ou a été déplacée. <a href="/">Retour à l'accueil</a> ou <a href="/journal/">voir le Journal</a>.</p>
</div></main>"""
    write("/404.html", head(f"Page introuvable | {BRAND}", "Page introuvable.", "/404.html", robots="noindex, follow") + header() + body + footer("/404.html"))


def main():
    slugs = [g["slug"] for g in GUIDES] + [p["slug"] for p in POSTS] + [s["slug"] for s in SERVICES]
    assert len(slugs) == len(set(slugs)), "slug en double"
    for p in POSTS:
        assert not p.get("guide") or p["guide"] in {g["slug"] for g in GUIDES}, f"guide inconnu : {p['guide']}"
    # anciennes pages supprimées
    for old in ["remboursement.html"]:
        fp = os.path.join(OUT, old)
        if os.path.exists(fp):
            os.remove(fp)
    build_home()
    build_contact()
    build_services()
    build_static_pages()
    build_guides()
    build_estimateurs()
    build_blog()
    build_404()
    build_sitemap()
    print(f"OK : {len(PAGES)} pages, {len(GUIDES)} guides, {len(POSTS)} articles")


if __name__ == "__main__":
    main()
