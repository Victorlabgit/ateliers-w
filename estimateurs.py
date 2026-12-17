"""Estimateurs de prix de travaux (pages /estimateurs/<slug>.html).

Règle (décision de Victor du 17/12/2026) : uniquement des fourchettes tirées de sources
publiques et datées, affichées sous le résultat. Si la source ne couvre pas un cas
(une gamme, une zone), on n'estime PAS ce cas : mettre None, la page l'explique.

Structure d'un estimateur :
- slug, title (<60 car.), description (140-160), h1, intro (HTML), unite ("m²" …)
- types : liste de {id, label, prix: {zone: {gamme: (min, max) | None}}}
  zones : "paris", "idf", "autre" ; gammes : "eco", "standard", "haut"
  prix en € TTC par unité.
- zone_notes : {zone: texte affiché quand la zone n'est pas estimée}
- methode : HTML court, comment la fourchette est calculée
- sources : [(titre, url)] avec la date dans le titre
- aides : [(titre, url)] liens officiels uniquement (France Rénov', ANAH)
- faq : [(question, réponse)]
- guides : slugs de GUIDES qui renvoient vers cet estimateur
- maj : date ISO de la dernière mise à jour des chiffres

Calcul des chiffres de l'isolation des combles (refaire avec le script du même nom si la
base ADEME ou l'index BT01 change) :
- Base ADEME « Coûts des travaux de rénovation - Isolation » (data.gouv.fr, Licence Ouverte),
  lignes poste_isolation = COMBLES PERDUES / RAMPANTS, surface renseignée (> 5 m²),
  travaux 2015 à 2018 ; prix au m² = cout_total_ht / surface (fourniture + pose, HT).
- Actualisation ligne par ligne avec l'index INSEE BT01 (tous corps d'état, base 2010) :
  moyenne annuelle de l'année des travaux -> octobre 2026 (139,3).
- TVA 5,5 % (travaux d'amélioration énergétique d'un logement de plus de 2 ans).
- Gammes = position dans les prix réellement payés : éco P10-P35, standard P35-P65,
  haut de gamme P65-P90 (déciles/centiles de la distribution actualisée).
- Combles perdus : 305 chantiers ; rampants : 101 chantiers ; AUCUN en Île-de-France
  -> zones paris et idf non estimées.
"""

ESTIMATEURS = [
    {
        "slug": "prix-isolation-combles-m2",
        "title": "Prix isolation des combles au m² : estimateur",
        "description": "Estimez le prix de l'isolation de vos combles au m² selon la surface et la gamme, à partir des coûts réels publiés par l'ADEME. Estimation indicative.",
        "h1": "Prix de l'isolation des combles au m² : l'estimateur",
        "kicker": "Estimateur · Isolation",
        "intro": "<p>Indiquez la surface de combles à isoler, la gamme visée et votre zone : nous calculons une fourchette de prix à partir des <strong>chantiers réellement payés</strong> recensés par l'ADEME, mis à jour avec l'index officiel des prix du bâtiment. Les sources et leur date sont affichées sous le résultat.</p>",
        "unite": "m²",
        "surface_label": "Surface de combles à isoler (m²)",
        "surface_defaut": 60,
        "types": [
            {"id": "perdus", "label": "Combles perdus (non habitables, isolant au sol)",
             "prix": {"autre": {"eco": (23, 33), "standard": (33, 46), "haut": (46, 94)},
                      "idf": None, "paris": None}},
            {"id": "rampants", "label": "Combles aménagés (isolation sous rampants)",
             "prix": {"autre": {"eco": (43, 78), "standard": (78, 115), "haut": (115, 222)},
                      "idf": None, "paris": None}},
        ],
        "zone_notes": {
            "paris": "La base publique de l'ADEME ne contient aucun chantier d'isolation de combles à Paris : nous ne donnons pas de chiffre plutôt que d'en inventer un. Un devis après visite reste la seule façon d'avoir un prix fiable.",
            "idf": "La base publique de l'ADEME ne contient aucun chantier d'isolation de combles en Île-de-France : nous ne donnons pas de chiffre plutôt que d'en inventer un. Un devis après visite reste la seule façon d'avoir un prix fiable.",
        },
        "methode": "Prix fourniture et pose, TVA à 5,5 % comprise, avant aides. Calcul : coûts au m² de 305 chantiers de combles perdus et 101 chantiers sous rampants réalisés de 2015 à 2018 (base ADEME), actualisés chacun avec l'index BT01 de l'INSEE jusqu'à octobre 2026. « Éco » correspond aux prix payés entre le 10<sup>e</sup> et le 35<sup>e</sup> centile, « standard » entre le 35<sup>e</sup> et le 65<sup>e</sup>, « haut de gamme » entre le 65<sup>e</sup> et le 90<sup>e</sup>. Ces chantiers sont situés hors Île-de-France.",
        "sources": [
            ("ADEME, « Coûts des travaux de rénovation – Isolation », data.gouv.fr (enquête 2017-2018, fichier mis à jour le 29/01/2026)",
             "https://www.data.gouv.fr/datasets/couts-des-travaux-de-renovation-isolation"),
            ("INSEE, index BT01 tous corps d'état (base 2010), valeur d'octobre 2026",
             "https://www.insee.fr/fr/statistiques/serie/001710986"),
            ("Service-Public (Entreprendre), « Taux de TVA pour les travaux de rénovation d'un logement », vérifié le 21/02/2026",
             "https://entreprendre.service-public.gouv.fr/vosdroits/F23568"),
        ],
        "aides": [
            ("France Rénov' : aides et conseillers publics", "https://france-renov.gouv.fr/"),
            ("ANAH : MaPrimeRénov'", "https://www.anah.gouv.fr/"),
        ],
        "faq": [
            ("Combien coûte l'isolation des combles perdus au m² ?",
             "Dans les chantiers recensés par l'ADEME et actualisés à octobre 2026, la moitié des isolations de combles perdus ont coûté moins d'environ 40 € TTC le m², fourniture et pose. Les prix vont d'environ 23 € à 94 € le m² selon l'isolant, l'épaisseur, l'accès et l'état des combles."),
            ("Pourquoi l'isolation sous rampants coûte-t-elle plus cher ?",
             "Sous rampants, l'isolant est fixé sous la toiture, entre et sous les chevrons, avec une membrane et souvent un parement : il y a plus de matériaux et de main-d'œuvre que pour un isolant déroulé ou soufflé au sol des combles perdus. Dans la base ADEME, le prix médian au m² est plus de deux fois plus élevé."),
            ("Quelle TVA s'applique à l'isolation des combles ?",
             "Les travaux d'amélioration de la performance énergétique d'un logement achevé depuis plus de deux ans bénéficient du taux réduit de 5,5 %, sous conditions détaillées sur Service-Public. Nos fourchettes l'intègrent."),
        ],
        "guides": ["isolation-murs-par-l-interieur-quelle-technique"],
        "maj": "2026-12-17",
    },
    {
        "slug": "prix-remplacement-fenetres",
        "title": "Prix remplacement fenêtre : estimateur",
        "description": "Estimez le prix du remplacement de vos fenêtres, posées, selon le nombre et la gamme, à partir des chantiers réels recensés par l'ADEME. Estimation indicative.",
        "h1": "Prix du remplacement de fenêtres : l'estimateur",
        "kicker": "Estimateur · Fenêtres",
        "intro": "<p>Indiquez le nombre de fenêtres à remplacer, le matériau, la gamme visée et votre zone : nous calculons une fourchette de prix à partir des <strong>chantiers réellement payés</strong> recensés par l'ADEME, mis à jour avec l'index officiel des prix du bâtiment. Les sources et leur date sont affichées sous le résultat.</p>",
        "unite": "fenêtre",
        "unite_pluriel": "fenêtres",
        "surface_label": "Nombre de fenêtres",
        "surface_defaut": 4,
        "types": [
            {"id": "toutes", "label": "Fenêtre, tous matériaux confondus",
             "prix": {"autre": {"eco": (610, 940), "standard": (940, 1440), "haut": (1440, 2120)},
                      "idf": None, "paris": None}},
            {"id": "pvc", "label": "Fenêtre PVC",
             "prix": {"autre": {"eco": (530, 870), "standard": (870, 1170), "haut": (1170, 1980)},
                      "idf": None, "paris": None}},
            {"id": "alu", "label": "Fenêtre aluminium", "prix": {"autre": None, "idf": None, "paris": None}},
            {"id": "bois", "label": "Fenêtre bois", "prix": {"autre": None, "idf": None, "paris": None}},
        ],
        "type_notes": {
            "alu": "La base de l'ADEME ne compte que 19 fenêtres en aluminium exploitables : trop peu pour une fourchette fiable, nous ne donnons pas de chiffre.",
            "bois": "La base de l'ADEME ne compte que 7 fenêtres en bois exploitables : trop peu pour une fourchette fiable, nous ne donnons pas de chiffre.",
        },
        "zone_notes": {
            "paris": "La base publique de l'ADEME ne contient aucun remplacement de fenêtre à Paris : nous ne donnons pas de chiffre plutôt que d'en inventer un. À Paris, l'accès, l'étage et les règles d'urbanisme (aspect des façades) pèsent sur le prix : seul un devis après visite est fiable.",
            "idf": "La base publique de l'ADEME ne contient aucun remplacement de fenêtre en Île-de-France : nous ne donnons pas de chiffre plutôt que d'en inventer un. Un devis après visite reste la seule façon d'avoir un prix fiable.",
        },
        "methode": "Prix par fenêtre, fourniture et pose, TVA à 5,5 % comprise, avant aides. Calcul : coût par fenêtre de 100 chantiers de remplacement de fenêtres réalisés de 2015 à 2018 (base ADEME, dont 66 en PVC ; dimensions médianes 1,40 m × 1,13 m), actualisé chacun avec l'index BT01 de l'INSEE jusqu'à octobre 2026. « Éco » correspond aux prix payés entre le 10<sup>e</sup> et le 35<sup>e</sup> centile, « standard » entre le 35<sup>e</sup> et le 65<sup>e</sup>, « haut de gamme » entre le 65<sup>e</sup> et le 90<sup>e</sup>. Ces chantiers sont situés hors Île-de-France. Le taux de 5,5 % suppose des fenêtres conformes aux critères de performance thermique fixés par l'administration fiscale ; sinon, la TVA est de 10 %.",
        "sources": [
            ("ADEME, « Coûts des travaux de rénovation – Menuiseries », data.gouv.fr (enquête 2017-2018, fichier mis à jour le 29/01/2026)",
             "https://www.data.gouv.fr/datasets/couts-des-travaux-de-renovation-menuiseries"),
            ("INSEE, index BT01 tous corps d'état (base 2010), valeur d'octobre 2026",
             "https://www.insee.fr/fr/statistiques/serie/001710986"),
            ("Service-Public (Entreprendre), « Taux de TVA pour les travaux de rénovation d'un logement », vérifié le 21/02/2026",
             "https://entreprendre.service-public.gouv.fr/vosdroits/F23568"),
        ],
        "aides": [
            ("France Rénov' : aides et conseillers publics", "https://france-renov.gouv.fr/"),
            ("ANAH : MaPrimeRénov'", "https://www.anah.gouv.fr/"),
        ],
        "faq": [
            ("Combien coûte le remplacement d'une fenêtre ?",
             "Dans les chantiers recensés par l'ADEME et actualisés à octobre 2026, la moitié des fenêtres remplacées ont coûté moins d'environ 1 140 € TTC l'unité, pose comprise. Les prix vont d'environ 610 € à 2 120 € selon le matériau, les dimensions, le vitrage et la pose."),
            ("Une fenêtre PVC coûte-t-elle moins cher qu'une fenêtre en aluminium ?",
             "Dans la base ADEME, le prix médian d'une fenêtre PVC posée (environ 960 € TTC actualisés) est nettement inférieur à celui des fenêtres en aluminium, mais l'échantillon aluminium est trop petit pour une fourchette fiable. Notre <a href='/guides/fenetres-pvc-bois-aluminium-ou-mixte.html'>comparatif des fenêtres PVC, bois, aluminium et mixtes</a> détaille les autres critères."),
            ("Faut-il une autorisation pour changer ses fenêtres ?",
             "Si le remplacement modifie l'aspect extérieur (matériau, couleur, découpage), une déclaration préalable de travaux est en principe nécessaire, et en copropriété l'accord de l'assemblée générale peut l'être aussi. Les règles sont détaillées sur {{lien:Service-Public fenêtres urbanisme|Service-Public}}."),
        ],
        "guides": ["fenetres-pvc-bois-aluminium-ou-mixte"],
        "maj": "2026-12-17",
    },
    {
        "slug": "prix-ravalement-isolation-exterieure-m2",
        "title": "Prix ravalement avec isolation extérieure au m²",
        "description": "Estimez le prix d'un ravalement avec isolation thermique par l'extérieur au m² de façade, selon la gamme, à partir des coûts réels publiés par l'ADEME.",
        "h1": "Prix du ravalement avec isolation par l'extérieur au m² : l'estimateur",
        "kicker": "Estimateur · Façade",
        "intro": "<p>Indiquez la surface de façade à isoler, la gamme visée et votre zone : nous calculons une fourchette de prix pour une <strong>isolation thermique par l'extérieur</strong>, le ravalement qui isole les murs, à partir des chantiers réellement payés recensés par l'ADEME. Pour un ravalement simple (nettoyage, enduit, peinture), nous n'avons pas trouvé de source publique fiable : nous ne l'estimons pas.</p>",
        "unite": "m²",
        "surface_label": "Surface de façade à isoler (m²)",
        "surface_defaut": 100,
        "types": [
            {"id": "ite", "label": "Isolation thermique par l'extérieur (enduit ou bardage)",
             "prix": {"autre": {"eco": (106, 184), "standard": (184, 222), "haut": (222, 273)},
                      "idf": None, "paris": None}},
            {"id": "simple", "label": "Ravalement simple, sans isolation", "prix": {"autre": None, "idf": None, "paris": None}},
        ],
        "type_notes": {
            "simple": "Nous n'avons trouvé aucune source publique et datée (fédération, organisme public) donnant le prix d'un ravalement sans isolation : nous ne l'estimons pas. Un devis après visite de la façade est indispensable.",
        },
        "zone_notes": {
            "paris": "La base publique de l'ADEME ne contient aucun chantier d'isolation par l'extérieur à Paris : nous ne donnons pas de chiffre. À Paris, l'échafaudage sur voie publique, la nature de la façade et les règles d'urbanisme pèsent fortement sur le prix : seul un devis après visite est fiable.",
            "idf": "La base publique de l'ADEME ne contient qu'un seul chantier d'isolation par l'extérieur en Île-de-France : trop peu pour une fourchette, nous ne donnons pas de chiffre.",
        },
        "methode": "Prix fourniture et pose, TVA à 5,5 % comprise, avant aides. Calcul : coûts au m² de 237 chantiers d'isolation thermique par l'extérieur réalisés de 2014 à 2018 (base ADEME), actualisés chacun avec l'index BT01 de l'INSEE jusqu'à octobre 2026. « Éco » correspond aux prix payés entre le 10<sup>e</sup> et le 35<sup>e</sup> centile, « standard » entre le 35<sup>e</sup> et le 65<sup>e</sup>, « haut de gamme » entre le 65<sup>e</sup> et le 90<sup>e</sup>. Ces chantiers sont situés hors Île-de-France, pour l'essentiel en maison individuelle.",
        "sources": [
            ("ADEME, « Coûts des travaux de rénovation – Isolation », data.gouv.fr (enquête 2017-2018, fichier mis à jour le 29/01/2026)",
             "https://www.data.gouv.fr/datasets/couts-des-travaux-de-renovation-isolation"),
            ("INSEE, index BT01 tous corps d'état (base 2010), valeur d'octobre 2026",
             "https://www.insee.fr/fr/statistiques/serie/001710986"),
            ("Service-Public (Entreprendre), « Taux de TVA pour les travaux de rénovation d'un logement », vérifié le 21/02/2026",
             "https://entreprendre.service-public.gouv.fr/vosdroits/F23568"),
        ],
        "aides": [
            ("France Rénov' : aides et conseillers publics", "https://france-renov.gouv.fr/"),
            ("ANAH : MaPrimeRénov'", "https://www.anah.gouv.fr/"),
        ],
        "faq": [
            ("Combien coûte une isolation par l'extérieur au m² ?",
             "Dans les chantiers recensés par l'ADEME et actualisés à octobre 2026, la moitié des isolations par l'extérieur ont coûté moins d'environ 204 € TTC le m² de façade, fourniture et pose. Les prix vont d'environ 106 € à 273 € le m² selon l'isolant, la finition (enduit ou bardage), l'accès et l'état du mur."),
            ("Le ravalement est-il obligatoire à Paris ?",
             "Oui : à Paris, les façades doivent être tenues en bon état de propreté, et la Ville peut imposer un ravalement, en principe tous les dix ans. Les règles sont détaillées sur {{lien:Service-Public ravalement|Service-Public}}."),
            ("Faut-il isoler la façade lors d'un ravalement ?",
             "La loi prévoit une obligation d'isolation lors d'un ravalement important, avec des exceptions (impossibilité technique, coût disproportionné, aspect de la façade protégé). Ce cas se vérifie avec un professionnel, et en copropriété il se décide en assemblée générale."),
        ],
        "guides": ["isolation-murs-par-l-interieur-quelle-technique"],
        "maj": "2026-12-17",
    },
]
