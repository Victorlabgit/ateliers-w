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
NEWSLETTER_ACTION = ""  # désactivée. Pour la remettre : reprendre NEWSLETTER_FORMULAIRE.
NEWSLETTER_FORMULAIRE = "https://420c6271.sibforms.com/serve/MUIFAKdmcePLf1-TXQVnmpCM2PZaWEdDRT-pQUy4f6dOIXBe6K1G9RZBwxonZzcDVnehRVbGAR75vKgOdYhWsKv-EqZDzv5V75oo6yzDdvQWWr7l66nlIf0RGDQovjPSErkSxczoIQ7MVo-ROdhYVSTWiiGMeyZnbrPEiZlOPFUtxbDepf5PDpiSSk5OXsBimD7Kwyv3LYzA1JvqDA=="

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
    "FAQ DPE facteur de conversion": {"url": "https://rt-re-batiment.developpement-durable.gouv.fr/faq-dpe-modification-du-facteur-de-conversion-en-a1021.html", "aff": False},
    "DPE et audit 1er janvier 2027": {"url": "https://rt-re-batiment.developpement-durable.gouv.fr/dpe-dpe-et-audit-energetique-ce-qui-change-au-1er-a1265.html", "aff": False},
    "Service-Public attestation DPE": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/R67366", "aff": False},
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
    "Justice.fr charges année de vente": {"url": "https://www.justice.fr/fiche/paie-charges-copropriete-annee-vente-logement", "aff": False},
    "Service-Public vente copropriété": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2604", "aff": False},
    "ANIL vente copropriété état daté": {"url": "https://www.anil.org/parole-expert-copropriete-frais-etat-date/", "aff": False},
    "Saint-Gobain choisir ses WC": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/equipement-de-la-salle-de-bain/comment-bien-choisir-ses-wc", "aff": False},
    "Saint-Gobain WC suspendu": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/equipement-de-la-salle-de-bain/choisir-wc-suspendu", "aff": False},
    "Paris WC broyeur": {"url": "https://www.paris.fr/pages/installer-un-wc-broyeur-dans-votre-logement-27225", "aff": False},
    "Légifrance contrôle installations électriques": {"url": "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000023983208/LEGISCTA000031749125/", "aff": False},
    "Consuel questions fréquentes": {"url": "https://www.consuel.com/questions-frequentes/", "aff": False},
    "Consuel tarifs 2026": {"url": "https://www.consuel.com/wp-content/uploads/2026/08/SC127_26.pdf", "aff": False},
    "Service-Public diagnostic électricité": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F18692", "aff": False},
    "Culture travaux abords MH": {"url": "https://www.culture.gouv.fr/fr/Thematiques/Monuments-Sites/Interventions-demarches/Travaux-sur-un-objet-un-immeuble-un-espace/Realiser-des-travaux-en-abords-d-un-monument-historique", "aff": False},
    "Culture travaux SPR": {"url": "https://www.culture.gouv.fr/fr/thematiques/monuments-sites/interventions-demarches/travaux-sur-un-objet-un-immeuble-un-espace/realiser-des-travaux-dans-un-site-patrimonial-remarquable", "aff": False},
    "Culture fiche abords SPR": {"url": "https://www.culture.gouv.fr/content/download/164962/2797573?version=16", "aff": False},
    "Service-Public Entreprendre monuments historiques": {"url": "https://entreprendre.service-public.gouv.fr/vosdroits/F32380", "aff": False},
    "Paris SPR PSMV": {"url": "https://www.paris.fr/pages/secteurs-sauvegardes-psmv-2351", "aff": False},
    "Culture UDAP Paris": {"url": "https://www.culture.gouv.fr/Regions/DRAC-Ile-de-France/Missions-et-actions/Les-UDAP-d-Ile-de-France/UDAP-de-Paris", "aff": False},
    "DRAC IDF recours ABF": {"url": "https://www.culture.gouv.fr/Regions/DRAC-Ile-de-France/Patrimoines-et-architecture/Architecture-urbanisme-et-sites-patrimoniaux", "aff": False},
    "Justice.fr travaux monument historique": {"url": "https://www.justice.fr/fiche/travaux-concernant-monument-historique-alentours", "aff": False},
    "Atlas des patrimoines": {"url": "http://atlas.patrimoines.culture.fr/atlas/trunk/", "aff": False},
    "Saint-Gobain vitrifier parquet": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/vitrifier-parquet-bois", "aff": False},
    "Saint-Gobain rénover parquet": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/comment-renover-un-parquet", "aff": False},
    "Blanchon guide entretien parquet": {"url": "https://www.blanchon.com/media/docs-pdf/GuideEntretien-10-19.pdf", "aff": False},
    "Blanchon fiche huile-cire": {"url": "https://www.blanchon.com/media/docs-pdf/blanchon-ft-huile-cire-2025.pdf", "aff": False},
    "Bona rénovation parquets": {"url": "https://www.bona.com/fr/consommateurs/renovation-des-parquets2", "aff": False},
    "Bona mise en huile parquet": {"url": "https://www.bona.com/fr/consommateurs/diy/mise-en-huile-d-un-parquet", "aff": False},
    "Service-Public vendre logement loué": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F35784", "aff": False},
    "Service-Public congé bailleur": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F929", "aff": False},
    "ANIL vendre logement loué": {"url": "https://www.anil.org/parole-expert-location-vente-logement-proprietaire/", "aff": False},
    "Saint-Gobain relooker cuisine": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/decorer-sa-cuisine/comment-relooker-sa-cuisine", "aff": False},
    "Saint-Gobain relooker sans tout casser": {"url": "https://www.lamaisonsaintgobain.fr/blog/la-vie-est-belle/cuisine-comment-relooker-sans-tout-casser", "aff": False},
    "Saint-Gobain peindre carrelage": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/peindre-son-carrelage-de-salle-de-bain-bonne-ou-mauvaise-idee", "aff": False},
    "Saint-Gobain peinture ou carrelage cuisine": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/decorer-sa-cuisine/peinture-ou-carrelage-pour-les-murs-de-ma-cuisine", "aff": False},
    "Libéron sous-couche surfaces lisses": {"url": "https://www.liberon.fr/products/la-sous-couche-surfaces-lisses", "aff": False},
    "Santé.fr polluants travaux": {"url": "https://www.sante.fr/comment-reduire-lexposition-aux-polluants-pendant-les-travaux", "aff": False},
    "ADEME guide isoler du bruit": {"url": "https://librairie.ademe.fr/ged/1955/guide-pratique-isoler-son-logement-du-bruit.pdf", "aff": False},
    "Saint-Gobain isolation phonique": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-l-isolation-du-logement/isolation-phonique-du-logement", "aff": False},
    "Santé.fr limiter humidité": {"url": "https://www.sante.fr/comment-limiter-lhumidite-dans-son-logement", "aff": False},
    "ARS ARA moisissures": {"url": "https://www.auvergne-rhone-alpes.ars.sante.fr/moisissures-dans-le-logement-comment-agir", "aff": False},
    "ARS IDF gestes logement": {"url": "https://www.iledefrance.ars.sante.fr/habitat-indigne-quels-sont-les-risques-pour-la-sante-et-les-solutions-pour-mieux-agir", "aff": False},
    "ARS IDF conseillers environnement intérieur": {"url": "https://www.iledefrance.ars.sante.fr/logement-et-impact-sur-la-sante-le-dispositif-conseil-en-environnement-interieur-en-ile-de-france", "aff": False},
    "Saint-Gobain humidité chambre": {"url": "https://www.lamaisonsaintgobain.fr/chambres/conseils/amenagement-de-la-chambre-coucher/humidite-dans-une-chambre-causes-et-solutions", "aff": False},
    "Saint-Gobain peinture salle de bain": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/quelle-peinture-utiliser-pour-la-salle-de-bain", "aff": False},
    "Service-Public DPE collectif": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F37504", "aff": False},
    "ANIL diagnostics immeuble": {"url": "https://anil.org/parole-expert-logement/diagnostics-immeuble-dpe-collectif-dtg-pppt-obligatoires", "aff": False},
    "Santé.fr eau et plomb": {"url": "https://www.sante.fr/eau-et-plomb", "aff": False},
    "Santé.fr prévention plomb": {"url": "https://www.sante.fr/recommandations-pour-la-prevention-de-lexposition-au-plomb", "aff": False},
    "Santé.fr sources plomb": {"url": "https://www.sante.fr/sources-dexposition-au-plomb", "aff": False},
    "Paris plomb": {"url": "https://www.paris.fr/pages/comment-paris-lutte-contre-l-exposition-au-plomb-22152", "aff": False},
    "Ineris arrêté eau potable 2022": {"url": "https://aida.ineris.fr/reglementation/arrete-301222-modifiant-larrete-11-janvier-2007-relatif-limites-references-qualite", "aff": False},
    "Saint-Gobain revêtement mural salle de bain": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/revetement-mural-salle-de-bain-quel-choix", "aff": False},
    "Saint-Gobain panneaux salle de bain": {"url": "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/panneaux-habillage-renover-salle-de-bain", "aff": False},
    "Saint-Gobain béton ciré salle de bain": {"url": "https://www.lamaisonsaintgobain.fr/blog/question-de-gout/les-5-questions-les-plus-souvent-posees-sur-le-beton-cire-dans-la-salle-de-bain", "aff": False},
    "Service-Public encadrement loyers zone tendue": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1314", "aff": False},
    "Service-Public hausse loyer en cours de bail": {"url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1311", "aff": False},
    "Service-Public travaux d'amélioration définition": {"url": "https://www.service-public.gouv.fr/particuliers/glossaire/R45485", "aff": False},
    "ANIL encadrement évolution loyers 2026": {"url": "https://www.anil.org/analyse-juridique-encadrement-evolution-loyers-zones-tendues/", "aff": False},
    "Saint-Gobain cuisine ouverte": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/la-cuisine-ouverte-est-elle-faite-pour-vous", "aff": False},
    "Saint-Gobain cuisine fermée": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/amenager-une-cuisine-fermee", "aff": False},
    "Saint-Gobain cuisine semi-ouverte": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/pourquoi-installer-une-cuisine-semi-ouverte", "aff": False},
    "Saint-Gobain verrière cuisine": {"url": "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/une-verriere-dans-ma-cuisine", "aff": False},
    "Amazon bloque-tiroirs": {"amazon": "bloque tiroir sécurité enfant"},
    "Santé.fr aérer logement": {"url": "https://www.sante.fr/comment-aerer-son-logement-pour-ameliorer-lair-interieur", "aff": False},
    "Santé.fr qualité air intérieur": {"url": "https://www.sante.fr/qualite-de-lair-interieur-comment-agir-recommandations", "aff": False},
    "Saint-Gobain odeurs canalisations": {"url": "https://www.lamaisonsaintgobain.fr/guides-travaux/questions-travaux/canalisations-et-mauvaises-odeurs-que-faire", "aff": False},
    "Tollens Tol Isole Spray": {"url": "https://www.tollens.com/download/fiche_technique/TBA_TOISSP/1/Tol+Isole+Spray-fiche_technique.pdf", "aff": False},
}

TODAY = date.today().isoformat()


# ---------------------------------------------------------------- utilitaires
def esc(s):
    return html.escape(s, quote=True)


def css_version():
    with open(os.path.join(OUT, "css", "style.css"), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def js_version():
    with open(os.path.join(OUT, "js", "main.js"), "rb") as f:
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
    jour = "1er" if int(d) == 1 else str(int(d))
    return f"{jour} {mois[int(m) - 1]} {y}"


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
NAV = [("/#expertises", "Services"), ("/realisations.html", "Réalisations"), ("/estimateurs/", "Prix des travaux"),
       ("/notre-methode.html", "Notre méthode"), ("/guides/", "Guides"), ("/journal/", "Journal")]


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
<meta name="theme-color" content="#ffffff">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/radio-canada-big.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css?v={v}">{lds}{umami}
<script defer src="/js/consent-ga.js" data-ga="G-1BV7QL477K" data-lang="fr" data-bg="#ffffff" data-fg="#222521" data-border="#d6d8d2" data-shadow="0 8px 28px rgba(10,59,72,.14)" data-radius="4px" data-size="15px" data-font="&quot;Radio Canada Big&quot;,&quot;Helvetica Neue&quot;,Helvetica,Arial,sans-serif" data-btn-radius="4px" data-yes-bg="#0f5162" data-yes-fg="#ffffff" data-no-fg="#0f5162" data-no-border="#0f5162" data-privacy="/confidentialite.html"></script>{extra}
</head>
"""


def header(path=""):
    def lien(u, t, cls=""):
        ici = ' aria-current="page"' if u == path or (u in ("/guides/", "/journal/") and path.startswith(u)) else ""
        return f'<a{cls} href="{u}"{ici}>{t}</a>'
    links = "".join(lien(u, t) for u, t in NAV)
    mobiles = "".join(lien(u, t, ' class="menu-mobile__lien"') for u, t in NAV + [("/professionnels.html", "Professionnels")])
    return f"""<body>
<a class="evitement" href="#contenu">Aller au contenu</a>
<div class="bandeau-ok" role="status" hidden>Merci ! Votre inscription est confirmée. À bientôt dans votre boîte mail.</div>
<header class="entete">
  <div class="wrap">
    <a class="logo" href="/">{BRAND}</a>
    <nav class="nav-haut" aria-label="Navigation principale">{links}</nav>
    <div class="entete__droite"><a class="btn btn--petit" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="header"><span class="long">Demander un devis</span><span class="court">Devis</span></a></div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu-mobile"><span>Menu</span><i aria-hidden="true"></i></button>
  </div>
</header>
<nav class="menu-mobile" id="menu-mobile" aria-label="Menu">{mobiles}
  <div class="menu-mobile__bas"><a class="btn" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="menu">Demander un devis</a>{social_icons("reseaux-icones")}</div>
</nav>
<div id="contenu"></div>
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


# Pages sans grand appel final ni barre mobile (la demande de devis y est déjà).
SANS_APPEL = ("/contact.html",)
LEGALES = ("/mentions-legales.html", "/confidentialite.html", "/liens-affilies.html", "/accessibilite.html", "/conditions.html", "/404.html")


def footer(path=""):
    pro = path == "/professionnels.html"
    appel = "" if path in SANS_APPEL + LEGALES else f"""
<section class="appel">
  <div class="wrap">
    <h2>{"Parlez-nous de votre bien." if pro else "Parlez-nous de votre appartement."}</h2>
    <div>
      <p>L'arrondissement, la surface, {"l'état du bien" if pro else "ce que vous voulez changer"} : quelques lignes suffisent. Nous vous répondons pour organiser la visite, puis vous recevez un devis détaillé poste par poste.</p>
      <a class="btn btn--clair" href="/contact.html{"?objectif=Professionnel" if pro else ""}" data-umami-event="devis-click" data-umami-event-place="appel-final">Demander un devis</a>
    </div>
  </div>
</section>"""
    if path in SANS_APPEL:
        barre = ""
    else:
        devis = '<a class="btn" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="flottant">{}</a>'
        if path == "/estimateurs/":  # la barre suit le résultat du simulateur
            barre = f'<div class="barre-mobile barre-mobile--prix" data-toujours><p id="barre-prix"></p>{devis.format("Devis précis")}</div>'
        else:
            barre = ('<div class="barre-mobile"><a class="btn btn--trait" href="/estimateurs/" data-umami-event="simulateur-click" data-umami-event-place="barre">Estimer</a>'
                     f'{devis.format("Demander un devis")}</div>')
    expl = "".join(f'<a href="{u}">{t}</a>' for u, t in NAV[1:])
    return f"""{appel}
<footer class="pied">
  <div class="wrap">
    <div class="pied__cols">
      <div>
        <a href="/" class="logo">{BRAND}</a>
        <p>Artisans à Paris. Rénovation, home staging, design d'intérieur et photos immobilières.</p>
        {social_icons("reseaux-icones")}
      </div>
      <div>
        <h3>Services</h3>
        {"".join(f'<a href="/{s["slug"]}.html">{esc(s["name"])}</a>' for s in SERVICES)}
        <a href="/professionnels.html">Professionnels de l'immobilier</a>
      </div>
      <div>
        <h3>L'atelier</h3>
        {expl}
      </div>
      <div>
        <h3>Contact</h3>
        <a href="/contact.html" data-umami-event="devis-click" data-umami-event-place="footer">Demander un devis</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
    <div class="pied__bas">
      <a href="/mentions-legales.html">Mentions légales</a>
      <a href="/confidentialite.html">Confidentialité</a>
      <a href="#" data-cookie-settings>Cookies</a>
      <a href="/liens-affilies.html">Liens affiliés</a>
      <a href="/accessibilite.html">Accessibilité</a>
      <a href="/conditions.html">Conditions d'utilisation</a>
      <p>© {date.today().year} {BRAND}</p>
    </div>
  </div>
</footer>
{barre}
<script src="/js/main.js?v={js_version()}"></script>
</body>
</html>
"""


def insecables(page_html):
    """Typographie française : espace insécable avant ? ! : ; » € et après «, dans le texte seulement (ni balises, ni scripts)."""
    i = page_html.find("<body")
    morceaux = re.split(r"(<script.*?</script>|<[^>]+>)", page_html[i:], flags=re.S)
    for k in range(0, len(morceaux), 2):
        morceaux[k] = re.sub(r"« ", "«\u00a0", re.sub(r" (?=[?!:;»€])", "\u00a0", morceaux[k]))
    return page_html[:i] + "".join(morceaux)


def write(path, content):
    if content.startswith("<!DOCTYPE") and "<body" in content:
        content = insecables(content)
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


PAGES = []  # (path, lastmod, priority)


def page(path, title, description, body, jsonld=(), lastmod=TODAY, priority="0.6", **kw):
    write(path if not path.endswith("/") else path + "index.html",
          head(title, description, path, jsonld, **kw) + header(path) + body + footer(path))
    PAGES.append((path, lastmod, priority))


def cta_devis(place, texte="Un projet de rénovation, de home staging ou de décoration ? Décrivez-le, nous vous répondons avec un devis."):
    return f"""
<aside class="cta-devis">
  <p>{texte}</p>
  <a class="btn btn--clair" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="{place}">Demander un devis</a>
</aside>"""


def aff_notice(texts):
    if not has_aff(*texts):
        return ""
    amz = f" {AMAZON_MENTION}" if has_amazon(*texts) else ""
    return f'<p class="mention-aff">Contient des liens affiliés.{amz} <a href="/liens-affilies.html">En savoir plus</a></p>'


# ---------------------------------------------------------------- briques de page
def fil(crumbs):
    return ('<nav class="fil" aria-label="Fil d\'Ariane">' + '<i aria-hidden="true">/</i>'.join(
        f'<a href="{u}">{esc(t)}</a>' if u else f"<span>{esc(t)}</span>" for t, u in crumbs) + "</nav>")


def tete(h1, crumbs, chapeau="", meta="", article=False, fine=False):
    """Tête de page (texte seul)."""
    c = f'<p class="tete__chapeau">{chapeau}</p>' if chapeau else ""
    m = f'<p class="tete__meta">{meta}</p>' if meta else ""
    return f"""
<section class="tete{' tete--article' if article else ''}{' tete--fine' if fine else ''}">
  <div class="wrap">{fil(crumbs)}<h1>{h1}</h1>{c}{m}</div>
</section>"""


def tete_image(h1, crumbs, texte, actions, img):
    src, w, h, alt = img
    return f"""
<section class="tete tete--image">
  <div class="wrap">{fil(crumbs)}
    <div class="tete__texte"><h1>{h1}</h1>{texte}<div class="actions">{actions}</div></div>
    <img src="{src}" width="{w}" height="{h}" alt="{esc(alt)}" fetchpriority="high">
  </div>
</section>"""


def bouton_devis(place, texte="Demander un devis", params="", cls="btn"):
    return f'<a class="{cls}" href="/contact.html{params}" data-umami-event="devis-click" data-umami-event-place="{place}">{texte}</a>'


def bouton_prix(place, texte="Estimer mes travaux", tid="", cls="btn btn--trait"):
    return f'<a class="{cls}" href="/estimateurs/{"?t=" + tid if tid else ""}" data-umami-event="simulateur-click" data-umami-event-place="{place}">{texte}</a>'


def avec_sommaire(corps):
    """Ajoute une ancre aux h2 du corps et renvoie (corps, sommaire)."""
    items = []

    def rep(m):
        n = len(items) + 1
        t = re.sub(r"<[^>]+>", "", m.group(2))
        ident = re.search(r'id="([^"]+)"', m.group(1))
        cid = ident.group(1) if ident else f"p{n}"
        items.append((cid, t))
        return m.group(0) if ident else f'<h2 id="{cid}"{m.group(1)}>{m.group(2)}</h2>'
    corps = re.sub(r"<h2([^>]*)>(.*?)</h2>", rep, corps, flags=re.S)
    if len(items) < 3:
        return corps, ""
    li = "".join(f'<li><a href="#{c}">{t}</a></li>' for c, t in items)
    return corps, f'<nav class="sommaire" aria-label="Sommaire"><h2>Dans cette page</h2><ol>{li}</ol></nav>'


def colonne(sommaire="", place="cote", titre="Un projet à Paris ?", texte="Décrivez-le en quelques lignes. Après la visite, vous recevez un devis détaillé poste par poste.", params="", tid=""):
    return f"""<aside class="cote">{sommaire}
    <div class="cote__devis"><h2>{titre}</h2><p>{texte}</p>{bouton_devis(place, params=params, cls="btn btn--clair")}{bouton_prix(place, "Estimer le prix d'abord", tid, "")}</div>
  </aside>"""


def compare(projet, avant, apres, noms, legende, w, h, ouverture=False):
    """Curseur avant / après. avant, apres : (src, alt) ; images recadrées à l'identique."""
    prio = ' fetchpriority="high"' if ouverture else ' loading="lazy" decoding="async"'
    return f"""<figure class="compare"{" data-ouverture" if ouverture else ""} data-projet="{esc(projet)}">
  <div class="compare__cadre" style="aspect-ratio:{w}/{h}">
    <img src="{apres[0]}" width="{w}" height="{h}" alt="{esc(apres[1])}"{prio}>
    <div class="compare__dessus"><img src="{avant[0]}" width="{w}" height="{h}" alt="{esc(avant[1])}"{prio}></div>
    <span class="compare__nom compare__nom--g">{noms[0]}</span><span class="compare__nom compare__nom--d">{noms[1]}</span>
    <div class="compare__poignee"></div>
    <input type="range" min="0" max="100" value="50" aria-label="Comparer : {esc(noms[0].lower())} à gauche, {esc(noms[1].lower())} à droite">
  </div>
  <figcaption>{legende}</figcaption>
</figure>"""


I = "/img/projets/"
# Images des services : (fichier, largeur, hauteur, description). Indépendantes de SERVICES["image"] (partage réseaux).
VISUELS = {
    "renovation-appartement-paris": (I + "murat-chantier.webp", 1050, 1400, "Chambre haussmannienne en fin de chantier : murs repeints, parquet mis à nu, rouleau et pot de peinture"),
    "home-staging-paris": (I + "murat-salon.webp", 1300, 866, "Salon haussmannien clair, meublé et prêt à être photographié"),
    "design-interieur-paris": (I + "decor-chambre.webp", 1000, 1282, "Proposition de décor pour une chambre haussmannienne : lin, vert olive et bois"),
    "photos-immobilieres-paris": (I + "facade-paris.webp", 1200, 947, "Façade haussmannienne à Paris, balcons filants et toits en zinc"),
}

MURAT = compare(
    "murat", (I + "murat-plan.webp", "Vue 3D de la cuisine : façades blanches, crédence et table effet marbre"),
    (I + "murat-pose.webp", "La même cuisine une fois posée : façades blanches, crédence et plan effet marbre, éclairage intégré"),
    ("Le plan", "La pose"), "Projet Murat, Paris : la cuisine dessinée en 3D, puis posée. Faites glisser.", 1300, 868, ouverture=True)

FILM = [
    (I + "murat-avant.webp", 820, 826, "Fenêtre et murs abîmés, parquet usé, avant les travaux", "Avant", "Murs fatigués, fenêtres écaillées, parquet usé."),
    (I + "murat-plan-seul.webp", 609, 560, "Vue 3D de la future cuisine", "Le plan", "La cuisine se décide en 3D, avant le premier coup de marteau."),
    (I + "murat-chantier.webp", 1050, 1400, "Pièce en travaux, murs clairs et parquet mis à nu", "Le chantier", "Murs et boiseries repris, parquet remis à nu."),
    (I + "murat-pose.webp", 1300, 868, "Cuisine blanche posée, crédence effet marbre et éclairage intégré", "La pose", "Façades lisses, plan et crédence assortis, lumière intégrée."),
    (I + "murat-salon.webp", 1300, 866, "Salon haussmannien rénové, cheminée noire et miroir doré", "La vie dedans", "Le même séjour, une fois meublé et habité."),
]

HOME_FAQ = [
    ("Combien coûte la rénovation d'un appartement à Paris ?",
     "<p>Tout dépend de la surface, de l'état du logement, des pièces et des matériaux. Le <a href=\"/estimateurs/\">simulateur</a> vous donne un premier ordre de grandeur, tiré de sources publiées et datées. Le prix de votre projet, lui, figure dans un devis détaillé, établi après visite.</p>"),
    ("Faites-vous les travaux vous-mêmes ?",
     "<p>Oui. Ateliers W est une entreprise d'artisans : nous réalisons les travaux, du gros œuvre aux finitions, sans intermédiaire. Vous gardez le même interlocuteur du plan à la réception.</p>"),
    ("Pouvez-vous rénover une seule pièce ?",
     "<p>Oui : une cuisine, une salle de bains ou des sols seuls, aussi bien qu'un appartement entier.</p>"),
    ("Faut-il l'accord de la copropriété ?",
     "<p>Pas pour des travaux purement privatifs. Oui dès que l'on touche aux parties communes ou à l'aspect extérieur : mur porteur, colonnes, fenêtres. Nous repérons ces points dès la visite. Pour en savoir plus : <a href=\"/journal/travaux-copropriete-faut-il-une-autorisation.html\">travaux en copropriété, faut-il une autorisation ?</a></p>"),
    ("Je veux vendre : faut-il tout refaire ?",
     "<p>Pas toujours. Quelques travaux ciblés, une <a href=\"/home-staging-paris.html\">mise en scène</a> et de <a href=\"/photos-immobilieres-paris.html\">bonnes photos</a> suffisent souvent à présenter un bien sous son meilleur jour. Nous vous le disons franchement après avoir vu l'appartement.</p>"),
]


# ---------------------------------------------------------------- accueil
def pellicule(place):
    li = "".join(
        f'<li><img src="{s}" width="{w}" height="{h}" alt="{esc(a)}" loading="lazy" decoding="async"><div><b>{t}</b><span>{d}</span></div></li>'
        for s, w, h, a, t, d in FILM)
    chev = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
    return f"""<ol class="film" tabindex="0" aria-label="Les étapes du projet Murat, à faire défiler">{li}</ol>
  <div class="wrap film-commandes">
    <div class="film-fleches"><button class="film-btn" type="button" aria-label="Étape précédente">{chev("M15 5l-7 7 7 7")}</button><button class="film-btn" type="button" aria-label="Étape suivante">{chev("M9 5l7 7-7 7")}</button></div>
    {place}
  </div>"""


def build_home():
    envies = [
        ("renovation-appartement-paris", "le rénover", "Rénovation", "Cuisine, salle de bains, sols, murs, cloisons. Du gros œuvre aux finitions.", "service-renovation"),
        ("home-staging-paris", "le vendre", "Home staging", "Petits travaux et mise en scène, pour que les visiteurs se projettent dès l'entrée.", "service-home-staging"),
        ("design-interieur-paris", "le repenser", "Design d'intérieur", "Plan, couleurs, matières, lumière, rangements sur mesure. Puis nos artisans réalisent.", "service-design"),
        ("photos-immobilieres-paris", "le montrer", "Photos immobilières", "Préparation du bien, photos d'annonce, visuels avant / après, pour vendre ou louer.", "service-communication"),
    ]
    lignes = "".join(
        f'<a class="envie{" est-actif" if i == 0 else ""}" href="/{s}.html" data-umami-event="service-click" data-umami-event-place="{ev}">'
        f'<strong>{verbe}</strong><img src="{VISUELS[s][0]}" width="{VISUELS[s][1]}" height="{VISUELS[s][2]}" alt="" loading="lazy" decoding="async"><span><b>{nom}</b><span>{txt}</span></span></a>'
        for i, (s, verbe, nom, txt, ev) in enumerate(envies))
    images = "".join(
        f'<img{" class=\"est-actif\"" if i == 0 else ""} src="{VISUELS[s][0]}" width="{VISUELS[s][1]}" height="{VISUELS[s][2]}" alt="{esc(VISUELS[s][3])}" loading="lazy" decoding="async">'
        for i, (s, *_) in enumerate(envies))
    puces = "".join(
        f'<a href="/estimateurs/?t={t["id"]}" data-umami-event="simulateur-click" data-umami-event-place="accueil-{t["id"]}">{esc(t["label"].split(" (")[0])}</a>' for t in TRAVAUX)
    faq = "".join(f"<details><summary>{esc(q)}</summary><div>{a}</div></details>" for q, a in HOME_FAQ)
    guides = "".join(f'<li><a href="/guides/{g["slug"]}.html">{esc(g["h1"])}</a></li>' for g in GUIDES[:4])
    posts = "".join(f'<li><a href="/journal/{p["slug"]}.html">{esc(p["h1"])}</a></li>' for p in POSTS[:4])
    body = f"""
<main>
<section class="ouverture">
  <div class="wrap">
    <h1><span>Votre appartement à&nbsp;Paris, </span><span>rénové du plan à la pose.</span></h1>
    <div class="ouverture__grille">
      <div class="ouverture__texte">
        <p>Rénovation, home staging et design d'intérieur. Un seul interlocuteur conçoit le projet avec vous, puis nos artisans le réalisent.</p>
        <div class="actions">{bouton_devis("hero")}{bouton_prix("hero")}</div>
        <p class="petit">Une visite, puis un devis détaillé poste par poste.</p>
      </div>
      {MURAT}
    </div>
  </div>
</section>

<section class="section" id="expertises">
  <div class="wrap">
    <h2 class="t2">Votre appartement, vous voulez…</h2>
    <div class="envies__grille">
      <div>{lignes}
        <p class="envies__pro">Agence, marchand de biens, promoteur ? <a class="lien" href="/professionnels.html">Ce que nous faisons pour vous</a></p>
      </div>
      <div class="envies__images">{images}</div>
    </div>
  </div>
</section>

<section class="section chantier" id="realisations">
  <div class="wrap chantier__tete">
    <h2 class="t2">Projet Murat, un appartement haussmannien repris pièce par pièce.</h2>
    <p>Un seul atelier du premier jour au dernier : c'est la même équipe qui a dessiné la cuisine et qui l'a posée.</p>
  </div>
  {pellicule('<a class="lien" href="/realisations.html">Voir nos autres projets</a>')}
</section>

<section class="section prix">
  <div class="wrap">
    <div>
      <h2 class="t2">Combien coûtent vos travaux ?</h2>
      <p>Choisissez un poste, indiquez la surface : le simulateur affiche une fourchette de prix tirée de sources publiées et datées. Sans laisser vos coordonnées.</p>
    </div>
    <div class="prix__choix">{puces}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2 class="t2">Comment ça se passe</h2>
    <div class="deroule">
      <ol>
        <li><div><h3>On vient voir</h3><p>Le logement, vos habitudes, votre objectif : y vivre, louer ou vendre. On repère tout de suite ce qui demande l'accord de la copropriété.</p></div></li>
        <li><div><h3>On dessine</h3><p>Plan, matériaux, couleurs, rangements. Vous voyez le projet avant de vous engager dans les travaux.</p></div></li>
        <li><div><h3>On chiffre, poste par poste</h3><p>Vous savez ce que coûte chaque partie du chantier, et vous arbitrez.</p></div></li>
        <li><div><h3>Nos artisans réalisent</h3><p>Pas d'intermédiaire. Vous suivez l'avancement et nous faisons le tour du chantier ensemble avant de le clore.</p></div></li>
      </ol>
      <aside class="feuille">
        <h3>Dans votre devis, chaque poste a sa ligne</h3>
        <ul>
          <li>Dépose et évacuation<span>on le fait</span></li><li>Électricité<span>on le fait</span></li><li>Plomberie<span>on le fait</span></li>
          <li>Cloisons et enduits<span>on le fait</span></li><li>Sols<span>plus tard</span></li><li>Pose de la cuisine<span>on le fait</span></li><li>Peinture<span>vous vous en chargez</span></li>
        </ul>
        <p>Un exemple d'arbitrage. Vous gardez, vous retirez, vous reportez : c'est vous qui décidez.</p>
      </aside>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap questions">
    <h2 class="t2">Avant de nous écrire</h2>
    <div>{faq}</div>
  </div>
</section>

<section class="section lectures">
  <div class="wrap">
    <h2 class="t2">Bien choisir, sans se tromper</h2>
    <div class="lectures__grille">
      <div><h3>Comparer les matériaux</h3><ul>{guides}</ul><a class="lien" href="/guides/">Tous les guides</a></div>
      <div><h3>Comprendre les règles</h3><ul>{posts}</ul><a class="lien" href="/journal/">Tout le Journal</a></div>
    </div>
  </div>
</section>
</main>
{newsletter_block("accueil")}
"""
    page("/", f"Rénovation & home staging à Paris | {BRAND}",
         f"{BRAND}, entreprise de rénovation, home staging, design d'intérieur et communication immobilière à Paris. De la conception à la pose, sans intermédiaire.",
         body, [org_jsonld(), faq_jsonld(HOME_FAQ)], priority="1.0")


# ---------------------------------------------------------------- réalisations
def build_realisations():
    def fig(f, w, h, alt, leg, cls=""):
        return f'<figure class="{cls}"><img src="{I}{f}" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async"><figcaption>{leg}</figcaption></figure>'
    canal = compare(
        "canal-saint-martin", (I + "canal-avant.webp", "La cuisine d'origine, démontée : étagères vides, évier sur pieds"),
        (I + "canal-projet.webp", "Visuel du projet : façades blanches à cadre, plan noir, évier blanc et robinet noir"),
        ("L'existant", "Le projet"), "La même pièce, la même fenêtre : à gauche l'existant, à droite le visuel du projet. Faites glisser.", 1024, 715)
    body = f"""
{tete("Nos réalisations à Paris", [("Accueil", "/"), ("Réalisations", "")], "Des appartements et des cuisines, du premier relevé à la pose. Nous précisons toujours ce qui est une photo et ce qui est une vue 3D.")}
<main>
<section class="projet">
  <div class="wrap">
    <div class="projet__tete"><h2 class="t2">Projet Murat</h2>
      <div><p>Au départ, un appartement haussmannien fatigué : murs jaunis, fenêtres écaillées, parquet usé. Nous avons gardé les moulures, les cheminées et le parquet, et installé une cuisine ouverte sur le séjour, avec un îlot.</p></div></div>
    {MURAT.replace(" data-ouverture", "").replace(' fetchpriority="high"', "")}
    <div class="mosaique">
      {fig("murat-avant.webp", 820, 826, "Fenêtre écaillée, murs jaunis et parquet usé", "<b>Avant.</b> Murs jaunis, menuiseries écaillées.", "m5")}
      {fig("murat-salon.webp", 1300, 866, "Séjour rénové : murs blancs, moulures, cheminée noire", "<b>Après.</b> Le séjour, boiseries et parquet conservés.", "m7")}
      {fig("murat-chantier.webp", 1050, 1400, "La chambre en travaux, cheminée d'angle et parquet à nu", "<b>Pendant.</b> La chambre en cours de peinture.", "m5")}
      {fig("murat-chambre.webp", 1300, 866, "La même chambre terminée et meublée", "<b>Après.</b> La même chambre, la même cheminée d'angle.", "m7")}
      {fig("murat-sejour.webp", 1300, 866, "Séjour ouvert sur la cuisine avec îlot", "Le séjour, ouvert sur la cuisine.", "")}
      {fig("murat-cuisine.webp", 1300, 866, "Cuisine blanche avec îlot rainuré, crédence effet marbre", "L'îlot rainuré et la crédence assortie au plan.", "")}
    </div>
  </div>
</section>
<section class="projet">
  <div class="wrap">
    <div class="projet__tete"><h2 class="t2">Projet Canal Saint-Martin</h2>
      <div><p>Une petite cuisine d'angle, repensée sur mesure : façades à cadre, plan sombre, et des rangements en hauteur sans masquer la fenêtre.</p></div></div>
    {canal}
  </div>
</section>
<section class="projet">
  <div class="wrap">
    <div class="projet__tete"><h2 class="t2">Projet Dali</h2>
      <div><p>Une cuisine ouverte bleu pétrole, avec un îlot qui sert de table et de séparation. Le mur du salon reprend la même couleur pour lier les deux pièces.</p></div></div>
    <div class="mosaique" style="margin-top:0">
      {fig("dali-plan.webp", 1400, 436, "Vue 3D de l'ensemble de la pièce, cuisine bleu pétrole et bibliothèque", "<b>Vue 3D.</b> L'implantation dans la pièce entière.", "m12")}
      {fig("dali-projet.webp", 1400, 921, "Visuel du projet : cuisine bleu pétrole, plan blanc, tabourets blancs", "<b>Visuel du projet.</b> Couleurs, matières et lumière.", "m12")}
    </div>
  </div>
</section>
<section class="projet">
  <div class="wrap">
    <div class="projet__tete"><h2 class="t2">Un salon-bibliothèque</h2>
      <div><p>Un mur bleu nuit pour faire ressortir le bois des meubles et des livres, sans assombrir la pièce : les trois autres murs restent clairs.</p></div></div>
    <div class="mosaique" style="margin-top:0">{fig("salon-bleu.webp", 1400, 788, "Salon au mur bleu nuit, bibliothèques en bois et parquet", "Le salon, en lumière naturelle.", "m12")}</div>
  </div>
</section>
</main>"""
    path = "/realisations.html"
    page(path, f"Réalisations : rénovation d'appartements à Paris | {BRAND}",
         "Rénovation d'appartement haussmannien, cuisines sur mesure, salon : les projets d'Ateliers W à Paris, du plan 3D à la pose, avant et après.",
         body, [breadcrumb([("Accueil", "/"), ("Réalisations", path)])], priority="0.8")


# ---------------------------------------------------------------- professionnels de l'immobilier
def build_professionnels():
    p = "?objectif=Professionnel"
    body = f"""
{tete_image("Agences, marchands de biens, promoteurs", [("Accueil", "/"), ("Professionnels", "")],
  "<p>Travaux, mise en scène et photos : un seul atelier prépare vos biens à Paris, du premier état des lieux à l'annonce.</p>",
  bouton_devis("pro-haut", "Nous confier un bien", p) + '<a class="btn btn--trait" href="/realisations.html">Voir nos réalisations</a>', VISUELS["photos-immobilieres-paris"])}
<main class="section" style="padding-top:clamp(5rem,9vw,8rem)">
  <div class="wrap">
    <div class="metiers">
      <section class="metier"><h2>Agences immobilières</h2><div>
        <p>Un bien à rafraîchir avant sa commercialisation ? Nous intervenons pour vos vendeurs : petits travaux, <a class="lien" href="/home-staging-paris.html">home staging</a>, puis <a class="lien" href="/photos-immobilieres-paris.html">photos pour l'annonce</a>.</p>
        <p>Après une visite sur place, vous recevez un devis détaillé poste par poste, que vous pouvez transmettre à votre client.</p></div></section>
      <section class="metier"><h2>Marchands de biens</h2><div>
        <p>Achat, rénovation, revente : nous prenons en charge la <a class="lien" href="/renovation-appartement-paris.html">rénovation des lots</a> avec un seul interlocuteur, puis nous préparons et photographions les biens pour la revente.</p>
        <p>Chaque poste est chiffré séparément, pour que vous puissiez arbitrer lot par lot.</p></div></section>
      <section class="metier"><h2>Promoteurs</h2><div>
        <p>Réhabilitations et petits programmes : finitions, aménagement intérieur, <a class="lien" href="/design-interieur-paris.html">design d'intérieur</a>.</p>
        <p>Nous mettons aussi en scène un logement témoin et réalisons les visuels de commercialisation.</p></div></section>
    </div>
    <div class="deroule" style="margin-top:clamp(3rem,7vw,6rem)">
      <div><h2 class="t2" style="margin-bottom:clamp(1.75rem,3.5vw,3rem)">Vous nous confiez un bien</h2>
      <ol>
        <li><div><h3>Vous nous écrivez</h3><p>L'adresse, l'état du bien, ce que vous attendez : une remise en état, une mise en scène, des photos, ou les trois.</p></div></li>
        <li><div><h3>Nous passons le voir</h3><p>Avec vous ou avec votre client.</p></div></li>
        <li><div><h3>Vous recevez le devis</h3><p>Détaillé poste par poste, prêt à être transmis.</p></div></li>
        <li><div><h3>Nous réalisons, puis nous photographions</h3><p>Le bien est prêt à être publié.</p></div></li>
      </ol></div>
      <aside class="feuille"><h3>Pour aller plus vite, joignez</h3>
        <ul><li>L'adresse ou l'arrondissement</li><li>La surface</li><li>Un plan, si vous l'avez</li><li>La date de mise en vente souhaitée</li></ul>
        <p style="margin-bottom:1.25rem">Vous pouvez aussi nous écrire à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>{bouton_devis("pro-bas", "Nous confier un bien", p)}</aside>
    </div>
  </div>
</main>"""
    path = "/professionnels.html"
    ld = {"@context": "https://schema.org", "@type": "Service", "name": "Rénovation, home staging et photos pour les professionnels de l'immobilier",
          "serviceType": "Préparation de biens immobiliers", "url": SITE + path, "areaServed": {"@type": "City", "name": "Paris"},
          "audience": {"@type": "BusinessAudience", "audienceType": "Agences immobilières, marchands de biens, promoteurs"},
          "provider": {"@id": SITE + "/#org", "@type": "HomeAndConstructionBusiness", "name": BRAND, "url": SITE + "/"}}
    page(path, f"Agences, marchands de biens, promoteurs à Paris | {BRAND}",
         "Travaux, home staging et photos pour les agences immobilières, marchands de biens et promoteurs à Paris : un seul atelier, un devis poste par poste.",
         body, [ld, breadcrumb([("Accueil", "/"), ("Professionnels", path)])], priority="0.8", image="/img/service-communication-immobiliere.jpg")


# ---------------------------------------------------------------- contact
def build_contact():
    def puces(nom, valeurs):
        return "".join(f'<label class="puce"><input type="radio" name="{nom}" value="{esc(v)}"><span>{t}</span></label>' for v, t in valeurs)
    services = puces("service", [("Rénovation", "Rénovation"), ("Home staging", "Home staging"), ("Design d'intérieur", "Design d'intérieur"),
                                 ("Communication immobilière", "Photos et annonce"), ("Autre / plusieurs", "Plusieurs, ou je ne sais pas")])
    objectifs = puces("objectif", [("Y vivre", "Y vivre"), ("Vendre", "Vendre"), ("Louer", "Louer"), ("Professionnel", "Je suis un professionnel")])
    body = f"""
<main class="contact">
  <div class="wrap">
    {fil([("Accueil", "/"), ("Devis", "")])}
    <div class="contact__grille">
      <div class="contact__gauche">
        <div>
          <h1>Demander un devis</h1>
          <p class="contact__intro">Quelques lignes suffisent. Nous vous répondons pour comprendre le projet et organiser la visite.</p>
        </div>
        <div class="contact__suite">
          <h2>Ce qui se passe ensuite</h2>
          <ol class="etapes">
            <li><strong>Nous vous répondons</strong> par e-mail ou par téléphone, comme vous préférez.</li>
            <li><strong>Nous venons voir</strong> le logement et parler de votre objectif.</li>
            <li><strong>Vous recevez un devis</strong> détaillé poste par poste, à garder, ajuster ou refuser.</li>
          </ol>
          <p class="contact__mail">Vous préférez l'e-mail ? <a class="lien" href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
      </div>
      <div>
      <form action="https://formspree.io/f/xljglkry" method="POST" class="form-devis">
        <div class="estimation-jointe" hidden><p><strong>Votre estimation est jointe.</strong><br><span></span></p><button type="button">Retirer</button></div>
        <input type="hidden" name="estimation" value="">
        <fieldset><legend>De quoi avez-vous besoin ?</legend><div class="puces">{services}</div></fieldset>
        <fieldset><legend>Ce logement, c'est pour… <small>(facultatif)</small></legend><div class="puces">{objectifs}</div></fieldset>
        <div class="champ"><label for="message">Votre projet</label>
          <textarea id="message" name="message" required placeholder="Exemple : appartement de deux pièces dans le 11e. Refaire la cuisine et ouvrir sur le séjour."></textarea><span class="erreur" role="alert" hidden></span></div>
        <div class="champs2">
          <div class="champ"><label for="nom">Nom</label><input id="nom" name="nom" type="text" required autocomplete="name"><span class="erreur" role="alert" hidden></span></div>
          <div class="champ"><label for="tel">Téléphone <small>(facultatif)</small></label><input id="tel" name="telephone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="champ"><label for="email">E-mail</label><input id="email" name="email" type="email" required autocomplete="email" inputmode="email"><span class="erreur" role="alert" hidden></span></div>
        <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn" type="submit">Envoyer ma demande</button>
        <p class="retour" role="alert"></p>
        <p class="contact__rgpd">Vos informations servent uniquement à répondre à votre demande. <a href="/confidentialite.html">Confidentialité</a></p>
      </form>
      <div class="form-devis envoye" tabindex="-1" hidden>
        <h2>Votre demande est envoyée.</h2>
        <p>Nous vous répondons à <strong></strong>. Si vous ne voyez rien arriver, pensez à regarder dans vos indésirables.</p>
        <div class="actions"><a class="btn" href="/realisations.html">Voir nos réalisations</a><a class="btn btn--trait" href="/guides/">Lire nos guides</a></div>
      </div>
      </div>
    </div>
  </div>
</main>"""
    page("/contact.html", f"Demandez un devis | {BRAND}",
         "Demandez un devis à Ateliers W pour votre rénovation, home staging, design d'intérieur ou communication immobilière à Paris.",
         body, [breadcrumb([("Accueil", "/"), ("Devis", "/contact.html")])], priority="0.8")


# ---------------------------------------------------------------- pages simples
def simple(path, title, description, h1, content, crumb, priority="0.3"):
    body = f"""
{tete(h1, [("Accueil", "/"), (crumb, "")])}
<main class="wrap corps corps--seul">
  <div class="texte">
    {content}
  </div>
</main>"""
    page(path, title, description, body, [breadcrumb([("Accueil", "/"), (crumb, path)])], priority=priority)


def build_static_pages():
    corps, som = avec_sommaire(f"""
<h2>Un seul interlocuteur, du plan à la pose</h2>
<ol class="etapes">
  <li><strong>Écoute et visite.</strong> Nous comprenons votre objectif : habiter mieux, louer, ou vendre vite et bien.</li>
  <li><strong>Conception.</strong> Plan, matériaux, couleurs et ambiance, avec un devis détaillé poste par poste.</li>
  <li><strong>Réalisation sans intermédiaire.</strong> Nos artisans réalisent les travaux, du gros œuvre aux finitions.</li>
  <li><strong>Mise en scène et images.</strong> Pour une vente ou une location : home staging, photos et visuels avant / après.</li>
</ol>
<h2>Le plan d'abord, pour éviter les surprises</h2>
<p>Avant de poser quoi que ce soit, nous dessinons. Vous validez l'implantation, les matériaux et les couleurs sur une vue de la pièce, pas sur une promesse.</p>
{MURAT.replace(" data-ouverture", "").replace(' fetchpriority="high"', "")}
<h2>Comment nous écrivons nos guides et notre Journal</h2>
<ul>
  <li>Nous répondons à de vraies questions que se posent les propriétaires, acheteurs et vendeurs.</li>
  <li>Les règles (copropriété, urbanisme, aides) viennent de sources officielles, citées en bas de chaque article : Service-Public, ANIL, ministères, fabricants.</li>
  <li>Nous n'inventons ni prix, ni chiffres, ni avis clients. Quand un prix dépend du chantier, nous le disons.</li>
  <li>Certains liens vers des produits peuvent être des liens affiliés : ils sont signalés et ne changent jamais nos conseils. <a href="/liens-affilies.html">En savoir plus</a>.</li>
</ul>""")
    page("/notre-methode.html", f"Notre méthode | {BRAND}",
         "Comment Ateliers W mène un projet : visite, conception, chantier sans intermédiaire, mise en scène et images. Et comment nous écrivons nos guides.",
         f"""
{tete("Notre méthode", [("Accueil", "/"), ("Notre méthode", "")], f"{BRAND} est une entreprise française d'artisans basée à Paris. Nous réunissons sous un même toit la rénovation, le home staging, le design d'intérieur et la communication immobilière.")}
<main class="wrap corps">
  <div class="texte">{corps}</div>
  {colonne(som, "methode")}
</main>""", [breadcrumb([("Accueil", "/"), ("Notre méthode", "/notre-methode.html")])], priority="0.6")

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
# Service proposé dans le formulaire et travaux du simulateur, présélectionnés depuis chaque page service.
SERVICE_FORM = {"renovation-appartement-paris": "Rénovation", "home-staging-paris": "Home staging",
                "design-interieur-paris": "Design d'intérieur", "photos-immobilieres-paris": "Communication immobilière"}
SERVICE_PRIX = {"renovation-appartement-paris": "cuisine", "home-staging-paris": "peinture"}


def build_services():
    for sv in SERVICES:
        slug = sv["slug"]
        f = lambda t: expand(t.replace("{BRAND}", BRAND))
        path = f"/{slug}.html"
        params = f"?service={quote_plus(SERVICE_FORM[slug])}" if slug in SERVICE_FORM else ""
        secs, som = avec_sommaire("".join(f"<h2>{esc(h)}</h2>{f(c)}" for h, c in sv["sections"]))
        faq = [(q, a.replace("{BRAND}", BRAND)) for q, a in sv["faq"]]
        vis = VISUELS.get(slug) or (sv["image"], 1400, 1050, sv["alt"])
        voisins = "".join(
            f'<a href="/{o["slug"]}.html"><img src="{VISUELS[o["slug"]][0]}" width="{VISUELS[o["slug"]][1]}" height="{VISUELS[o["slug"]][2]}" alt="" loading="lazy" decoding="async"><b>{esc(o["name"])}</b></a>'
            for o in SERVICES if o is not sv and o["slug"] in VISUELS)
        second = (bouton_prix("service-" + slug, tid=SERVICE_PRIX[slug]) if slug in SERVICE_PRIX
                  else '<a class="btn btn--trait" href="/realisations.html">Voir nos réalisations</a>')
        body = f"""
{tete_image(esc(sv['h1']), [("Accueil", "/"), ("Services", "/#expertises"), (sv["name"], "")], f(sv['intro']),
            bouton_devis("service-" + slug + "-haut", params=params) + second, vis)}
<main>
<div class="wrap corps corps--image">
  <article class="texte">
    {secs}
    {faq_html(faq)}
  </article>
  {colonne(som, "service-" + slug, "Parlons de votre projet", params=params, tid=SERVICE_PRIX.get(slug, ""))}
</div>
<section class="voisinage"><div class="wrap"><h2>Nos autres services</h2><div class="voisins">{voisins}</div></div></section>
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
             image=sv["image"], priority="0.9")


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
        rel = "".join(f'<aside class="encart-guide"><span>Simulateur de prix</span><a href="/estimateurs/?t={t["id"]}">Estimer le prix : {esc(t["label"].lower())}</a></aside>' for t in estims) + rel
        corps, som = avec_sommaire(f"""
    <div class="verdict"><h2 id="en-bref">En bref</h2>{expand(g['verdict'])}</div>
    <div class="tableau" tabindex="0" role="region" aria-label="Tableau comparatif"><table><thead><tr><th>Option</th><th>Idéal pour</th><th>À surveiller</th></tr></thead><tbody>{tableau}</tbody></table></div>
    {opts}
    <section><h2>Comment choisir</h2>{expand(g['how_to_choose'])}</section>
    {faq_html(g['faq'])}""")
        body = f"""
{tete(esc(g['h1']), [("Accueil", "/"), ("Guides", "/guides/")], meta=f"Guide comparatif, mis à jour le {fr_date(g.get('updated', g['date']))}. {g['read']} minutes de lecture.", article=True)}
<main class="wrap corps">
  <article class="texte">
    {aff_notice(texts)}
    {expand(g['intro'])}
    {corps}
    {cta_devis("guide-" + g['slug'], g.get('cta', None) or "Vous rénovez votre cuisine, votre salle de bains ou tout un appartement à Paris ? Nous concevons et posons, sans intermédiaire.")}
    {rel}
    {sources_html(g.get('sources'))}
  </article>
  {colonne(som, "cote-guide", tid=estims[0]["id"] if estims else "")}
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
        page(path, g["title"], g["description"], body, ld, lastmod=g.get("updated", g["date"]), priority="0.8",
             og_type="article", image=g.get("image", "/img/service-renovation.jpg"))

    lignes = "".join(
        f'<li><a href="/guides/{g["slug"]}.html"><div class="index__info"><b>{len(g["options"])} options comparées</b><span>{g["read"]} min de lecture</span></div>'
        f'<div><h2>{esc(g["h1"])}</h2><p>{esc(g["description"])}</p></div></a></li>' for g in GUIDES)
    body = f"""
{tete("Guides comparatifs", [("Accueil", "/"), ("Guides", "")], 'Matériaux, finitions, équipements : les options côte à côte, pour choisir avant vos travaux. Pour les règles et les démarches, voir <a href="/journal/">le Journal</a> ; pour un ordre de prix, <a href="/estimateurs/">le simulateur</a>.')}
<main class="wrap section" style="padding-top:clamp(2rem,4vw,3.5rem)">
  <ul class="index">{lignes}</ul>
</main>
{newsletter_block("guides")}"""
    page("/guides/", f"Guides comparatifs rénovation et décoration | {BRAND}",
         "Comparatifs de matériaux, finitions et aménagements pour bien choisir avant vos travaux de rénovation à Paris.",
         body, [breadcrumb([("Accueil", "/"), ("Guides", "/guides/")])], priority="0.7")


# ---------------------------------------------------------------- estimateurs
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
    travaux = "".join(
        f'<label class="puce"><input type="radio" name="travaux" value="{t["id"]}"{" checked" if i == 0 else ""}><span>{esc(t["label"].split(" (")[0])}</span></label>'
        for i, t in enumerate(TRAVAUX))
    gammes = "".join(
        f'<label class="puce"><input type="radio" name="gamme" value="{g}"{" checked" if g == "standard" else ""}><span>{l}</span></label>'
        for g, l in GAMMES)
    aides = "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in S["aides"])
    body = f"""
{tete(esc(S['h1']), [("Accueil", "/"), ("Prix des travaux", "")], "Une fourchette tirée de sources publiées et datées, sans laisser vos coordonnées.", fine=True)}
<main>
<div class="wrap simu">
  <form id="estim" onsubmit="return false">
    <fieldset><legend>Quels travaux ?</legend><div class="puces">{travaux}</div></fieldset>
    <fieldset id="estim-types"><legend>Plus précisément</legend><div class="puces" id="estim-type"></div></fieldset>
    <fieldset id="estim-gammes"><legend>Quel niveau de gamme ?</legend><div class="puces">{gammes}</div></fieldset>
    <div class="simu__quantite"><label class="simu__label" id="estim-qlabel" for="estim-q" style="flex-basis:100%;margin:0">Surface (m²)</label>
      <div class="simu__pas"><button type="button" data-pas="-1" aria-label="Diminuer">−</button><input id="estim-q" type="number" name="surface" min="1" max="2000" step="1" value="20" inputmode="numeric"><button type="button" data-pas="1" aria-label="Augmenter">+</button></div></div>
  </form>
  <section class="simu__resultat" aria-live="polite" aria-label="Votre estimation">
    <p class="simu__quoi" id="estim-quoi"></p>
    <p class="simu__chiffre" id="estim-chiffre"></p>
    <p class="simu__detail" id="estim-detail"></p>
    <div class="simu__echelle" id="estim-echelle" aria-hidden="true"><div><i></i></div><p><span>Éco</span><span>Haut de gamme</span></p></div>
    <p class="simu__avert" id="estim-avert"><strong>Estimation indicative.</strong> Seul un devis établi après visite du chantier fait foi.</p>
    <a class="btn btn--clair" id="estim-devis" href="/contact.html" data-umami-event="devis-click" data-umami-event-place="estimateur">Demander un devis précis</a>
  </section>
</div>
<div class="wrap"><div class="simu__notes">
  <section><h2>D'où vient ce chiffre</h2><p id="estim-methode"></p><p id="estim-zone"></p></section>
  <section><h2>Sources, consultées le {fr_date(S['maj'])}</h2><ul id="estim-sources"></ul><h2 style="margin-top:1.5rem">Aides publiques</h2><ul>{aides}</ul></section>
  <section id="estim-guides-bloc"><h2>Pour bien choisir</h2><ul id="estim-guides"></ul></section>
</div></div>
<div class="wrap questions" style="padding-block:clamp(2rem,5vw,4rem) var(--section)">
  <h2 class="t2">Questions fréquentes</h2>
  <div>{"".join(f"<details><summary>{esc(q)}</summary><div><p>{expand(a)}</p></div></details>" for q, a in S["faq"])}</div>
</div>
</main>
<script>
(function(){{
  var D={json.dumps(data, ensure_ascii=False)}, SERV='Rénovation';
  var f=document.getElementById('estim'), $=function(i){{return document.getElementById(i);}};
  var fr=function(n){{return n.toLocaleString('fr-FR');}}, eur=function(n){{return fr(Math.round(n))+'\\u00a0€';}};
  var arr=function(n){{return n<1000?Math.round(n/10)*10:Math.round(n/100)*100;}};
  var esc=function(x){{var e=document.createElement('span');e.textContent=x;return e.innerHTML;}};
  var val=function(n){{return (f.querySelector('input[name='+n+']:checked')||{{}}).value;}};
  function travaux(){{
    var T=D[val('travaux')];
    $('estim-type').innerHTML=T.types.map(function(x,i){{return '<label class="puce"><input type="radio" name="type" value="'+x.id+'"'+(i?'':' checked')+'><span>'+esc(x.label)+'</span></label>';}}).join('');
    $('estim-types').hidden=T.types.length<2;
    $('estim-qlabel').textContent=T.quantite; f.surface.value=T.defaut;
    $('estim-methode').innerHTML=T.methode; $('estim-zone').textContent=T.zone_note;
    $('estim-sources').innerHTML=T.sources.map(function(s){{return '<li><a href="'+s[1]+'" rel="noopener" target="_blank">'+esc(s[0])+'</a></li>';}}).join('');
    $('estim-guides').innerHTML=T.guides.map(function(g){{return '<li><a href="/guides/'+g[0]+'.html">'+esc(g[1])+'</a></li>';}}).join('');
    $('estim-guides-bloc').hidden=!T.guides.length;
  }}
  function maj(){{
    var T=D[val('travaux')], X=T.types.filter(function(x){{return x.id===val('type');}})[0]||T.types[0], g=val('gamme'), s=parseFloat(f.surface.value);
    var gamme=X.prix&&!X.prix.tous, p=X.prix&&(X.prix[g]||X.prix.tous), c=$('estim-chiffre'), ech=$('estim-echelle');
    var nom=f.querySelector('input[name=travaux]:checked').nextSibling.textContent, prec=T.types.length>1?', '+(/^[A-ZÀ-Ý][a-zà-ÿ]/.test(X.label)?X.label.charAt(0).toLowerCase()+X.label.slice(1):X.label):'';
    $('estim-gammes').hidden=!gamme; ech.hidden=!gamme||!(s>0); c.classList.toggle('est-texte',!p); $('estim-avert').hidden=!p;
    var u=s>1?T.unites:T.unite; $('estim-quoi').textContent=nom+(s>0?', '+fr(s)+' '+u:'');
    var joint='';
    if(!p){{c.textContent='Pas d\\u2019estimation pour ce cas';$('estim-detail').textContent=X.note||'La source ne couvre pas ce cas : nous préférons ne pas donner de chiffre.';}}
    else if(!(s>0)){{c.textContent='';$('estim-detail').textContent='Indiquez une quantité.';}}
    else{{
      var un=p[0]===p[1];
      c.textContent=un?'Environ '+eur(arr(p[0]*s)):eur(arr(p[0]*s))+' à '+eur(arr(p[1]*s));
      $('estim-detail').textContent='Soit '+(un?'environ '+fr(p[0]):fr(p[0])+' à '+fr(p[1]))+'\\u00a0€ par '+T.unite+'.';
      if(gamme){{var a=X.prix.eco[0], b=X.prix.haut[1], w=b-a||1, bar=ech.querySelector('i'); bar.style.left=Math.min(97,(p[0]-a)/w*100)+'%'; bar.style.right=Math.max(0,(b-p[1])/w*100)+'%';}}
      joint=nom+prec+', '+fr(s)+' '+u+(gamme?', niveau '+f.querySelector('input[name=gamme]:checked').nextSibling.textContent.toLowerCase():'')+' : '+c.textContent;
    }}
    var u2='/contact.html?service='+encodeURIComponent(SERV)+(joint?'&estimation='+encodeURIComponent(joint):'');
    $('estim-devis').href=u2; var bp=$('barre-prix'); if(bp){{bp.textContent=c.textContent;bp.nextElementSibling.href=u2;}}
  }}
  var q=new URLSearchParams(location.search).get('t'); if(q&&D[q]) f.querySelector('input[name=travaux][value="'+q+'"]').checked=true;
  document.addEventListener('DOMContentLoaded',maj); travaux(); maj();
  f.addEventListener('change',function(e){{
    if(e.target.name==='travaux'){{travaux(); try{{history.replaceState(null,'','?t='+val('travaux'));}}catch(x){{}}}}
    maj();
  }});
  f.addEventListener('input',maj);
  f.addEventListener('click',function(e){{var b=e.target.closest('[data-pas]'); if(!b) return; f.surface.value=Math.min(2000,Math.max(1,(parseInt(f.surface.value,10)||0)+(+b.dataset.pas))); maj();}});
}})();
</script>"""
    ld = [breadcrumb([("Accueil", "/"), ("Prix des travaux", path)]), faq_jsonld(S["faq"])]
    page(path, S["title"], S["description"], body, ld, lastmod=S["maj"], priority="0.8")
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
        guide_box = (f'<aside class="encart-guide"><span>Le guide qui va avec</span><a href="/guides/{g["slug"]}.html">{esc(g["h1"])}</a></aside>' if g else "")
        autres = [q for q in POSTS if q["slug"] != p["slug"]][:3]
        lies = ("<section class='lies'><h2>À lire aussi</h2><ul>" + "".join(
            f'<li><a href="/journal/{q["slug"]}.html">{esc(q["h1"])}</a></li>' for q in autres) + "</ul></section>") if autres else ""
        corps, som = avec_sommaire(expand(p["body"]))
        body = f"""
{tete(esc(p['h1']), [("Accueil", "/"), ("Journal", "/journal/"), (p['category'], "")], meta=f"Publié le {fr_date(p['date'])}. {p['read']} minutes de lecture.", article=True)}
<main class="wrap corps">
  <article class="texte">
    {aff_notice(texts)}
    <div class="reponse"><span class="reponse__titre">La réponse courte</span>{expand(p['answer'])}</div>
    {corps}
    {guide_box}
    {faq_html(p['faq'])}
    {cta_devis("journal-" + p['slug'])}
    {lies}
    {sources_html(p.get('sources'))}
  </article>
  {colonne(som, "cote-journal")}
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
        page(path, p["title"], p["description"], body, ld, lastmod=p.get("updated", p["date"]), priority="0.7",
             og_type="article", image=p.get("image", "/img/service-renovation.jpg"))

    cats = list(dict.fromkeys(p["category"] for p in POSTS))
    filtres = '<button type="button" value="" aria-pressed="true">Tout</button>' + "".join(
        f'<button type="button" value="{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in sorted(cats))
    lignes = "".join(
        f'<li data-cat="{esc(p["category"])}"><a href="/journal/{p["slug"]}.html"><div class="index__info"><b>{esc(p["category"])}</b><span>{fr_date(p["date"])}</span></div>'
        f'<div><h2>{esc(p["h1"])}</h2><p>{esc(p["description"])}</p></div></a></li>'
        for p in POSTS)
    body = f"""
{tete("Le Journal de l'atelier", [("Accueil", "/"), ("Journal", "")], 'Copropriété, démarches, vente, location, décoration : des réponses claires, avec leurs sources officielles. Pour comparer les matériaux, voir <a href="/guides/">nos guides</a>.')}
<main class="wrap section" style="padding-top:clamp(2rem,4vw,3.5rem)">
  <div class="filtres" role="group" aria-label="Filtrer par thème" hidden>{filtres}</div>
  <ul class="index">{lignes}</ul>
</main>
{newsletter_block("journal-index")}"""
    page("/journal/", f"Journal : conseils rénovation, home staging et déco | {BRAND}",
         "Le Journal d'Ateliers W : conseils pratiques sur la rénovation, la copropriété, le home staging et la décoration à Paris.",
         body, [breadcrumb([("Accueil", "/"), ("Journal", "/journal/")])], priority="0.8")


# ---------------------------------------------------------------- sitemap & robots
def build_sitemap():
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>\n"
                   for p, lm, pr in PAGES)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def build_404():
    body = """
<main class="tete" style="min-height:60vh"><div class="wrap">
<h1>Page introuvable</h1>
<p class="tete__chapeau">Cette page n'existe pas ou a changé d'adresse. Vous cherchiez peut-être nos <a class="lien" href="/realisations.html">réalisations</a>, le <a class="lien" href="/estimateurs/">prix des travaux</a> ou le <a class="lien" href="/journal/">Journal</a>.</p>
<div class="actions" style="margin-top:2rem"><a class="btn" href="/">Revenir à l'accueil</a></div>
</div></main>"""
    write("/404.html", head(f"Page introuvable | {BRAND}", "Page introuvable.", "/404.html", robots="noindex, follow") + header("/404.html") + body + footer("/404.html"))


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
    build_realisations()
    build_professionnels()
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
