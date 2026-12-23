"""Simulateur de prix de travaux : UNE seule page /estimateurs/ avec un choix de travaux.
(Décisions de Victor du 17/12/2026 : sources publiques datées affichées sous le résultat ;
guides de prix de fabricants acceptés (La Maison Saint-Gobain) ; un seul simulateur.)

Règles :
- Chaque fourchette vient d'une source nommée et datée (champ "sources" du travail).
- Un cas que la source ne couvre pas n'est PAS estimé : prix None + "note".
- Pas de choix de ville (retiré le 17/12, décision de Victor) : aucune source ne donne de prix
  propre à Paris ; la note zone_note le dit sous le résultat.
- Le choix de gamme n'apparaît que si la source distingue des gammes (sinon {"tous": ...}).
- prix d'un type : {"eco": (min, max), "standard": (...), "haut": (...)} ou {"tous": (min, max)}
  quand la source ne distingue pas de gamme. min == max -> affiché « environ ».
- Unité : prix par "unite" (m² ou fenêtre), multiplié par la quantité saisie.

Calcul des chiffres ADEME (combles, fenêtres, isolation par l'extérieur) :
base ADEME « Coûts des travaux de rénovation » (data.gouv.fr, Licence Ouverte), chantiers
2014/2015-2018, prix unitaire = cout_total_ht / surface (ou / nb_ouvertures), actualisé ligne
par ligne avec l'index INSEE BT01 (moyenne de l'année des travaux -> oct. 2026 = 139,3 ;
bdm.insee.fr série 001710986), TVA 5,5 %, gammes = centiles P10-P35 / P35-P65 / P65-P90,
au moins ~30 chantiers par case. Aucun chantier francilien dans ces sélections.
"""

ADEME_ZONE = ("Chiffres calculés sur des chantiers situés hors Île-de-France : la base publique de l'ADEME "
              "n'en contient aucun (ou presque) à Paris et en Île-de-France. À Paris, l'accès, l'étage et les "
              "contraintes de copropriété pèsent souvent sur le prix : seul un devis après visite est fiable.")
SG_ZONE = ("Moyenne nationale : la source ne donne pas de prix propre à Paris ou à l'Île-de-France. "
           "Seul un devis après visite tient compte de votre logement.")

BT01 = ("INSEE, index BT01 tous corps d'état (base 2010), valeur d'octobre 2026",
        "https://www.insee.fr/fr/statistiques/serie/001710986")
TVA = ("Service-Public (Entreprendre), « Taux de TVA pour les travaux de rénovation d'un logement », vérifié le 21/02/2026",
       "https://entreprendre.service-public.gouv.fr/vosdroits/F23568")
ADEME_ISO = ("ADEME, « Coûts des travaux de rénovation – Isolation », data.gouv.fr (enquête 2017-2018, fichier mis à jour le 29/01/2026)",
             "https://www.data.gouv.fr/datasets/couts-des-travaux-de-renovation-isolation")
GAMMES_ADEME = ("« Éco » correspond aux prix payés entre le 10<sup>e</sup> et le 35<sup>e</sup> centile, « standard » "
                "entre le 35<sup>e</sup> et le 65<sup>e</sup>, « haut de gamme » entre le 65<sup>e</sup> et le 90<sup>e</sup>.")

TRAVAUX = [
    {
        "id": "salle-de-bain", "label": "Salle de bain", "unite": "m²", "quantite": "Surface de la salle de bain (m²)", "defaut": 5,
        "types": [
            {"id": "renovation", "label": "Rénovation complète", "prix": {"eco": (1000, 1000), "standard": (2000, 2000), "haut": (3000, 3000)}},
            {"id": "rafraichissement", "label": "Rafraîchissement", "prix": {"eco": (400, 400), "standard": (600, 600), "haut": (800, 800)}},
        ],
        "methode": "Prix moyens au m², fourniture et pose, TVA comprise, sur une moyenne nationale, pour les niveaux entrée, moyenne et haut de gamme indiqués par la source. La source signale que le prix au m² baisse quand la surface augmente.",
        "zone_note": SG_ZONE,
        "sources": [("La Maison Saint-Gobain, « Prix d'une rénovation de salle de bain », mis à jour le 13/02/2026",
                     "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/renovation-de-la-salle-de-bain/prix-d-une-salle-de-bain")],
        "guides": ["douche-italienne-ou-receveur-extra-plat", "wc-suspendu-a-poser-ou-broyeur"],
    },
    {
        "id": "cuisine", "label": "Cuisine", "unite": "m²", "quantite": "Surface de la cuisine (m²)", "defaut": 8,
        "types": [
            {"id": "complete", "label": "Rénovation complète", "prix": {"tous": (1200, 2500)}},
            {"id": "partielle", "label": "Rénovation partielle (façades, plan de travail, crédence, sol, murs)", "prix": {"tous": (460, 630)}},
            {"id": "rafraichissement", "label": "Rafraîchissement (peinture, poignées, robinetterie, éclairage, sol)", "prix": {"tous": (180, 240)}},
        ],
        "methode": "Prix au m² selon le niveau de rénovation, d'après la source, qui ne distingue pas de gamme : la fourchette est la même pour éco, standard et haut de gamme. Le prix moyen d'une rénovation complète y est de 1 850 € TTC le m², fourni et posé.",
        "zone_note": SG_ZONE,
        "sources": [("La Maison Saint-Gobain, « Travaux de rénovation de cuisine : prix au m² », mis à jour le 08/12/2026",
                     "https://www.lamaisonsaintgobain.fr/cuisines/conseils/penser-sa-cuisine/travaux-renovation-cuisine")],
        "guides": ["plan-de-travail-cuisine-quel-materiau-choisir", "credence-cuisine-carrelage-verre-inox-ou-stratifie"],
    },
    {
        "id": "peinture", "label": "Peinture", "unite": "m²", "quantite": "Surface à peindre (m² de murs ou de plafond)", "defaut": 40,
        "types": [
            {"id": "murs", "label": "Murs", "prix": {"eco": (20, 35), "standard": (25, 45), "haut": (50, 65)}},
            {"id": "plafond", "label": "Plafond", "prix": {"eco": (50, 65), "standard": (55, 70), "haut": (65, 80)}},
        ],
        "methode": "Prix TTC au m², main-d'œuvre comprise, hors dépose de l'ancien revêtement. Gammes selon les catégories de la source : « éco » = peinture blanche, « standard » = peinture en couleur, « haut de gamme » = peinture à effets (béton ciré, métallisée…). Attention : la surface à peindre n'est pas la surface au sol.",
        "zone_note": SG_ZONE,
        "sources": [("La Maison Saint-Gobain, « Prix peinture au m² », mis à jour le 07/12/2026",
                     "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/prix-peinture-au-m2")],
        "guides": ["finition-peinture-mate-velours-satinee-brillante"],
    },
    {
        "id": "parquet", "label": "Parquet", "unite": "m²", "quantite": "Surface de sol (m²)", "defaut": 20,
        "types": [
            {"id": "parquet", "label": "Pose de parquet ou de sol stratifié", "prix": {"eco": (69, 91), "standard": (95, 151), "haut": (149, 212)}},
        ],
        "methode": "Prix TTC au m², fourni et posé. Gammes selon les catégories de la source : « éco » = sol stratifié, « standard » = parquet contrecollé, « haut de gamme » = parquet massif. Le haut de chaque fourchette correspond notamment à un ancien revêtement à déposer.",
        "zone_note": SG_ZONE,
        "sources": [("La Maison Saint-Gobain, « Prix de pose d'un parquet au m² », mis à jour le 02/02/2026",
                     "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/prix-pose-parquet")],
        "guides": ["revetement-de-sol-parquet-stratifie-vinyle-carrelage"],
    },
    {
        "id": "electricite", "label": "Électricité (mise aux normes)", "unite": "m²", "quantite": "Surface du logement (m²)", "defaut": 50,
        "types": [
            {"id": "normes", "label": "Rénovation du circuit, installation encastrée aux normes", "prix": {"tous": (70, 110)}},
            {"id": "complete", "label": "Rénovation complète de l'installation", "prix": {"tous": (125, 200)}},
        ],
        "methode": "Prix au m² de logement indiqués par la source, qui ne précise pas s'ils sont TTC ou HT et ne distingue pas de gamme : la fourchette est la même pour éco, standard et haut de gamme.",
        "zone_note": SG_ZONE,
        "sources": [("La Maison Saint-Gobain, « Prix des travaux d'électricité », mis à jour le 27/05/2025",
                     "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-l-electricite/prix-renovation-electrique-travaux-electricite")],
        "guides": ["radiateur-electrique-convecteur-rayonnant-ou-inertie"],
    },
    {
        "id": "facade", "label": "Ravalement de façade", "unite": "m²", "quantite": "Surface de façade (m²)", "defaut": 100,
        "types": [
            {"id": "global", "label": "Ravalement (selon l'état de la façade)", "prix": {"tous": (50, 100)}},
            {"id": "peinture", "label": "Mise en peinture de la façade", "prix": {"tous": (50, 75)}},
            {"id": "enduit", "label": "Projection d'enduit", "prix": {"tous": (50, 70)}},
            {"id": "ite", "label": "Avec isolation thermique par l'extérieur", "prix": {"eco": (106, 184), "standard": (184, 222), "haut": (222, 273)}},
        ],
        "methode": "Ravalement sans isolation : prix au m² de la source, qui ne précise pas TTC ou HT et ne distingue pas de gamme. Avec isolation par l'extérieur : coûts au m² de 237 chantiers 2014-2018 de la base ADEME (hors Île-de-France), actualisés avec l'index BT01 de l'INSEE jusqu'à octobre 2026, TVA 5,5 % comprise ; " + GAMMES_ADEME,
        "zone_note": SG_ZONE,
        "sources": [("La Maison Saint-Gobain, « Le prix d'un ravalement de façade », mis à jour le 25/08/2026",
                     "https://www.lamaisonsaintgobain.fr/facades/conseils/avant-de-vous-lancer-dans-les-travaux-de-facades/le-prix-d-un-ravalement-de-facade"),
                    ADEME_ISO, BT01, TVA],
        "guides": ["isolation-murs-par-l-interieur-quelle-technique"],
    },
    {
        "id": "combles", "label": "Isolation des combles", "unite": "m²", "quantite": "Surface de combles à isoler (m²)", "defaut": 60,
        "types": [
            {"id": "perdus", "label": "Combles perdus (isolant au sol)", "prix": {"eco": (23, 33), "standard": (33, 46), "haut": (46, 94)}},
            {"id": "rampants", "label": "Combles aménagés (sous rampants)", "prix": {"eco": (43, 78), "standard": (78, 115), "haut": (115, 222)}},
        ],
        "methode": "Prix fourniture et pose, TVA à 5,5 % comprise, avant aides : coûts au m² de 305 chantiers de combles perdus et 101 sous rampants (2015-2018, base ADEME), actualisés avec l'index BT01 de l'INSEE jusqu'à octobre 2026. " + GAMMES_ADEME,
        "zone_note": ADEME_ZONE,
        "sources": [ADEME_ISO, BT01, TVA],
        "guides": ["isolation-murs-par-l-interieur-quelle-technique"],
    },
    {
        "id": "fenetres", "label": "Remplacement de fenêtres", "unite": "fenêtre", "unites": "fenêtres", "quantite": "Nombre de fenêtres", "defaut": 4,
        "types": [
            {"id": "toutes", "label": "Tous matériaux confondus", "prix": {"eco": (610, 940), "standard": (940, 1440), "haut": (1440, 2120)}},
            {"id": "pvc", "label": "PVC", "prix": {"eco": (530, 870), "standard": (870, 1170), "haut": (1170, 1980)}},
            {"id": "alu", "label": "Aluminium", "prix": None, "note": "La base de l'ADEME ne compte que 19 fenêtres en aluminium exploitables : trop peu pour une fourchette fiable, nous ne donnons pas de chiffre."},
            {"id": "bois", "label": "Bois", "prix": None, "note": "La base de l'ADEME ne compte que 7 fenêtres en bois exploitables : trop peu pour une fourchette fiable, nous ne donnons pas de chiffre."},
        ],
        "methode": "Prix par fenêtre, fourniture et pose, TVA à 5,5 % comprise, avant aides : 100 remplacements de fenêtres 2015-2018 de la base ADEME (dont 66 en PVC ; dimensions médianes 1,40 m × 1,13 m), actualisés avec l'index BT01 de l'INSEE jusqu'à octobre 2026. " + GAMMES_ADEME + " Le taux de 5,5 % suppose des fenêtres conformes aux critères de performance fixés par l'administration fiscale ; sinon, la TVA est de 10 %.",
        "zone_note": ADEME_ZONE,
        "sources": [("ADEME, « Coûts des travaux de rénovation – Menuiseries », data.gouv.fr (enquête 2017-2018, fichier mis à jour le 29/01/2026)",
                     "https://www.data.gouv.fr/datasets/couts-des-travaux-de-renovation-menuiseries"), BT01, TVA],
        "guides": ["fenetres-pvc-bois-aluminium-ou-mixte"],
    },
]

SIMULATEUR = {
    "path": "/estimateurs/",
    "title": "Prix des travaux au m² : simulateur, Paris et France",
    "description": "Simulez le prix de vos travaux au m² (salle de bain, cuisine, peinture, parquet, électricité, façade, isolation, fenêtres), sources datées affichées.",
    "h1": "Simulateur de prix de travaux au m²",
    "intro": "<p>Choisissez vos travaux, la surface (ou le nombre de fenêtres) et, quand la source le permet, la gamme : le simulateur affiche une fourchette de prix tirée de sources publiques et datées, indiquées sous le résultat. Quand une source ne couvre pas un cas, nous ne l'estimons pas.</p>",
    "aides": [("France Rénov' : aides et conseillers publics", "https://france-renov.gouv.fr/"),
              ("ANAH : MaPrimeRénov'", "https://www.anah.gouv.fr/")],
    "faq": [
        ("Combien coûte la rénovation d'une salle de bain au m² ?",
         "D'après le guide de prix de La Maison Saint-Gobain mis à jour le 13/02/2026, une rénovation complète coûte en moyenne 2 000 € TTC le m² fourni et posé, de 1 000 € en entrée de gamme à 3 000 € en haut de gamme, sur une moyenne nationale. Un simple rafraîchissement y est indiqué de 400 à 800 € le m²."),
        ("Quel est le prix de la peinture au m² ?",
         "Selon La Maison Saint-Gobain (mise à jour du 07/12/2026), comptez de 20 à 35 € TTC le m² pour des murs en blanc, de 25 à 45 € en couleur et de 50 à 65 € pour une peinture à effets, main-d'œuvre comprise et hors dépose de l'ancien revêtement. Les plafonds sont indiqués de 50 à 80 € le m²."),
        ("Pourquoi le simulateur ne donne-t-il pas un prix propre à Paris ?",
         "Aucune des sources publiques et datées que nous utilisons ne publie de prix spécifique à Paris ou à l'Île-de-France : ce sont des moyennes nationales ou des chantiers situés hors Île-de-France. Nous préférons le dire plutôt qu'inventer une majoration. Pour un prix parisien fiable, seul un devis après visite compte."),
    ],
    "maj": "2026-12-17",
}

# anciennes pages séparées (17/12/2026) -> redirigées vers le simulateur, travaux présélectionné
ANCIENNES = {
    "prix-isolation-combles-m2": "combles",
    "prix-remplacement-fenetres": "fenetres",
    "prix-ravalement-isolation-exterieure-m2": "facade",
}
