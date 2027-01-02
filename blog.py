"""Journal (blog) d'Ateliers W.

Chaque article : slug, title (<60 car.), h1, description (140-160 car.), date (ISO, Europe/Paris),
category (Rénovation, Copropriété, Home staging, Décoration, Vendre / louer, Aides & règles),
read (minutes), guide (slug d'un guide de content.py ou None), image (optionnel),
answer (HTML : réponse directe en 2-3 phrases), body (HTML : 4-6 <h2>), faq [(q, réponse HTML)],
sources [(titre, url)] — sources officielles uniquement.

Liens sortants : {{lien:Clé}} ou {{lien:Clé|texte}} (Clé dans LINKS de build.py).
Liens internes : <a href="/guides/<slug>.html"> et <a href="/journal/<slug>.html">.
Règles : 600 à 1 100 mots, jamais de prix / chiffres / avis inventés, aucun nom de personne.
Insérer les nouveaux articles EN HAUT de la liste.
"""

POSTS = [
    {
        "slug": "mauvaises-odeurs-logement-a-vendre-que-faire",
        "title": "Mauvaises odeurs dans un logement à vendre : que faire ?",
        "h1": "Mauvaises odeurs dans un logement à vendre : les traiter avant les visites",
        "description": "Mauvaises odeurs dans un logement à vendre : tabac, humidité ou canalisations, trouver la cause, aérer, nettoyer et repeindre avant les visites, sans parfum.",
        "date": "2027-01-02",
        "category": "Home staging",
        "read": 6,
        "guide": "vmc-simple-flux-hygroreglable-ou-double-flux",
        "image": "/img/og/mauvaises-odeurs-logement-a-vendre-que-faire.jpg",
        "answer": """<p>Traitez la cause plutôt que l'odeur : un parfum d'intérieur ne fait que la couvrir, et Santé.fr rappelle que bougies, encens et désodorisants dégradent l'air intérieur. Aérez en grand chaque jour, faites couler l'eau dans les siphons, traitez l'humidité à sa source et lavez les textiles, puis repeignez les murs jaunis par le tabac sur une <strong>sous-couche isolante</strong> prévue pour la nicotine.</p>""",
        "body": """<p>Une odeur de tabac, de renfermé ou d'égout se sent dès la porte d'entrée. Avant de mettre en vente, traitez les <strong>mauvaises odeurs dans un logement à vendre</strong> à leur source : c'est plus durable qu'un parfum, et plus sain. Nos sources, consultées le 2 janvier 2027 : les recommandations de Santé.fr sur {{lien:Santé.fr aérer logement|l'aération du logement}} (RecoSanté, 24 juillet 2025) et sur {{lien:Santé.fr qualité air intérieur|la qualité de l'air intérieur}} (25 février 2025), le guide de La Maison Saint-Gobain sur {{lien:Saint-Gobain odeurs canalisations|les odeurs de canalisation}} (mis à jour le 5 juin 2026) et la {{lien:Tollens Tol Isole Spray|fiche technique d'une sous-couche isolante Tollens}} (juillet 2018).</p>

<h2>Pourquoi ne pas masquer l'odeur</h2>
<p>Bougie parfumée, diffuseur, spray : le réflexe est tentant avant une visite. Santé.fr met pourtant en garde contre ces « faux dépolluants » : l'encens, les parfums d'intérieur, les désodorisants, les bougies et le papier d'Arménie « diffusent des substances chimiques (benzène, formaldéhyde, etc.) dans l'air et dégradent sa qualité ». Sa règle tient en une phrase : « le propre n'a pas d'odeur ». Quant aux purificateurs d'air et aux plantes « dépolluantes », la même page note que leur efficacité « n'a pas été prouvée » (voir notre article sur les <a href="/journal/plantes-depolluantes-purifient-elles-vraiment-l-air.html">plantes dépolluantes</a>).</p>
<p>Il y a une autre raison : une odeur d'humidité signale souvent un défaut. La couvrir pendant les visites est une mauvaise idée, comme nous l'expliquions à propos du <a href="/journal/home-staging-vices-caches-que-peut-on-rafraichir.html">home staging et des vices cachés</a>.</p>

<h2>Aérer en grand, même en hiver</h2>
<p>L'aération reste le premier geste. Santé.fr recommande d'ouvrir grand les fenêtres « pendant 5 à 10 minutes tous les jours, hiver comme été », systématiquement après la douche, pendant et après le ménage ou la cuisine, et « pendant et longtemps après » le bricolage ou l'installation de meubles neufs. En hiver, baissez pendant ce temps les radiateurs situés sous les fenêtres.</p>
<p>Une VMC ou des grilles d'aération ne suffisent pas à elles seules, précise la page, mais elles doivent fonctionner : le ministère de la Santé demande de les entretenir régulièrement. Bouches encrassées, entrées d'air bouchées : c'est le moment de les nettoyer, ou de revoir le système (voir notre guide <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC simple flux, hygroréglable ou double flux</a>). Le logement est vide et vous n'y passez que pour les visites ? Ouvrez les fenêtres à chaque passage.</p>

<h2>Odeur d'égout : siphons, joints et évacuations</h2>
<p>Selon La Maison Saint-Gobain, les odeurs de canalisation viennent le plus souvent d'un siphon encrassé, d'un bouchon, d'un siphon asséché ou d'un problème de ventilation du réseau d'évacuation ; une fuite ou un joint usé peut aussi favoriser moisissures et bactéries. Le guide conseille de commencer par identifier la source, point d'eau par point d'eau.</p>
<ul>
<li><strong>Un siphon sec</strong> laisse remonter les odeurs : dans un logement inoccupé, faites couler l'eau de chaque évier, lavabo, douche et WC à chaque passage.</li>
<li><strong>Un siphon encrassé</strong> : le guide cite le bicarbonate de soude et le vinaigre blanc comme une solution naturelle efficace.</li>
<li><strong>Une odeur qui persiste</strong> malgré le nettoyage : il recommande un diagnostic par un plombier.</li>
</ul>

<h2>Odeur d'humidité ou de moisi : traiter la cause</h2>
<p>Le ministère de la Santé relie les moisissures à une humidité excessive : dégât des eaux, infiltrations, remontées d'humidité par le sol, ponts thermiques, ou mauvaise aération combinée à des activités qui produisent beaucoup d'humidité, comme la cuisine, le linge séché à l'intérieur ou la douche. Il recommande d'identifier et de supprimer la source d'humidité, de nettoyer les taches et d'aérer régulièrement.</p>
<p>Repeindre sans avoir réglé la cause ne règle rien : notre article <a href="/journal/moisissures-sur-un-mur-que-faire-avant-de-repeindre.html">moisissures sur un mur : que faire avant de repeindre ?</a> détaille les étapes. Dans une salle de bains, refaites les joints noircis avant les photos de l'annonce.</p>

<h2>Odeur de tabac : textiles, murs et plafonds</h2>
<p>Après des années de tabac, l'odeur ne tient pas qu'à l'air : elle imprègne les rideaux, les tapis et le canapé, et les murs comme les plafonds jaunissent. L'ordre des opérations compte.</p>
<ul>
<li><strong>Les textiles</strong> : lavez ce qui se lave et sortez le reste pendant la vente. C'est aussi l'occasion de <a href="/journal/desencombrer-avant-de-vendre-que-faire-des-meubles.html">désencombrer</a>.</li>
<li><strong>Les murs et plafonds</strong> : lessivez-les, puis laissez sécher.</li>
<li><strong>La sous-couche</strong> : les fabricants proposent des sous-couches dites isolantes. La fiche technique de l'aérosol Tol Isole Spray de Tollens annonce par exemple un « excellent pouvoir isolant des taches : auréoles d'eau séchées, suie, nicotine, tanin » et vise les « supports souillés de nicotine ». Ce produit en solvant couvre 1 à 2 m² par aérosol : il sert aux zones tachées, et pour une pièce entière le produit se choisit avec le peintre selon l'état des murs.</li>
<li><strong>La peinture de finition</strong> : préférez un produit étiqueté A+, la classe qui indique, selon le ministère de la Santé, « un niveau d'émission très peu élevé ». Aérez pendant et longtemps après les travaux.</li>
</ul>

<h2>La veille et le jour des visites</h2>
<ul>
<li>Pas de bougie, d'encens ni de diffuseur, et pas de plat très odorant la veille.</li>
<li>Videz les poubelles et sortez litières et paniers d'animaux.</li>
<li>Faites couler l'eau dans les points d'eau peu utilisés.</li>
<li>Ouvrez grand les fenêtres quelques minutes avant l'arrivée des visiteurs, puis refermez et laissez le chauffage reprendre.</li>
<li>Préparez le logement de la même façon pour les photos (voir <a href="/journal/annonce-immobiliere-mentions-obligatoires-photos.html">annonce immobilière : mentions obligatoires et photos</a>).</li>
</ul>
<p>Murs jaunis par le tabac, joints noircis, VMC à reprendre, taches d'humidité : décrivez le logement dans une <a href="/contact.html">demande de devis</a>. Nous remettons en état avant la mise en vente et préparons la présentation du bien avec notre <a href="/home-staging-paris.html">home staging à Paris</a>.</p>""",
        "faq": [
            ("Une bougie parfumée avant une visite, est-ce une bonne idée ?", "<p>Non. Santé.fr range les bougies, l'encens, les parfums d'intérieur et les désodorisants parmi les « faux dépolluants » : ils diffusent des substances comme le benzène ou le formaldéhyde et dégradent la qualité de l'air. Mieux vaut un logement aéré et propre : « le propre n'a pas d'odeur », rappelle la page.</p>"),
            ("Combien de temps faut-il aérer en hiver ?", "<p>Santé.fr recommande 5 à 10 minutes par jour, fenêtres grandes ouvertes, hiver comme été, en baissant pendant ce temps les radiateurs situés sous les fenêtres. Aérez aussi après la douche, et pendant et après la cuisine et le ménage.</p>"),
            ("Le bicarbonate et le vinaigre suffisent-ils pour une odeur de canalisation ?", "<p>Pour un siphon encrassé, La Maison Saint-Gobain les cite comme une solution naturelle efficace. Si l'odeur persiste après le nettoyage, elle peut venir d'un bouchon, d'une fuite, d'un joint usé ou de la ventilation du réseau : le guide recommande alors un diagnostic par un plombier.</p>"),
            ("Faut-il tout repeindre dans un appartement où l'on a fumé ?", "<p>Pas forcément. Si les murs et les plafonds n'ont pas jauni, le lavage des textiles, le lessivage et l'aération peuvent suffire. S'ils ont jauni, lessivez, appliquez une sous-couche isolante prévue pour la nicotine, puis une peinture de finition, de préférence étiquetée A+.</p>"),
            ("Un purificateur d'air peut-il remplacer l'aération ?", "<p>Non, selon Santé.fr : l'efficacité des purificateurs d'air et des plantes « dépolluantes » « n'a pas été prouvée » en conditions réelles, et l'aération reste « la seule façon de renouveler l'air de son logement ».</p>"),
        ],
        "sources": [
            ("Santé.fr — Comment aérer son logement pour améliorer l'air intérieur ? (RecoSanté, publié le 24 juillet 2025)", "https://www.sante.fr/comment-aerer-son-logement-pour-ameliorer-lair-interieur"),
            ("Santé.fr — Qualité de l'air intérieur : comment agir ? Recommandations (ministère de la Santé, publié le 25 février 2025)", "https://www.sante.fr/qualite-de-lair-interieur-comment-agir-recommandations"),
            ("La Maison Saint-Gobain — Mauvaise odeur de canalisation : comment s'en débarrasser ? (mis à jour le 5 juin 2026)", "https://www.lamaisonsaintgobain.fr/guides-travaux/questions-travaux/canalisations-et-mauvaises-odeurs-que-faire"),
            ("Tollens — Fiche technique Tol Isole Spray (juillet 2018)", "https://www.tollens.com/download/fiche_technique/TBA_TOISSP/1/Tol+Isole+Spray-fiche_technique.pdf"),
        ],
    },
    {
        "slug": "augmenter-le-loyer-apres-travaux",
        "title": "Augmenter le loyer après travaux : est-ce possible ?",
        "h1": "Augmenter le loyer après travaux : que permet la loi à Paris ?",
        "description": "Augmenter le loyer après travaux : accord du locataire en cours de bail, hausse encadrée entre deux locataires, plafond à Paris et gel des logements F ou G.",
        "date": "2027-01-01",
        "category": "Vendre / louer",
        "read": 6,
        "guide": "revetement-de-sol-parquet-stratifie-vinyle-carrelage",
        "image": "/img/og/augmenter-le-loyer-apres-travaux.jpg",
        "answer": """<p>Oui, dans les cas prévus par la loi, mais jamais pour un logement classé F ou G. En cours de bail, le loyer d'un logement loué vide peut être majoré après des <strong>travaux d'amélioration</strong> si le locataire l'accepte, par une clause du bail ou un avenant. Entre deux locataires, en zone tendue comme à Paris et dans une grande partie de l'Île-de-France, le loyer annuel peut augmenter de 15 % du coût TTC des travaux s'ils atteignent la moitié de la dernière année de loyer ; à Paris, à Est Ensemble et à Plaine Commune, il reste plafonné par le loyer de référence majoré.</p>""",
        "body": """<p>Vous rénovez un appartement loué, ou celui que votre locataire vient de quitter : peut-on <strong>augmenter le loyer après travaux</strong> ? Tout dépend du moment, de la commune et du DPE. Nos sources, consultées le 1er janvier 2027 : les fiches Service-Public sur {{lien:Service-Public encadrement loyers zone tendue|l'encadrement des loyers en zone tendue}} (vérifiée le 24 novembre 2026) et sur {{lien:Service-Public hausse loyer en cours de bail|la hausse du loyer en cours de bail}} (8 août 2025), et l'{{lien:ANIL encadrement évolution loyers 2026|analyse de l'ANIL}} du décret du 20 juillet 2026, applicable aux baux conclus ou renouvelés jusqu'au 31 juillet 2027.</p>

<h2>Travaux d'amélioration : de quoi parle-t-on ?</h2>
<p>La loi ne les définit pas : l'ANIL rappelle qu'ils s'apprécient au cas par cas. Service-Public en donne la {{lien:Service-Public travaux d'amélioration définition|définition courante}} : des travaux qui apportent au logement un équipement ou un service nouveau ou de qualité supérieure, une baisse des dépenses d'entretien, ou plus de sécurité. Exemples cités : un parquet, un digicode, un ascenseur. Les juges ont aussi retenu, selon l'ANIL, une ventilation ou un ensemble de travaux (maçonnerie, carrelage, menuiseries, portes-fenêtres, électricité remise à neuf), mais pas le remplacement d'une chaudière défaillante : réparer ou remplacer à l'identique relève plutôt de l'entretien (voir les <a href="/journal/travaux-logement-loue-droits-bailleur.html">travaux à la charge du bailleur</a>).</p>

<h2>Pendant le bail : l'accord du locataire</h2>
<p>En cours de bail, le loyer ne bouge en principe qu'une fois par an, par la révision indexée sur l'IRL prévue au bail. Pour un logement loué vide, Service-Public décrit deux exceptions :</p>
<ul>
<li><strong>la majoration pour travaux d'amélioration</strong>, faits aux frais du propriétaire dans le logement ou les parties communes : son montant est convenu avec le locataire, par une clause du bail ou par un avenant. Sans son accord, pas de majoration ;</li>
<li><strong>la contribution au partage des économies de charges</strong>, après des travaux d'économie d'énergie dans un bâtiment achevé avant 1990, convenus avec le locataire avant le chantier (formulaire cerfa n° 13968). Dans un immeuble d'avant 1948, fréquent à Paris, elle est forfaitaire, de 10 à 20 euros par mois selon le nombre de pièces, due 15 ans au plus, et suppose au moins deux types de travaux (murs, fenêtres, chauffage…).</li>
</ul>
<h2>Entre deux locataires en zone tendue : la règle des 15 %</h2>
<p>Paris et de nombreuses communes d'Île-de-France sont en zone tendue. Si le logement a été loué au cours des 18 derniers mois, le nouveau loyer ne peut pas dépasser celui du précédent locataire, révisé selon l'IRL s'il ne l'a pas été depuis 12 mois. Les travaux ouvrent deux exceptions :</p>
<ul>
<li><strong>des travaux d'au moins la moitié de la dernière année de loyer</strong> hors charges : le loyer annuel peut augmenter de 15 % de leur coût réel TTC. Chaque tranche de 1 000 euros de travaux permet donc d'ajouter au plus 150 euros par an, soit 12,50 euros par mois ;</li>
<li><strong>des travaux d'amélioration d'au moins une année de loyer, réalisés depuis moins de six mois</strong> : le loyer se fixe librement, sous réserve du plafond parisien.</li>
</ul>
<p>Comptent les travaux d'amélioration ou de mise aux normes de décence faits depuis la signature du bail du précédent locataire (ou son dernier renouvellement), dans le logement ou dans les parties communes, pour la quote-part du logement. Ceux qui ont déjà justifié une majoration ou une contribution sont exclus. Un logement loué pour la première fois, ou inoccupé depuis plus de 18 mois, échappe à cet encadrement, sauf s'il est classé F ou G.</p>

<h2>Paris, Est Ensemble, Plaine Commune : le plafond du loyer de référence</h2>
<p>Dans ces territoires, le niveau même du loyer est encadré : le loyer de base ne peut pas dépasser le loyer de référence majoré, qui varie selon la localisation, le type de location (vide ou meublée), le nombre de pièces et l'époque de construction. La hausse de 15 % comme le loyer libre restent limités par ce plafond.</p>
<p>Au-delà, seul un complément de loyer est possible, pour des caractéristiques de localisation ou de confort particulières, justifiées dans le bail. Depuis le 18 août 2022, il est interdit si le logement présente un de ces défauts : sanitaires sur le palier, signes d'humidité sur certains murs, DPE classé F ou G, fenêtres laissant anormalement passer l'air, vis-à-vis à moins de 10 mètres, infiltrations, problèmes d'évacuation d'eau, installation électrique dégradée, mauvaise exposition de la pièce principale. Plusieurs se traitent par des travaux (voir <a href="/journal/moisissures-sur-un-mur-que-faire-avant-de-repeindre.html">moisissures sur un mur</a>). Dépasser le plafond expose le bailleur à une amende pouvant atteindre 5 000 euros (15 000 euros pour une personne morale).</p>

<h2>Logement classé F ou G : le loyer reste gelé</h2>
<p>En métropole, pour les baux signés, renouvelés ou reconduits depuis le 24 août 2022, le loyer d'un logement classé F ou G ne peut plus augmenter : ni révision, ni majoration pour travaux, ni contribution, ni hausse au changement de locataire, même après 18 mois d'inoccupation, ni réévaluation au renouvellement. La classe qui compte est celle du DPE : si vos travaux font passer le logement en E ou mieux, faites établir un nouveau DPE avant le nouveau bail : les règles ci-dessus s'appliquent alors. Depuis le 1er janvier 2027, le nouveau calcul peut aussi faire gagner une classe à un logement chauffé à l'électricité (voir l'<a href="/journal/attestation-nouvelle-etiquette-dpe-2027.html">attestation de nouvelle étiquette DPE</a>), et un logement classé G n'est plus décent pour un nouveau bail (voir <a href="/journal/logement-classe-g-peut-on-encore-le-louer.html">logement classé G : peut-on encore le louer ?</a>).</p>

<h2>Avant de lancer les travaux : les bons réflexes</h2>
<ul>
<li><strong>Calculez les seuils</strong> sur la dernière année de loyer hors charges : la moitié pour la hausse de 15 %, une année entière pour le loyer libre.</li>
<li><strong>Demandez un devis détaillé poste par poste</strong>, qui distingue l'amélioration de l'entretien (voir <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">devis de travaux : que vérifier ?</a>), et gardez les factures : la hausse se calcule sur le coût réel TTC.</li>
<li><strong>Surveillez le calendrier</strong> : le loyer libre suppose des travaux de moins de six mois à la signature du nouveau bail.</li>
<li><strong>En cas de doute</strong>, interrogez gratuitement l'{{lien:ANIL|ADIL de votre département}} : une hausse irrégulière peut être contestée devant la commission de conciliation, puis le juge.</li>
</ul>
<p>Vous préparez la remise en location d'un appartement à Paris ou en Île-de-France ? Décrivez-le dans une <a href="/contact.html">demande de devis</a> : nous chiffrons poste par poste les travaux, du <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">revêtement de sol</a> à la <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">ventilation</a>, pour une <a href="/renovation-appartement-paris.html">rénovation</a> menée entre deux locations.</p>""",
        "faq": [
            ("Peut-on augmenter le loyer après avoir refait la cuisine ou la salle de bains ?",
             "<p>Entre deux locataires, oui, si les travaux apportent une amélioration (équipement nouveau ou de qualité supérieure) et atteignent au moins la moitié de la dernière année de loyer : le loyer annuel peut alors augmenter de 15 % de leur coût TTC, dans la limite du loyer de référence majoré à Paris, à Est Ensemble et à Plaine Commune. Un simple remplacement à l'identique relève plutôt de l'entretien. En cours de bail, il faut l'accord du locataire, par une clause du bail ou un avenant.</p>"),
            ("Peut-on augmenter le loyer au renouvellement du bail après des travaux ?",
             "<p>En zone tendue, les travaux seuls ne suffisent pas : selon l'ANIL, le loyer doit aussi être manifestement sous-évalué par rapport à ceux du voisinage, et les travaux d'amélioration ou de mise aux normes, réalisés depuis la signature ou le dernier renouvellement du bail, doivent atteindre au moins une année de loyer. La hausse ne peut alors dépasser la plus élevée de deux limites : 15 % du coût TTC des travaux, ou la moitié de l'écart avec les loyers du voisinage. À Paris, elle suppose en outre un loyer de base inférieur au loyer de référence minoré, et doit être proposée au moins six mois avant la fin du bail.</p>"),
            ("Les travaux dans les parties communes comptent-ils ?",
             "<p>Oui. La majoration en cours de bail comme la hausse au changement de locataire peuvent tenir compte de travaux réalisés dans les parties communes de l'immeuble. Pour la relocation, l'ANIL précise que seule la part du logement, calculée selon ses millièmes, entre dans le coût des travaux.</p>"),
            ("Le locataire peut-il contester la hausse de loyer ?",
             "<p>Oui. Il adresse d'abord une lettre recommandée avec accusé de réception au bailleur, puis peut saisir la commission départementale de conciliation, gratuite, et enfin le juge des contentieux de la protection. À Paris, à Est Ensemble et à Plaine Commune, un loyer supérieur au plafond expose aussi le bailleur à une amende administrative.</p>"),
            ("Ces règles valent-elles pour un logement meublé ?",
             "<p>En partie. Selon l'ANIL, l'encadrement de l'évolution des loyers en zone tendue vise aussi les meublés loués comme résidence principale et le bail mobilité. En cours de bail, en revanche, Service-Public ne prévoit pour un meublé que la révision annuelle : la majoration pour travaux et la contribution aux économies de charges concernent la location vide.</p>"),
        ],
        "sources": [
            ("Service-Public — En quoi consiste l'encadrement des loyers à respecter en zone tendue ? (vérifié le 24 novembre 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F1314"),
            ("Service-Public — Augmentation et révision du loyer en cours de bail d'habitation (vérifié le 8 août 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F1311"),
            ("Service-Public — Notion de « travaux d'amélioration » dans les parties communes ou privatives (définition mise à jour le 7 août 2025)", "https://www.service-public.gouv.fr/particuliers/glossaire/R45485"),
            ("ANIL — Encadrement de l'évolution des loyers en zones tendues à compter du 1er août 2026 (analyse juridique n° 2026-11, à jour au 23 juillet 2026)", "https://www.anil.org/analyse-juridique-encadrement-evolution-loyers-zones-tendues/"),
        ],
    },
    {
        "slug": "attestation-nouvelle-etiquette-dpe-2027",
        "title": "Attestation de nouvelle étiquette DPE : comment l'obtenir ?",
        "h1": "Nouvelle étiquette DPE en 2027 : comment obtenir l'attestation gratuite ?",
        "description": "Nouvelle étiquette DPE : dès le 1er janvier 2027, l'électricité pèse moins dans le calcul. Logements concernés, attestation gratuite, vente et location.",
        "date": "2026-12-31",
        "category": "Aides & règles",
        "read": 6,
        "guide": "chauffe-eau-electrique-instantane-ou-thermodynamique",
        "image": "/img/og/attestation-nouvelle-etiquette-dpe-2027.jpg",
        "answer": """<p>À partir du 1er janvier 2027, le DPE compte l'électricité avec un facteur de conversion de 1,7 au lieu de 1,9 : un logement qui se chauffe ou produit son eau chaude à l'électricité peut gagner une classe, plus rarement deux s'il est petit, et aucun logement ne perd de classe. Inutile de refaire le diagnostic : avec le numéro de votre DPE, vous pouvez télécharger gratuitement une <strong>attestation de nouvelle étiquette</strong> sur l'Observatoire DPE-Audit de l'ADEME, sans nouvelle visite. Elle remplace l'étiquette, garde la durée de validité du DPE et peut servir pour vendre ou louer.</p>""",
        "body": """<p>Votre appartement est chauffé par des convecteurs ou un ballon électrique, et son DPE affiche F ou G ? Le calcul change le 1er janvier 2027, et une <strong>attestation de nouvelle étiquette DPE</strong> permettra de le constater sans refaire le diagnostic. Nos sources, consultées le 31 décembre 2026 : l'actualité {{lien:Service-Public nouveau calcul DPE 2027|Service-Public}} du 1er septembre 2026, la {{lien:FAQ DPE facteur de conversion|foire aux questions}} du portail officiel des réglementations énergétiques des bâtiments (mise à jour le 26 août 2026) et la note du même portail sur {{lien:DPE et audit 1er janvier 2027|ce qui change au 1er janvier 2027}} (30 décembre 2026).</p>

<h2>Ce qui change dans le calcul au 1er janvier 2027</h2>
<p>Le DPE comporte deux étiquettes, énergie et gaz à effet de serre, et le classement final retient la moins bonne des deux. L'étiquette énergie se calcule en énergie primaire : pour l'électricité, la consommation est multipliée par un facteur de conversion, alors qu'il vaut 1 pour le gaz, le fioul ou le bois. Ce facteur, d'abord de 2,58, a été abaissé à 2,3 en 2021 puis à 1,9 en 2026 ; un arrêté du 19 août 2026 le fixe à 1,7 à partir du 1er janvier 2027. L'exemple de la FAQ officielle : un logement tout électrique qui consomme 100 kWh/m² d'énergie finale passe de 190 à 170 kWh/m² d'énergie primaire.</p>
<p>La note du 30 décembre 2026 annonce aussi de nouvelles informations dans les rapports, sans effet sur le calcul ni sur l'étiquette : une mention « bâtiment à émissions nulles », la durée de vie restante des systèmes de chauffage et de climatisation, la capacité du logement à réagir à des signaux extérieurs et l'aptitude des émetteurs de chauffage à fonctionner à basse température. La méthode de calcul est en outre mise à jour pour mieux représenter les équipements récents.</p>

<h2>Quels logements peuvent gagner une classe ?</h2>
<p>Tous les logements consomment un peu d'électricité, ne serait-ce que pour l'éclairage : leur consommation d'énergie primaire baisse donc. Le gain est plus net quand l'électricité sert au chauffage, à l'eau chaude ou à la climatisation ; la FAQ cite la pompe à chaleur, le chauffe-eau thermodynamique, le chauffe-eau électrique et le chauffage électrique à effet Joule. L'étiquette énergie peut alors gagner une classe, voire deux dans de rares cas de petits logements.</p>
<ul>
<li><strong>Ce n'est pas automatique</strong> : la baisse doit suffire à franchir un seuil, et l'étiquette gaz à effet de serre ne bouge pas, alors que le classement retient la moins bonne des deux.</li>
<li><strong>Aucun logement ne sera moins bien classé</strong> du fait de ce changement, précise Service-Public.</li>
<li><strong>Environ 300 000 logements</strong>, principalement chauffés à l'électricité, sortiraient des classes F et G, sur 3,2 millions de passoires énergétiques parmi les résidences principales au 1er janvier 2025, selon l'estimation de la FAQ.</li>
<li><strong>Petites surfaces</strong> : l'attestation tient compte des seuils propres aux logements de moins de 40 m².</li>
</ul>

<h2>Comment obtenir l'attestation de nouvelle étiquette</h2>
<p>Un DPE déjà réalisé reste valable dix ans : inutile d'en commander un nouveau. À partir du 1er janvier 2027, vous pouvez télécharger gratuitement une attestation officielle sur l'{{lien:Observatoire DPE ADEME|Observatoire DPE-Audit de l'ADEME}}, outil que Service-Public présente sous le nom {{lien:Service-Public attestation DPE|« Vérifier son DPE ou audit énergétique et télécharger une attestation »}} :</p>
<ol>
<li>retrouvez le numéro de votre DPE, en haut à droite de la première page du rapport ;</li>
<li>saisissez-le dans l'outil de recherche de l'Observatoire ;</li>
<li>téléchargez l'attestation de nouvelle étiquette.</li>
</ol>
<p>La mise à jour se fait sans nouvelle visite et sans démarche du diagnostiqueur. L'attestation remplace l'étiquette du DPE et garde la même durée de validité que lui. Les attestations déjà délivrées lors du passage à 1,9 restent valables jusqu'à leur date de fin.</p>

<h2>Vendre ou louer avec la nouvelle étiquette</h2>
<p>Une vente ou une location exige un DPE valide. Selon la FAQ officielle, les DPE réalisés depuis le 1er juillet 2021 et avant le 1er janvier 2027 restent valides, comme les attestations téléchargées sur l'Observatoire, qui peuvent servir lors d'une transaction ou d'une mise en location. Pour un bailleur, l'enjeu est concret : un logement classé G ne peut plus être proposé à la location depuis le 1er janvier 2025, et l'interdiction s'étendra aux logements classés F le 1er janvier 2028, puis aux logements classés E le 1er janvier 2034 (voir <a href="/journal/logement-classe-g-peut-on-encore-le-louer.html">logement classé G : peut-on encore le louer en 2027 ?</a>). Pour une vente, le DPE fait partie du dossier de diagnostics (voir <a href="/journal/diagnostics-obligatoires-vente-appartement.html">les diagnostics obligatoires pour vendre un appartement</a>).</p>

<h2>Audit énergétique et MaPrimeRénov'</h2>
<p>Les audits énergétiques déjà réalisés restent valables cinq ans. Pour ceux faits avant le 1er janvier 2027, une attestation du même type peut être téléchargée sur le site de l'ADEME et jointe, notamment, aux dossiers MaPrimeRénov' déposés à partir de cette date. Les DPE et audits calculés avec l'ancien facteur restent juridiquement valides comme justificatifs d'aides, même sans attestation : c'est au demandeur de choisir le document qu'il dépose (ancien calcul, nouveau calcul ou attestation).</p>

<h2>Avant de lancer des travaux</h2>
<p>Téléchargez d'abord l'attestation : si votre logement gagne une classe, les travaux à prévoir pour atteindre votre objectif peuvent changer. La FAQ attend surtout deux effets du nouveau facteur : il amplifie le gain de classe apporté par une pompe à chaleur dans un logement chauffé au gaz ou au fioul, et il pourrait inciter à installer un chauffe-eau thermodynamique ou solaire, plus économique à l'usage. Elle juge en revanche peu probable une ruée vers les convecteurs électriques : peu chers à l'achat, ils coûtent nettement plus cher à l'usage, et ce coût doit figurer dans les annonces immobilières. Pour comparer les options, voir nos guides <a href="/guides/chauffe-eau-electrique-instantane-ou-thermodynamique.html">chauffe-eau électrique, instantané ou thermodynamique</a> et <a href="/guides/radiateur-electrique-convecteur-rayonnant-ou-inertie.html">radiateur électrique : convecteur, rayonnant ou inertie</a>.</p>
<p>Si l'étiquette ne change pas, ou pas assez pour vendre ou louer sereinement, l'atelier peut étudier avec vous les travaux qui feront vraiment progresser le DPE de votre appartement : <a href="/contact.html">demandez un devis</a>.</p>""",
        "faq": [
            ("Mon DPE réalisé avant 2027 est-il encore valable ?", "<p>Oui. Un DPE reste valable dix ans, et la FAQ officielle considère comme valides les DPE réalisés depuis le 1er juillet 2021 et avant le 1er janvier 2027. Si le nouveau calcul améliore votre classement, une attestation gratuite permet de faire valoir la nouvelle étiquette.</p>"),
            ("L'attestation de nouvelle étiquette DPE est-elle payante ?", "<p>Non. Elle se télécharge gratuitement sur l'Observatoire DPE-Audit de l'ADEME, à partir du 1er janvier 2027, avec le numéro du DPE, sans nouvelle visite du diagnostiqueur.</p>"),
            ("Mon logement peut-il perdre une classe avec le nouveau calcul ?", "<p>Non. Selon Service-Public et la FAQ officielle, aucun logement ne verra son étiquette dégradée du fait du passage du facteur de conversion de l'électricité de 1,9 à 1,7.</p>"),
            ("Le nouveau calcul suffit-il à faire sortir un logement des classes F ou G ?", "<p>Parfois. La FAQ officielle estime qu'environ 300 000 logements, surtout chauffés à l'électricité, sortiront des classes F et G. Mais l'amélioration n'est pas systématique, et l'étiquette gaz à effet de serre, qui ne change pas, peut maintenir le classement.</p>"),
            ("Faut-il refaire son audit énergétique pour MaPrimeRénov' ?", "<p>Non. Un audit réalisé avant le 1er janvier 2027 reste valable cinq ans ; une attestation peut être téléchargée sur le site de l'ADEME et jointe au dossier, et c'est au demandeur de choisir le document qu'il dépose.</p>"),
        ],
        "sources": [
            ("Service-Public — Nouveau calcul du DPE : votre logement est-il concerné ? (publié le 1er septembre 2026)", "https://www.service-public.gouv.fr/particuliers/actualites/A18446"),
            ("Portail des réglementations énergétiques et environnementales des bâtiments — FAQ DPE : modification du facteur de conversion en énergie primaire de l'électricité (mise à jour le 26 août 2026)", "https://rt-re-batiment.developpement-durable.gouv.fr/faq-dpe-modification-du-facteur-de-conversion-en-a1021.html"),
            ("Portail des réglementations énergétiques et environnementales des bâtiments — DPE et audit énergétique : ce qui change au 1er janvier 2027 (30 décembre 2026)", "https://rt-re-batiment.developpement-durable.gouv.fr/dpe-dpe-et-audit-energetique-ce-qui-change-au-1er-a1265.html"),
            ("Service-Public — Vérifier son DPE ou audit énergétique et télécharger une attestation (Ademe)", "https://www.service-public.gouv.fr/particuliers/vosdroits/R67366"),
        ],
    },
    {
        "slug": "canalisations-en-plomb-faut-il-les-remplacer",
        "title": "Canalisations en plomb : faut-il les remplacer ?",
        "h1": "Canalisations en plomb : faut-il les remplacer dans un appartement ancien ?",
        "description": "Canalisations en plomb : ce que dit la loi, comment les repérer, qui paie en copropriété ou en location, et les bons gestes en attendant de les remplacer.",
        "date": "2026-12-30",
        "category": "Rénovation",
        "read": 6,
        "guide": "douche-italienne-ou-receveur-extra-plat",
        "image": "/img/og/canalisations-en-plomb-faut-il-les-remplacer.jpg",
        "answer": """<p>Pas en règle générale : selon le ministère chargé de la santé, la réglementation n'impose pas le remplacement systématique des <strong>canalisations en plomb</strong> à l'intérieur des bâtiments, mais l'eau doit respecter la limite de 10 microgrammes de plomb par litre, et seul le remplacement garantit durablement une eau sans plomb. Faites-les repérer par un professionnel ; en copropriété, les colonnes communes relèvent de l'assemblée générale, et le ministère recommande de tout remplacer en même temps. En attendant, laissez couler l'eau qui a stagné avant de la boire, et n'utilisez pas l'eau chaude du robinet pour boire ou cuisiner.</p>""",
        "body": """<p>Vous refaites une cuisine ou une salle de bains dans un immeuble ancien, ou vous visitez un appartement à acheter : faut-il remplacer les <strong>canalisations en plomb</strong> ? Le plomb a longtemps servi pour les petites canalisations d'eau potable ; un rapport public de 2013, cité par le ministère chargé de la santé, estimait à environ 7,5 millions le nombre de logements qui en avaient encore à l'intérieur. Nos sources, consultées le 30 décembre 2026 : trois pages du ministère publiées sur Santé.fr, l'ARS Île-de-France, Service-Public et la Ville de Paris.</p>

<h2>Pourquoi le plomb dans l'eau pose question</h2>
<p>En sortie d'usine, l'eau ne contient généralement pas de plomb : elle s'en charge au contact des canalisations en plomb, d'autant plus qu'elle y stagne longtemps, qu'elle est acide ou peu minéralisée, ou qu'elle est chaude, explique la page {{lien:Santé.fr sources plomb|« Sources d'exposition au plomb »}} du ministère (publiée sur Santé.fr le 25 février 2025).</p>
<p>Depuis le 25 décembre 2013, la limite de qualité est de 10 microgrammes de plomb par litre, rappelle la page {{lien:Santé.fr eau et plomb|« Eau et plomb »}} (publiée le 8 octobre 2026) ; un arrêté du 30 décembre 2022, dont l'{{lien:Ineris arrêté eau potable 2022|Ineris}} reprend le texte, vise moins de 5 microgrammes au robinet d'ici au 1er janvier 2036. Les plus vulnérables sont les jeunes enfants et les femmes enceintes. L'{{lien:ARS IDF saturnisme|ARS Île-de-France}} (page du 11 décembre 2025) précise toutefois que la région est peu concernée par l'eau contaminée par d'anciennes canalisations, du fait d'une faible érosion des canalisations en plomb. À Paris, la {{lien:Paris plomb|Ville}} indique qu'une campagne menée dans les années 1990 a supprimé toutes les canalisations en plomb du réseau public d'eau (page mise à jour le 14 septembre 2026) : reste le réseau intérieur des immeubles.</p>

<h2>Comment savoir si votre logement en a</h2>
<p>Selon le ministère, le plomb a cessé d'être employé dans les réseaux intérieurs des habitations dans les années 1950, et sa page {{lien:Santé.fr prévention plomb|« Recommandations pour la prévention de l'exposition au plomb »}} (publiée le 8 août 2024) juge la probabilité faible pour un logement construit après 1955 ; un décret du 5 avril 1995 a interdit d'en poser. Pour un immeuble plus ancien :</p>
<ul>
<li><strong>le branchement public</strong>, entre la canalisation de la rue et le compteur : renseignez-vous auprès de la mairie ou du distributeur d'eau ;</li>
<li><strong>le réseau intérieur</strong> : faites appel à un professionnel (plombier, bureau de contrôle) qui suit la norme NF P41-021 de repérage du plomb dans les réseaux d'eau potable ; en copropriété, la démarche doit être collective, le réseau mêlant canalisations communes et privatives ;</li>
<li><strong>les analyses d'eau</strong> : la teneur en plomb varie d'un moment à l'autre, selon votre usage de l'eau et celui des voisins ; le ministère préfère donc un repérage à de multiples analyses, et conseille pour celles-ci un laboratoire agréé ou accrédité par le Cofrac.</li>
</ul>
<p>Le constat de risque d'exposition au plomb (CREP), qui porte sur les peintures et autres revêtements, n'impose pas de repérer les canalisations (voir <a href="/journal/peinture-au-plomb-que-faire-avant-de-repeindre.html">peinture au plomb : que faire avant de repeindre ?</a>).</p>

<h2>Faut-il les remplacer ? Ce que dit la réglementation</h2>
<p>La réglementation n'impose pas le remplacement systématique des canalisations en plomb des réseaux intérieurs, mais elle impose le respect des limites de qualité, indique le ministère. Le distributeur répond de l'eau jusqu'au point de livraison ; au-delà, le propriétaire est responsable des dégradations liées à la nature ou à l'état de ses canalisations. Le ministère juge ces travaux souhaitables dans la durée, car c'est la seule solution qui garantit en permanence l'absence de plomb au robinet. Deux techniques :</p>
<ul>
<li><strong>le remplacement</strong>, par des matériaux aptes au contact de l'eau potable comme le cuivre, le PVC ou le polyéthylène (une attestation de conformité sanitaire le prouve pour les matériaux organiques) ;</li>
<li><strong>le chemisage</strong>, un revêtement protecteur, en résine par exemple, appliqué à l'intérieur des tuyaux, quand la configuration et le diamètre du réseau le permettent.</li>
</ul>
<p>Le moment le plus simple est souvent la rénovation d'une cuisine ou d'une salle de bains, quand murs et sols sont ouverts (voir notre guide <a href="/guides/douche-italienne-ou-receveur-extra-plat.html">douche à l'italienne ou receveur extra-plat</a>).</p>

<h2>En copropriété : vos tuyaux et les colonnes communes</h2>
<p>Le copropriétaire fait refaire lui-même ses canalisations privatives. Pour les canalisations communes, comme les colonnes montantes, il ne peut pas intervenir seul : il demande au syndic de soumettre la question à l'assemblée générale (voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a>). Quand il y a du plomb des deux côtés, le ministère recommande fortement de tout remplacer en même temps : plomb et cuivre mêlés dans un même réseau accroissent la dissolution du plomb. Avant de refaire votre partie, demandez donc au syndic si l'immeuble a fait repérer son réseau ou prévoit de le rénover.</p>

<h2>Logement loué ou mis en vente</h2>
<p>Un logement loué doit être décent : selon {{lien:Service-Public logement décent|Service-Public}} (fiche vérifiée le 21 mars 2025), la nature et l'état des matériaux, des canalisations et des revêtements ne doivent pas présenter de risques manifestes pour la santé et la sécurité des locataires. D'après le ministère, le locataire qui prouve un tel risque peut demander au bailleur, et non à la copropriété, la mise en conformité des canalisations ; faute d'accord, le juge fixe les travaux et leur délai, et peut réduire le loyer s'ils ne sont pas faits (voir <a href="/journal/travaux-logement-loue-droits-bailleur.html">travaux dans un logement loué : les droits du bailleur</a>).</p>
<p>À la vente, aucun diagnostic n'impose pour le moment de repérer ces canalisations, mais l'acheteur peut poser la question : un repérage ou des factures de remplacement y répondent (voir les <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>).</p>

<h2>En attendant les travaux : les bons gestes</h2>
<ul>
<li>Quand l'eau a stagné (le matin, au retour du travail ou de vacances), laissez-la couler avant de la boire : une à deux minutes selon le ministère, environ une minute selon l'ARS Île-de-France. Cette première eau peut servir à la vaisselle.</li>
<li>N'utilisez pas l'eau chaude du robinet pour boire, ni pour préparer ou cuire les aliments (thé, café, pâtes) : la chaleur favorise le passage des métaux dans l'eau.</li>
<li>Ces gestes comptent surtout pour les femmes enceintes et les jeunes enfants.</li>
</ul>
<p>Le ministère n'a délivré aucun agrément aux filtres vendus contre le plomb, dont l'efficacité dépend de l'entretien. Ces gestes limitent l'exposition sans supprimer la cause.</p>
<p>Vous rénovez une cuisine ou une salle de bains dans un immeuble ancien ? <a href="/contact.html">Demandez un devis</a> : nous venons voir le logement, nous distinguons ce qui relève de vos canalisations et de la copropriété, puis nous vous remettons une proposition détaillée, poste par poste (voir notre <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>).</p>""",
        "faq": [
            ("Comment savoir si mes canalisations sont en plomb ?",
             "<p>Dans un logement construit après 1955, la probabilité est faible, selon le ministère chargé de la santé. Sinon, interrogez la mairie ou le distributeur d'eau pour le branchement public, et faites repérer le réseau intérieur par un professionnel selon la norme NF P41-021 ; en copropriété, avec le syndic.</p>"),
            ("Le remplacement des canalisations en plomb est-il obligatoire ?",
             "<p>Pas de façon systématique pour les réseaux intérieurs : l'eau doit respecter les limites de qualité, dont 10 microgrammes de plomb par litre. Le propriétaire répond des dégradations de l'eau dues à ses canalisations, un bailleur doit louer un logement décent, et seul le remplacement garantit durablement une eau sans plomb.</p>"),
            ("Qui s'occupe des canalisations en plomb en copropriété ?",
             "<p>Le copropriétaire fait refaire ses canalisations privatives. Les canalisations communes, comme les colonnes montantes, relèvent du syndicat des copropriétaires : la question se pose au syndic, qui la soumet à l'assemblée générale. Le ministère chargé de la santé recommande de remplacer les deux en même temps.</p>"),
            ("Le diagnostic plomb repère-t-il les canalisations ?",
             "<p>Non. Le constat de risque d'exposition au plomb (CREP) porte sur les revêtements, comme les peintures. Selon le ministère chargé de la santé, il n'impose pas, pour le moment, de repérer les canalisations en plomb lors de la vente d'un logement ancien.</p>"),
            ("Peut-on boire l'eau du robinet avec des canalisations en plomb ?",
             "<p>Le ministère chargé de la santé recommande de laisser couler l'eau qui a stagné une à deux minutes avant de la boire, et de n'utiliser que l'eau froide pour boire et cuisiner, en particulier pour les femmes enceintes et les jeunes enfants. L'ARS Île-de-France juge la région peu concernée, du fait d'une faible érosion des canalisations en plomb.</p>"),
        ],
        "sources": [
            ("Santé.fr — Eau et plomb (ministère chargé de la santé, publié le 8 octobre 2026)", "https://www.sante.fr/eau-et-plomb"),
            ("Santé.fr — Recommandations pour la prévention de l'exposition au plomb (ministère chargé de la santé, publié le 8 août 2024)", "https://www.sante.fr/recommandations-pour-la-prevention-de-lexposition-au-plomb"),
            ("Santé.fr — Sources d'exposition au plomb (ministère chargé de la santé, publié le 25 février 2025)", "https://www.sante.fr/sources-dexposition-au-plomb"),
            ("ARS Île-de-France — Saturnisme : conseils pour se protéger des expositions au plomb (11 décembre 2025)", "https://www.iledefrance.ars.sante.fr/saturnisme-conseils-pour-se-proteger-des-expositions-au-plomb-logement-ancien-activites"),
            ("Service-Public — Logement à louer décent (vérifié le 21 mars 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2042"),
            ("Ville de Paris — Comment Paris lutte contre l'exposition au plomb (mise à jour le 14 septembre 2026)", "https://www.paris.fr/pages/comment-paris-lutte-contre-l-exposition-au-plomb-22152"),
            ("Ineris (AIDA) — Arrêté du 30 décembre 2022 relatif aux limites et références de qualité des eaux destinées à la consommation humaine", "https://aida.ineris.fr/reglementation/arrete-301222-modifiant-larrete-11-janvier-2007-relatif-limites-references-qualite"),
        ],
    },
    {
        "slug": "dpe-collectif-copropriete-est-il-obligatoire",
        "title": "DPE collectif en copropriété : est-il obligatoire ?",
        "h1": "DPE collectif en copropriété : est-il obligatoire, et que change-t-il ?",
        "description": "DPE collectif en copropriété : obligatoire pour les immeubles d'avant 2013, voté en assemblée générale, valable 10 ans. Ce qu'il change pour votre logement.",
        "date": "2026-12-29",
        "category": "Copropriété",
        "read": 6,
        "guide": "isolation-murs-par-l-interieur-quelle-technique",
        "image": "/img/og/dpe-collectif-copropriete-est-il-obligatoire.jpg",
        "answer": """<p>Oui, dans l'Hexagone : depuis le 1er janvier 2026, toute copropriété dont le permis de construire a été déposé avant le 1er janvier 2013 doit disposer d'un DPE collectif, quel que soit son nombre de lots. Le syndic inscrit sa réalisation et le choix du diagnostiqueur à l'ordre du jour de l'assemblée générale, qui vote à la majorité simple ; le diagnostic vaut 10 ans. Il ne remplace pas le DPE de votre appartement, toujours exigé pour vendre ou louer.</p>""",
        "body": """<p>Votre syndic a inscrit un <strong>DPE collectif</strong> à l'ordre du jour de la prochaine assemblée générale, ou vous vous demandez si votre immeuble en a besoin avant de vendre ou de rénover ? Depuis le 1er janvier 2026, l'obligation touche aussi les plus petites copropriétés. Voici qui est concerné, comment le diagnostic est voté et ce qu'il change pour votre appartement. Nos sources, consultées le 29 décembre 2026 : trois fiches de Service-Public et une page de l'ANIL.</p>

<h2>Ce qu'est le DPE collectif, et ce qu'il n'est pas</h2>
<p>Le DPE collectif évalue la performance énergétique d'un immeuble entier, explique la fiche {{lien:Service-Public DPE collectif|« Diagnostic de performance énergétique collectif »}} de Service-Public (vérifiée le 1er janvier 2026). Le rapport comporte :</p>
<ul>
<li>une description de l'état énergétique du bâtiment ;</li>
<li>la quantité d'énergie consommée ou estimée et les émissions de gaz à effet de serre de l'immeuble ;</li>
<li>une étiquette énergie et une étiquette climat, de A à G ;</li>
<li>une évaluation de l'aération et de la ventilation ;</li>
<li>des recommandations de travaux, avec une estimation de leur coût.</li>
</ul>
<p>Deux confusions à éviter, selon Service-Public : ce n'est ni le DPE individuel, propre à un logement, ni un audit énergétique global, plus complet, qui met l'accent sur l'aspect financier des travaux et les hiérarchise.</p>

<h2>Quelles copropriétés doivent l'avoir, et depuis quand</h2>
<p>Tout bâtiment d'habitation collective dont le permis de construire a été déposé avant le 1er janvier 2013 doit disposer d'un DPE collectif. L'obligation est arrivée par étapes :</p>
<ul>
<li>depuis le 1er janvier 2024, les immeubles en monopropriété et les copropriétés de plus de 200 lots ;</li>
<li>depuis le 1er janvier 2025, les copropriétés de 50 à 200 lots ;</li>
<li>depuis le 1er janvier 2026, les copropriétés d'au plus 50 lots.</li>
</ul>
<p>Dans l'Hexagone, toutes les copropriétés dont le permis date d'avant 2013 sont donc désormais concernées, quelle que soit leur taille ; en Guadeloupe, en Martinique, en Guyane, à La Réunion et à Mayotte, l'obligation commence le 1er janvier 2028. Le DPE collectif existait déjà pour les immeubles à chauffage ou eau chaude collectifs, rappelle l'{{lien:ANIL diagnostics immeuble|ANIL}} (page à jour au 4 novembre 2025).</p>

<h2>Comment il est voté et réalisé</h2>
<p>Le syndic inscrit à l'ordre du jour de l'assemblée générale la décision de réaliser le DPE collectif et le choix du prestataire ; la résolution se vote à la majorité des voix exprimées des copropriétaires présents et représentés (majorité simple de l'article 24). L'ANIL précise que le syndic doit faire voter le choix d'un prestataire, après une mise en concurrence, et pas seulement le principe du diagnostic.</p>
<p>Le diagnostiqueur doit être certifié, assuré et indépendant : aucun lien avec le syndic ni avec une entreprise susceptible de réaliser des travaux sur les ouvrages qu'il examine. Son certificat se vérifie dans l'{{lien:Annuaire diagnostiqueurs|annuaire officiel des diagnostiqueurs certifiés}}. Le syndic lui remet la description des équipements collectifs et les documents utiles, notamment les travaux d'isolation déjà réalisés et leurs factures. Le diagnostiqueur visite tous les logements, ou un échantillon, puis transmet son rapport au syndic et à l'Ademe.</p>

<h2>Après le diagnostic : plan de travaux ou plan pluriannuel</h2>
<p>Le DPE collectif est présenté à l'assemblée générale suivante. Le syndic doit alors interroger les copropriétaires sur un plan de travaux d'économies d'énergie ou un contrat de performance énergétique, sauf si un projet de plan pluriannuel de travaux prévoyant des économies d'énergie est déjà à l'ordre du jour.</p>
<p>Selon la fiche {{lien:Service-Public plan pluriannuel|« Plan pluriannuel de travaux »}} de Service-Public (vérifiée le 8 juin 2026), ce projet de plan s'établit à partir d'une analyse du bâti et des équipements de l'immeuble et du DPE. Depuis le 1er janvier 2025, il est en principe obligatoire pour les immeubles d'habitation dont la réception remonte à plus de 15 ans, quel que soit le nombre de lots. Une fois adopté, le plan sert aussi à calculer la cotisation minimale au <a href="/journal/fonds-de-travaux-copropriete-comment-ca-marche.html">fonds de travaux de la copropriété</a>.</p>

<h2>Validité, consultation, coût et sanctions</h2>
<p>Le DPE collectif vaut 10 ans, sauf si un diagnostic réalisé après le 1er juillet 2021 classe le bâtiment en A, B ou C ; ceux réalisés entre le 1er janvier 2013 et le 30 juin 2021 ont cessé d'être valables au plus tard le 31 décembre 2024. Le syndic le tient à la disposition des copropriétaires, et il est annexé au carnet d'entretien de l'immeuble.</p>
<p>Côté budget, Service-Public cite une fourchette de l'Ademe, de 1 000 à 5 000 €, qui dépend notamment de la taille de la copropriété, de sa localisation et de son chauffage ; aucune aide financière ne couvre ce diagnostic obligatoire. La loi ne prévoit pas de sanction s'il n'est pas fait, dès lors que la question a bien été inscrite à l'ordre du jour et discutée. Mais si un copropriétaire ne peut plus louer ou vendre à cause d'un mauvais classement dû aux parties communes ou aux équipements collectifs, la responsabilité du syndicat des copropriétaires peut être engagée. L'ANIL ajoute que l'absence de diagnostic fait courir un risque de non-éligibilité à certaines aides.</p>

<h2>Ce que ça change pour votre appartement</h2>
<p>Pour vendre ou louer, il faut toujours le DPE du logement lui-même, rappelle la fiche {{lien:Service-Public DPE|« Diagnostic de performance énergétique »}} de Service-Public (vérifiée le 1er janvier 2026) : il fait partie des <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>. Son étiquette compte : depuis le 1er janvier 2025, un logement classé G ne peut plus être loué, puis viendront les logements classés F en 2028 et E en 2034 (voir <a href="/journal/logement-classe-g-peut-on-encore-le-louer.html">logement classé G : peut-on encore le louer ?</a>).</p>
<p>Le DPE collectif aide à faire le tri entre ce qui se vote et ce qui se décide chez vous. Ce qui tient aux parties communes et aux équipements collectifs, souvent la façade, la toiture ou un chauffage collectif, passe par l'assemblée générale. L'isolation des murs par l'intérieur se fait logement par logement, en vérifiant le règlement de copropriété (voir notre guide de l'<a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">isolation des murs par l'intérieur</a>) ; le remplacement des fenêtres, qui touche à l'aspect extérieur, demande en général l'accord de l'assemblée (voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a>).</p>
<p>Vous avez reçu le DPE collectif de votre immeuble et vous voulez savoir ce que vous pouvez améliorer chez vous ? <a href="/contact.html">Demandez un devis</a> : nous venons voir le logement, nous distinguons ce qui dépend de vous de ce qui relève de la copropriété, puis nous vous remettons une proposition détaillée, poste par poste (voir notre <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>).</p>""",
        "faq": [
            ("Le DPE collectif est-il obligatoire pour une petite copropriété ?",
             "<p>Oui. Depuis le 1er janvier 2026, il concerne aussi les copropriétés d'au plus 50 lots dont le permis de construire a été déposé avant le 1er janvier 2013 (à partir du 1er janvier 2028 en Guadeloupe, en Martinique, en Guyane, à La Réunion et à Mayotte). Les copropriétés plus grandes y sont soumises depuis 2024 ou 2025, selon leur nombre de lots.</p>"),
            ("Le DPE collectif remplace-t-il le DPE de mon appartement ?",
             "<p>Non. Service-Public précise qu'il ne doit pas être confondu avec le DPE individuel, propre à un logement. Pour vendre ou louer votre appartement, vous devez fournir le DPE du logement, établi par un diagnostiqueur certifié ; ceux réalisés depuis le 1er juillet 2021 sont valables 10 ans.</p>"),
            ("Combien de temps un DPE collectif est-il valable ?",
             "<p>10 ans. Il doit être renouvelé ou mis à jour à cette échéance, sauf si un diagnostic réalisé après le 1er juillet 2021 a classé le bâtiment en A, B ou C.</p>"),
            ("Que risque une copropriété qui ne fait pas son DPE collectif ?",
             "<p>La loi ne prévoit pas de sanction dès lors que la question a été inscrite à l'ordre du jour et discutée en assemblée générale. Mais si un mauvais classement dû aux parties communes ou aux équipements collectifs empêche un copropriétaire de louer ou de vendre, la responsabilité du syndicat des copropriétaires peut être engagée, selon Service-Public.</p>"),
        ],
        "sources": [
            ("Service-Public — Diagnostic de performance énergétique collectif (DPE collectif) (vérifié le 1er janvier 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F37504"),
            ("ANIL — Les diagnostics de l'immeuble (DPE collectif, DTG, PPPT) sont-ils obligatoires ? (à jour au 4 novembre 2025)", "https://anil.org/parole-expert-logement/diagnostics-immeuble-dpe-collectif-dtg-pppt-obligatoires"),
            ("Service-Public — Plan pluriannuel de travaux (PPT) mis en place dans les copropriétés (vérifié le 8 juin 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F36760"),
            ("Service-Public — Diagnostic immobilier : diagnostic de performance énergétique (DPE) (vérifié le 1er janvier 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F16096"),
        ],
    },
    {
        "slug": "moisissures-sur-un-mur-que-faire-avant-de-repeindre",
        "title": "Moisissures sur un mur : que faire avant de repeindre ?",
        "h1": "Moisissures sur un mur : que faire avant de repeindre ?",
        "description": "Moisissures sur un mur : trouver la cause, nettoyer au détergent sans javel ni grattage à sec, laisser sécher, puis repeindre sur une sous-couche.",
        "date": "2026-12-28",
        "category": "Décoration",
        "read": 5,
        "guide": "vmc-simple-flux-hygroreglable-ou-double-flux",
        "image": "/img/og/moisissures-sur-un-mur-que-faire-avant-de-repeindre.jpg",
        "answer": """<p>Surtout pas par-dessus : Santé.fr déconseille de camoufler les moisissures sous une peinture ou un nouveau revêtement, et elles réapparaissent tant que leur cause n'est pas réglée. Cherchez d'abord d'où vient l'humidité, puis nettoyez au détergent à base de savon, rincez et séchez, sans grattage à sec ni aspirateur et, selon l'ARS Île-de-France, sans eau de Javel. Une fois le mur sain et sec, une sous-couche puis une peinture adaptée à la pièce terminent le travail.</p>""",
        "body": """<p>Taches noires dans l'angle d'une chambre, auréoles verdâtres au plafond de la salle de bains, peinture qui cloque derrière une armoire : en hiver, les <strong>moisissures sur un mur</strong> donnent vite envie de sortir le rouleau. C'est trop tôt tant que la cause est là. Voici la méthode, de la cause à la dernière couche. Nos sources, consultées le 28 décembre 2026 : Santé.fr, l'ARS Île-de-France, l'ARS Auvergne-Rhône-Alpes, deux guides de La Maison Saint-Gobain et Service-Public.</p>

<h2>Pourquoi ne pas peindre directement sur les moisissures</h2>
<p>Les moisissures sont des champignons microscopiques qui se développent quand l'humidité est trop élevée dans un espace clos. Le guide {{lien:Santé.fr limiter humidité|« Comment limiter l'humidité dans son logement ? »}} de Santé.fr (publié le 24 juillet 2025, recommandations validées par le Haut Conseil de la santé publique et Santé publique France) est net : il est déconseillé de les camoufler par de la peinture ou par la pose de nouveaux revêtements. Les respirer peut provoquer des réactions allergiques et des irritations, surtout chez les personnes sensibles.</p>
<p>Le mur en souffre aussi : l'humidité fait s'écailler la peinture et peut rendre les murs friables, rappelle La Maison Saint-Gobain dans {{lien:Saint-Gobain humidité chambre|« Humidité dans une chambre : causes et solutions »}} (mis à jour le 25 avril 2025). Sans traitement de la cause, les moisissures réapparaissent.</p>

<h2>D'abord, trouver d'où vient l'humidité</h2>
<p>Inutile en général de faire analyser l'air : quand les moisissures se voient ou que ça sent le moisi, l'{{lien:ARS ARA moisissures|ARS Auvergne-Rhône-Alpes}} conseille plutôt d'inspecter le logement pour en trouver la cause. Elle cite les dégâts des eaux, les infiltrations, les remontées d'humidité par le sol, les « ponts thermiques », et l'association d'une mauvaise aération avec des activités qui produisent beaucoup de vapeur : cuisine, linge séché à l'intérieur, douche ou bain. Santé.fr ajoute que les pièces humides mal ventilées, les plafonds et les bas de murs mal isolés ou mal étanchéifiés sont les plus exposés.</p>
<p>Un hygromètre aide à y voir clair : le taux d'humidité idéal se situe entre 40 % et 60 %, dans une pièce chauffée entre 18 et 22 °C, selon Santé.fr ; au-delà de 60 %, l'humidité d'une chambre est généralement excessive, selon Saint-Gobain. Taches brunes ou jaunes et papier peint qui se décolle sont d'autres signes.</p>
<p>Une fuite ou une infiltration se répare avant tout. En copropriété, si l'eau vient d'un voisin ou des parties communes, voir notre article <a href="/journal/degat-des-eaux-copropriete-qui-paie.html">dégât des eaux en copropriété : qui paie quoi ?</a>. En location, le logement doit être décent : selon {{lien:Service-Public logement décent|Service-Public}}, il permet une aération suffisante, ses ouvertures et sa ventilation assurent l'évacuation de l'humidité, et il est protégé contre les infiltrations et les remontées d'eau.</p>

<h2>Nettoyer les moisissures sans les disperser</h2>
<p>Si vous ne souffrez pas de pathologie respiratoire, vous pouvez nettoyer vous-même, avec un masque et des gants en caoutchouc, indique Santé.fr ; sinon, faites intervenir un professionnel. Évitez tout ce qui met des particules en suspension, comme le grattage à sec ou l'aspirateur. La méthode de l'ARS Auvergne-Rhône-Alpes (page du 6 août 2026), en résumé :</p>
<ul>
<li>dégager la pièce, ou couvrir les meubles d'un plastique ; seule la personne qui nettoie reste dans la pièce, fenêtres grandes ouvertes ;</li>
<li>porter des gants ménagers et, si possible, des lunettes de protection et un masque ;</li>
<li>nettoyer avec des lingettes microfibres humidifiées d'un détergent ménager à base de savon, de la zone la plus propre vers la plus sale, sans retremper une lingette sale dans le produit propre ;</li>
<li>rincer à l'eau avec un linge propre, sécher, puis jeter les éléments jetables dans un sac poubelle.</li>
</ul>
<p>L'eau de Javel n'est pas nécessaire : l'{{lien:ARS IDF gestes logement|ARS Île-de-France}} recommande d'éliminer les moisissures dès leur apparition, sans eau de Javel, et l'ARS Auvergne-Rhône-Alpes juge la désinfection rarement nécessaire après le nettoyage. Surface atteinte importante, ou moisissures dues à des eaux usées : faites appel à un professionnel.</p>

<h2>Laisser sécher, puis préparer le mur</h2>
<p>On ne repeint qu'un mur sain et sec. Le guide {{lien:Saint-Gobain peinture salle de bain|« Quelle peinture utiliser pour la salle de bain ? »}} de La Maison Saint-Gobain (mis à jour le 30 avril 2024) le rappelle : avant de peindre, le mur doit être lisse, propre, sec et sans traces de gras ; une ancienne peinture cloquée ou écaillée se ponce et se dépoussière, les fissures se rebouchent. Dans un immeuble construit avant 1949, ne poncez pas d'anciennes peintures sans avoir lu le constat de risque d'exposition au plomb (voir <a href="/journal/peinture-au-plomb-que-faire-avant-de-repeindre.html">peinture au plomb : que faire avant de repeindre ?</a>).</p>
<p>Le même guide juge la sous-couche indispensable, de préférence en deux couches, puis conseille d'attendre 48 heures avant de passer deux ou trois couches de peinture, selon le produit choisi.</p>

<h2>Quelle peinture, et comment éviter le retour des taches</h2>
<p>Dans une salle de bains, Saint-Gobain recommande une peinture conçue pour les pièces humides, en finition satinée ou brillante, lessivable ; la mate y résiste mal à la chaleur et à la condensation. Ces peintures « spécial pièces humides » ne s'appliquent pas là où l'eau coule directement, comme dans la douche (voir aussi notre guide des <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">finitions de peinture</a>). Quant à la peinture anti-humidité, Saint-Gobain la cite en dernière étape, après la recherche de la source, la réparation des fuites et le traitement de l'isolation et de la ventilation : elle ne remplace pas la réparation.</p>
<p>Ensuite, tout se joue au quotidien. Santé.fr conseille d'ouvrir en grand la fenêtre au moins 10 minutes, deux fois par jour, d'aérer pendant la cuisson et après la toilette, de sécher le linge dehors ou fenêtre ouverte, et de nettoyer régulièrement la ventilation. L'ARS Auvergne-Rhône-Alpes recommande aussi de chauffer le logement pour limiter les zones froides, de ne boucher ni les entrées d'air ni les bouches d'extraction, et de laisser 3 cm entre un meuble et un mur donnant sur l'extérieur. Si le logement manque de ventilation, notre guide compare la <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC simple flux, hygroréglable ou double flux</a>.</p>
<p>Si un occupant souffre d'asthme ou d'allergies, parlez-en à son médecin : en Île-de-France, des {{lien:ARS IDF conseillers environnement intérieur|conseillers en environnement intérieur}} interviennent gratuitement sur prescription médicale pour repérer ce qui, dans le logement, peut entretenir les symptômes (ARS Île-de-France, 3 décembre 2026).</p>
<p>Des taches qui reviennent malgré le nettoyage, un plâtre qui s'effrite, une salle de bains sans ventilation ? <a href="/contact.html">Demandez un devis</a> : nous venons voir le mur et la pièce, nous vous disons ce qui relève d'une réparation et ce qui peut simplement être repris, puis nous vous remettons une proposition détaillée, poste par poste (voir notre <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>).</p>""",
        "faq": [
            ("Peut-on peindre directement sur de la moisissure ?",
             "<p>Non. Santé.fr déconseille de camoufler les moisissures par de la peinture ou par la pose de nouveaux revêtements. Réglez d'abord la cause, nettoyez la surface au détergent à base de savon, rincez et laissez sécher, puis repeignez sur un mur propre et sec, après une sous-couche.</p>"),
            ("Faut-il utiliser de l'eau de Javel contre les moisissures ?",
             "<p>Ce n'est pas nécessaire. L'ARS Île-de-France recommande d'éliminer les moisissures sans eau de Javel, et l'ARS Auvergne-Rhône-Alpes juge la désinfection rarement nécessaire après un nettoyage au détergent. Si vous désinfectez malgré tout, cette dernière rappelle que l'eau de Javel se dilue dans de l'eau froide, ne se mélange jamais avec autre chose que de l'eau, et qu'il faut arrêter le nettoyage en cas de symptômes respiratoires.</p>"),
            ("Quel taux d'humidité viser dans un logement ?",
             "<p>Entre 40 % et 60 %, dans une pièce chauffée entre 18 et 22 °C, selon Santé.fr. Un hygromètre permet de le mesurer facilement ; au-delà de 60 %, La Maison Saint-Gobain considère que l'humidité d'une chambre est généralement excessive.</p>"),
            ("Une peinture anti-humidité suffit-elle ?",
             "<p>Non, pas tant que la cause persiste. La Maison Saint-Gobain la cite en dernière étape, après avoir identifié la source de l'humidité, réparé les fuites et infiltrations, puis traité l'isolation et la ventilation. La peinture vient toujours sur un mur sain et sec.</p>"),
        ],
        "sources": [
            ("Santé.fr — Comment limiter l'humidité dans son logement ? (RecoSanté, publié le 24 juillet 2025)", "https://www.sante.fr/comment-limiter-lhumidite-dans-son-logement"),
            ("ARS Auvergne-Rhône-Alpes — Moisissures dans le logement : comment agir ? (6 août 2026)", "https://www.auvergne-rhone-alpes.ars.sante.fr/moisissures-dans-le-logement-comment-agir"),
            ("ARS Île-de-France — Habitat indigne : quels sont les risques pour la santé et les solutions pour mieux agir ? (8 juillet 2026)", "https://www.iledefrance.ars.sante.fr/habitat-indigne-quels-sont-les-risques-pour-la-sante-et-les-solutions-pour-mieux-agir"),
            ("ARS Île-de-France — Logement et impact sur la santé : le dispositif Conseil en environnement intérieur (3 décembre 2026)", "https://www.iledefrance.ars.sante.fr/logement-et-impact-sur-la-sante-le-dispositif-conseil-en-environnement-interieur-en-ile-de-france"),
            ("La Maison Saint-Gobain — Humidité dans une chambre : causes et solutions (mis à jour le 25 avril 2025)", "https://www.lamaisonsaintgobain.fr/chambres/conseils/amenagement-de-la-chambre-coucher/humidite-dans-une-chambre-causes-et-solutions"),
            ("La Maison Saint-Gobain — Quelle peinture utiliser pour la salle de bain ? (mis à jour le 30 avril 2024)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/quelle-peinture-utiliser-pour-la-salle-de-bain"),
            ("Service-Public — Logement à louer décent (vérifié le 21 mars 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2042"),
        ],
    },
    {
        "slug": "faut-il-refaire-la-cuisine-avant-de-vendre",
        "title": "Faut-il refaire la cuisine avant de vendre ?",
        "h1": "Faut-il refaire la cuisine avant de vendre ? Relooker sans tout changer",
        "description": "Faut-il refaire la cuisine avant de vendre ? Façades, poignées, crédence, peinture A+ : comment relooker une cuisine sans tout changer avant les visites.",
        "date": "2026-12-27",
        "category": "Home staging",
        "read": 5,
        "guide": "credence-cuisine-carrelage-verre-inox-ou-stratifie",
        "image": "/img/og/faut-il-refaire-la-cuisine-avant-de-vendre.jpg",
        "answer": """<p>Rarement : avant une vente, il suffit le plus souvent de <strong>relooker la cuisine</strong>, car des caissons sains peuvent rester en place et l'acheteur voudra peut-être la refaire à son goût. Les caissons ayant généralement des tailles standard, La Maison Saint-Gobain rappelle que l'on peut garder leur configuration et changer ou repeindre les seules façades, puis remplacer les poignées et peindre ou habiller la crédence. Réparez d'abord ce qui ne fonctionne pas, sans rien masquer, et finissez les peintures plusieurs jours avant les photos pour bien aérer.</p>""",
        "body": """<p>Façades ternies, crédence datée, poignées dépareillées : avant de mettre en vente un appartement à Paris, beaucoup de propriétaires se demandent s'il faut <strong>refaire la cuisine avant de vendre</strong>. Le plus souvent, non : une cuisine neuve coûte cher, pour un résultat que l'acheteur n'aurait pas forcément choisi, alors qu'un relooking soigné suffit en général. Nos sources, consultées le 27 décembre 2026 : quatre pages de La Maison Saint-Gobain, dont {{lien:Saint-Gobain relooker cuisine|« Comment relooker sa cuisine ? »}} (mise à jour le 30 octobre 2026), la {{lien:Libéron sous-couche surfaces lisses|fiche d'une sous-couche}} du fabricant Libéron, le ministère de la Transition écologique et {{lien:Santé.fr polluants travaux|Santé.fr}}.</p>

<h2>Refaire ou relooker : partez de l'état de la cuisine</h2>
<p>Ouvrez chaque porte et chaque tiroir, regardez sous l'évier, faites fonctionner les appareils. Si les caissons sont sains, que les portes ferment et que rien ne fuit, le relooking suffit. Un meuble gonflé par une fuite, un appareil en panne ou une prise qui chauffe se réparent d'abord : « la peinture ne règle pas un problème de support », rappelle La Maison Saint-Gobain, et un défaut connu ne se maquille pas (voir notre article <a href="/journal/home-staging-vices-caches-que-peut-on-rafraichir.html">home staging et vices cachés</a>).</p>
<p>Notez aussi ce qui restera : pour une cuisine équipée, tout dépend de sa fixation, et mieux vaut l'écrire dans l'avant-contrat (voir <a href="/journal/vente-immobiliere-que-doit-on-laisser-dans-le-logement.html">ce que l'on doit laisser dans le logement vendu</a>).</p>

<h2>Façades et poignées : le changement le plus visible</h2>
<p>Les caissons de cuisine ont généralement des tailles dites standard, indique La Maison Saint-Gobain dans {{lien:Saint-Gobain relooker sans tout casser|« Cuisine : comment relooker sans tout casser ? »}} : on peut garder la configuration et ne changer que les façades, et avec elles les poignées. Plus léger : repeindre ; pour des meubles en bois, le fabricant conseille de poncer, puis de repeindre les portes ou l'ensemble des meubles.</p>
<p>Les façades en mélaminé ou en stratifié, très lisses, demandent selon Libéron des produits spécialement formulés pour bien adhérer : sa sous-couche pour surfaces lisses s'applique sur un support sec, propre, poncé et dégraissé, puis, après deux heures de séchage, un léger ponçage au grain moyen précède la peinture.</p>
<p>Côté poignées, Saint-Gobain suggère le bois pour réchauffer l'ambiance, la porcelaine pour un air rétro, le fer pour un aspect industriel ou l'inox pour une note moderne. Reprenez l'entraxe des anciennes, c'est-à-dire l'écart entre les deux vis, pour ne pas repercer les portes.</p>

<h2>Crédence et murs : peindre, habiller ou protéger</h2>
<p>Pour la crédence, La Maison Saint-Gobain propose de repeindre le carrelage avec une peinture adaptée ou de poser un carrelage mural adhésif, voire des carreaux de ciment adhésifs, sur la crédence existante. Si vous peignez, la préparation fait tout, détaille son guide {{lien:Saint-Gobain peindre carrelage|« Comment peindre son carrelage »}} (mis à jour le 6 mai 2026) : carrelage dégraissé, rincé et bien sec, joints fissurés refaits, ponçage léger au papier abrasif à grain moyen pour le matifier, puis sous-couche compatible. Comptez 24 heures avant la finition, et deux couches dans la majorité des cas.</p>
<p>Ses limites : un carrelage fissuré ou décollé ne doit pas être simplement peint, et la peinture reste souvent une solution temporaire, plus durable au mur qu'au sol ou dans une douche. Pour une crédence faite pour durer, notre guide compare <a href="/guides/credence-cuisine-carrelage-verre-inox-ou-stratifie.html">carrelage, verre, inox et stratifié</a>.</p>
<p>Sur les murs, le guide {{lien:Saint-Gobain peinture ou carrelage cuisine|« Peinture ou carrelage pour les murs de ma cuisine ? »}} conseille une peinture résistante à l'eau, comme l'acrylique, en finition satinée, dont le film résiste à la condensation et à la chaleur, la mate restant plutôt réservée au plafond. Là où la peinture sert de crédence, un fond de hotte en verre ou en inox protège les deux zones les plus exposées : au-dessus des plaques de cuisson et de l'évier. Le fabricant déconseille de peindre les murs d'une cuisine sans fenêtre, où la peinture risque de cloquer. Pour la finition, voir notre guide <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">mate, velours, satinée ou brillante</a>.</p>

<h2>Plan de travail, sol et lumière : les détails qui se voient</h2>
<p>Un plan de travail se relooke sans être remplacé : peinture spécialement adaptée aux plans de travail, résine ou enduit de type béton ciré, joints repeints sur un plan carrelé, en protégeant la crédence avec du ruban de masquage, liste Saint-Gobain. Un plan en bois massif marqué se ponce et se nourrit (voir notre guide du <a href="/guides/plan-de-travail-cuisine-quel-materiau-choisir.html">plan de travail de cuisine</a>).</p>
<p>Au sol, des lames vinyles auto-adhésives se collent sur un sol existant bien droit et propre ; un stratifié à clipser, plus épais, peut imposer de déposer l'ancien sol, ce qui sort du simple relooking. Et soignez la lumière au-dessus du plan de travail : une ampoule de la bonne teinte change la photo (voir <a href="/journal/ampoule-led-comment-choisir-lumens-kelvins.html">comment choisir une ampoule LED</a>).</p>

<h2>Peinture : choisir A+ et aérer plusieurs jours avant les visites</h2>
<p>Depuis le 1er septembre 2013, les produits de construction et de décoration vendus en France, peintures, vernis et colles compris, portent une étiquette d'émissions dans l'air intérieur, de A+ (très faibles émissions) à C (fortes émissions), rappelle le {{lien:Écologie étiquetage COV|ministère de la Transition écologique}}. Santé.fr conseille de choisir autant que possible des produits classés A+, de préférer une peinture acrylique ou minérale, qui ne contient pas ou peu de solvants organiques, et d'ouvrir les fenêtres en grand pendant les travaux et plusieurs jours après. Les femmes enceintes et les personnes sensibles à la qualité de l'air ne participent pas aux travaux.</p>
<p>La glycéro, elle, contient des COV et sèche en une à deux semaines : Saint-Gobain ne la juge pas la plus adaptée à une rénovation. Dans un immeuble construit avant 1949, ne poncez pas d'anciennes peintures sans avoir lu le constat de risque d'exposition au plomb (voir notre article sur la <a href="/journal/peinture-au-plomb-que-faire-avant-de-repeindre.html">peinture au plomb</a>). Fixez la séance photo une fois les peintures sèches et la pièce aérée.</p>

<h2>Notre méthode avant les photos et les visites</h2>
<p>Dans l'ordre : réparer, dégraisser, relooker, aérer, puis dégager les plans de travail, car une cuisine désencombrée paraît plus grande (voir <a href="/journal/desencombrer-avant-de-vendre-que-faire-des-meubles.html">désencombrer avant de vendre</a>), avant les <a href="/photos-immobilieres-paris.html">photos de l'annonce</a>. Si vous manquez de temps, c'est précisément le travail de notre <a href="/home-staging-paris.html">home staging à Paris</a>, avec nos artisans pour les petites réparations.</p>
<p>Votre cuisine a besoin d'un coup de neuf avant la mise en vente ? <a href="/contact.html">Demandez un devis</a> : nous venons la voir, nous vous disons ce qui mérite d'être fait et ce qui peut rester en l'état, puis nous vous remettons une proposition détaillée, poste par poste.</p>""",
        "faq": [
            ("Faut-il changer une cuisine ancienne avant de vendre ?",
             "<p>Pas forcément. Si les caissons sont sains et que tout fonctionne, changer ou repeindre les façades, remplacer les poignées et rafraîchir la crédence suffit souvent : La Maison Saint-Gobain rappelle que les caissons ont généralement des tailles standard, ce qui permet de garder la configuration de la cuisine. Réparez en revanche ce qui est abîmé, sans le masquer.</p>"),
            ("Peut-on peindre des meubles de cuisine en mélaminé ?",
             "<p>Oui, avec une sous-couche prévue pour les surfaces lisses. Libéron indique que le mélaminé et le stratifié demandent des produits spécialement formulés pour bien adhérer : sa sous-couche s'applique sur un support sec, propre, poncé et dégraissé, puis, après deux heures de séchage, un léger ponçage au grain moyen précède la peinture. Suivez toujours la fiche du produit choisi.</p>"),
            ("La peinture pour carrelage tient-elle dans le temps ?",
             "<p>Elle tient mieux au mur qu'au sol ou dans une douche, selon La Maison Saint-Gobain, qui la présente souvent comme une solution temporaire. La préparation est décisive : carrelage propre, dégraissé et légèrement poncé, joints abîmés refaits, sous-couche compatible. Un carrelage fissuré ou décollé se répare ou se remplace, il ne se peint pas.</p>"),
            ("Combien de temps aérer après avoir repeint la cuisine ?",
             "<p>Santé.fr conseille d'ouvrir les fenêtres en grand pendant les travaux et plusieurs jours après, et de choisir autant que possible des produits classés A+. Une peinture acrylique dégage peu d'odeur et sèche rapidement, selon Saint-Gobain, alors qu'une glycéro demande une à deux semaines de séchage. Prévoyez donc les peintures plusieurs jours avant les photos et les premières visites.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Comment relooker sa cuisine ? (mis à jour le 30 octobre 2026)", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/decorer-sa-cuisine/comment-relooker-sa-cuisine"),
            ("La Maison Saint-Gobain — Cuisine : comment relooker sans tout casser ? (30 juin 2022)", "https://www.lamaisonsaintgobain.fr/blog/la-vie-est-belle/cuisine-comment-relooker-sans-tout-casser"),
            ("La Maison Saint-Gobain — Peinture ou carrelage pour les murs de ma cuisine ? (mis à jour le 5 mai 2025)", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/decorer-sa-cuisine/peinture-ou-carrelage-pour-les-murs-de-ma-cuisine"),
            ("La Maison Saint-Gobain — Comment peindre son carrelage de salle de bain : étapes, peinture et budget (mis à jour le 6 mai 2026)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/peindre-son-carrelage-de-salle-de-bain-bonne-ou-mauvaise-idee"),
            ("Libéron — La Sous-Couche Surfaces Lisses, fiche produit (consultée le 27 décembre 2026)", "https://www.liberon.fr/products/la-sous-couche-surfaces-lisses"),
            ("Ministère de la Transition écologique — Étiquetage des produits de construction (mis à jour le 28 septembre 2020)", "https://www.ecologie.gouv.fr/politiques-publiques/etiquetage-produits-construction"),
            ("Santé.fr — Comment réduire l'exposition aux polluants pendant les travaux ? (publié le 24 juillet 2025)", "https://www.sante.fr/comment-reduire-lexposition-aux-polluants-pendant-les-travaux"),
        ],
    },
    {
        "slug": "vendre-appartement-loue-conge-pour-vente",
        "title": "Vendre un appartement loué : faut-il donner congé ?",
        "h1": "Vendre un appartement loué : donner congé au locataire ou vendre occupé ?",
        "description": "Vendre un appartement loué : vente occupée ou congé pour vente, préavis de 6 ou 3 mois, droit de préemption du locataire, locataires protégés. Les règles.",
        "date": "2026-12-26",
        "category": "Vendre / louer",
        "read": 6,
        "guide": "finition-peinture-mate-velours-satinee-brillante",
        "image": "/img/og/vendre-appartement-loue-conge-pour-vente.jpg",
        "answer": """<p>Pour <strong>vendre un appartement loué</strong>, le propriétaire peut le vendre occupé, à tout moment, le bail se poursuivant alors avec l'acheteur, ou donner congé pour vendre à l'échéance du bail : le locataire doit recevoir la lettre au moins 6 mois avant en location vide, 3 mois en meublé. En location vide, ce congé vaut offre de vente : le locataire, prioritaire, a les 2 premiers mois du préavis pour l'accepter. Certains locataires âgés aux revenus modestes sont protégés, et un propriétaire qui a acheté le logement déjà loué doit parfois attendre plus longtemps.</p>""",
        "body": """<p>Vous êtes bailleur à Paris ou en Île-de-France et vous voulez <strong>vendre un appartement loué</strong> ? Première décision : garder le locataire et vendre le logement occupé, ou lui donner congé pour vendre libre. Les règles diffèrent selon que l'appartement est loué vide ou meublé. Nous avons repris la fiche {{lien:Service-Public vendre logement loué|« Vendre un logement mis en location : quelles sont les règles ? »}} de Service-Public (vérifiée le 1er janvier 2026), sa fiche {{lien:Service-Public congé bailleur|« Préavis et formalités du congé donné par le propriétaire »}} (vérifiée le 1er décembre 2026) et la page de l'{{lien:ANIL vendre logement loué|ANIL}} sur le sujet (à jour au 11 février 2025), consultées le 26 décembre 2026.</p>

<h2>Vendre occupé : le bail continue avec l'acheteur</h2>
<p>Le propriétaire peut vendre à tout moment un logement habité, sans en informer le locataire ni lui donner congé, indique Service-Public. Le locataire n'a alors pas de droit de préemption, sauf cas particuliers comme la mise en vente de l'immeuble. Après la vente, le nouveau propriétaire communique ses coordonnées au locataire, le bail se poursuit aux mêmes conditions, c'est le nouveau propriétaire qui restituera le dépôt de garantie, et l'engagement de la caution demeure, sauf clause contraire.</p>
<p>L'acheteur ne peut donc pas emménager tout de suite. En location vide, s'il veut habiter le logement et que le bail en cours finit moins de 2 ans après l'achat, son congé ne prendra effet que 2 ans après l'acte authentique ; s'il veut revendre libre et que le bail finit moins de 3 ans après l'achat, il ne pourra donner congé que pour la fin du premier renouvellement ou de la première reconduction.</p>

<h2>Le congé pour vendre : délais et forme de la lettre</h2>
<p>Pour vendre libre, le propriétaire donne congé pour la date d'échéance du bail, en indiquant le motif : la vente. Le locataire doit recevoir la lettre <strong>au moins 6 mois avant la fin du bail</strong> en location vide, <strong>3 mois</strong> en meublé. Une lettre arrivée en retard ne vaut pas congé : le bail est alors reconduit et le bailleur vendra son bien occupé, précise l'ANIL.</p>
<p>La lettre part en recommandé avec accusé de réception, par commissaire de justice ou en main propre contre récépissé, jamais par simple e-mail, et s'adresse à tous les signataires du bail. Avec le recommandé, le délai court à partir de la réception effective : si le locataire ne retire pas le courrier, il ne court pas. Envoyez donc tôt.</p>
<p>En location vide, la lettre indique aussi le prix et les conditions de la vente, décrit précisément le logement et ses annexes louées (la superficie n'est pas obligatoire) et reproduit les cinq premiers alinéas du II de l'article 15 de la loi du 6 juillet 1989. Elle doit être accompagnée de la notice d'information sur les obligations du bailleur et les voies de recours du locataire.</p>

<h2>Location vide : le locataire est prioritaire pour acheter</h2>
<p>En location vide, le congé pour vendre vaut offre de vente : le locataire, et chacun des locataires s'ils sont plusieurs, bénéficie d'un <strong>droit de préemption</strong>. Exception : un parent du propriétaire jusqu'au 3e degré inclus qui achète le logement pour en faire sa résidence principale pendant au moins 2 ans après la fin du préavis.</p>
<p>Le locataire a les 2 premiers mois du préavis pour accepter, par recommandé avec avis de réception, en précisant s'il demande un prêt. À compter de sa réponse, il a 2 mois pour signer l'acte de vente, 4 mois avec un prêt, et le préavis est prolongé jusqu'à la fin de ce délai. S'il accepte à temps, toute promesse signée avec un autre acheteur est annulée : mieux vaut attendre la fin de ces deux mois avant de s'engager ailleurs.</p>
<p>S'il refuse, ne répond pas ou fait une contre-proposition que vous refusez, il part au plus tard le dernier jour du préavis ; il peut partir plus tôt et ne paie alors loyer et charges que jusqu'à la remise des clés. Si vous vendez ensuite à un prix ou à des conditions plus avantageux, vous devez l'en informer, sinon le congé peut être contesté. En meublé, le locataire n'a pas de droit de préemption.</p>

<h2>Locataire protégé, achat récent : quand le congé est bloqué</h2>
<p>Le bail d'un locataire protégé se renouvelle automatiquement à l'échéance. En vide comme en meublé, sont notamment protégés le locataire de plus de 65 ans dont les revenus sont sous certains plafonds, et le locataire plus jeune qui a à sa charge une personne de plus de 65 ans, si les revenus du foyer sont sous ces plafonds. La fiche Service-Public les détaille par taille de foyer, avec une colonne pour Paris et ses communes limitrophes : vérifiez ceux en vigueur au moment du congé.</p>
<p>Dans ces deux cas, la protection tombe si le propriétaire a plus de 65 ans, si ses revenus sont sous les mêmes plafonds, ou s'il propose un relogement correspondant aux besoins et aux possibilités du locataire, situé à proximité : à Paris, dans le même arrondissement, un arrondissement limitrophe ou une commune limitrophe de l'arrondissement.</p>
<p>Si vous avez acheté l'appartement déjà loué, la règle des 3 ans vue plus haut vaut aussi pour vous en location vide : pour un achat le 1er mars 2026 et un bail finissant le 31 mai 2028, Service-Public indique un départ au plus tard le 31 mai 2031.</p>

<h2>Pendant le préavis : visites et dossier de vente</h2>
<p>Que vous vendiez occupé ou pendant le préavis, le locataire doit être prévenu des visites, limitées à 2 heures par jour et jamais le dimanche ni les jours fériés, rappelle Service-Public. Profitez-en pour réunir le dossier : les <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>, les documents de copropriété et la question des <a href="/journal/travaux-votes-copropriete-vente-qui-paie.html">travaux votés avant la vente</a>. Si l'étiquette énergie est mauvaise, notre article sur les <a href="/journal/logement-classe-g-peut-on-encore-le-louer.html">logements classés G</a> aide à choisir entre relouer et vendre.</p>

<h2>Notre conseil : décider tôt, puis préparer le logement libéré</h2>
<p>Tout part de la date d'échéance du bail : notez-la et décidez bien avant le préavis, après avoir vérifié si le locataire est protégé. Vendre occupé évite d'attendre ; vendre libre laisse le temps de remettre l'appartement en état. En cas de doute, l'ADIL de votre département conseille gratuitement.</p>
<p>Une fois les clés rendues, réparez ce qui doit l'être sans masquer de défaut (voir <a href="/journal/home-staging-vices-caches-que-peut-on-rafraichir.html">home staging et vices cachés</a>), rafraîchissez les murs avec la bonne <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">finition de peinture</a>, meublez juste ce qu'il faut et soignez les photos de l'annonce. Nous accompagnons ce parcours, de la <a href="/renovation-appartement-paris.html">rénovation</a> au <a href="/home-staging-paris.html">home staging à Paris</a> et aux <a href="/photos-immobilieres-paris.html">photos immobilières</a>.</p>
<p>Votre appartement se libère et vous voulez le préparer pour la vente ? <a href="/contact.html">Demandez un devis</a> : nous visitons le logement et vous remettons une proposition détaillée, poste par poste.</p>""",
        "faq": [
            ("Peut-on vendre un appartement loué sans prévenir le locataire ?",
             "<p>Oui. Selon Service-Public, le propriétaire peut vendre le logement occupé sans en informer le locataire ni lui donner congé ; il doit seulement le prévenir pour organiser les visites, limitées à 2 heures par jour, hors dimanches et jours fériés. Après la vente, le bail se poursuit aux mêmes conditions avec le nouveau propriétaire, qui communique ses coordonnées au locataire.</p>"),
            ("Quand envoyer le congé pour vente au locataire ?",
             "<p>Le locataire doit le recevoir au moins 6 mois avant l'échéance du bail en location vide, 3 mois en meublé. Avec un recommandé, le délai ne court qu'à partir de la réception effective : mieux vaut envoyer la lettre en avance, car un congé reçu tôt reste valable et prend effet à l'échéance.</p>"),
            ("Le locataire d'un meublé est-il prioritaire pour acheter ?",
             "<p>Non. En meublé, le locataire n'a pas de droit de préemption, indiquent Service-Public et l'ANIL. Le congé pour vendre doit indiquer son motif et lui parvenir au moins 3 mois avant la fin du bail, et les règles sur les locataires protégés s'appliquent aussi.</p>"),
            ("Que risque un propriétaire qui donne un faux congé pour vente ?",
             "<p>Si le locataire prouve que le propriétaire n'avait pas l'intention de vendre, par exemple parce que le prix demandé était excessif, il peut saisir le juge des contentieux de la protection et demander des dommages et intérêts. Le juge peut aussi condamner le propriétaire à une amende pénale de 6 000 € au plus, 30 000 € pour une personne morale, selon Service-Public.</p>"),
        ],
        "sources": [
            ("Service-Public — Vendre un logement mis en location : quelles sont les règles ? (vérifié le 1er janvier 2026, consulté le 26 décembre 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F35784"),
            ("Service-Public — Préavis et formalités du congé donné par le propriétaire (bailleur) (vérifié le 1er décembre 2026, consulté le 26 décembre 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F929"),
            ("ANIL — Propriétaire bailleur : comment vendre un logement qui est en location ? (à jour au 11 février 2025, consulté le 26 décembre 2026)", "https://www.anil.org/parole-expert-location-vente-logement-proprietaire/"),
        ],
    },
    {
        "slug": "architecte-des-batiments-de-france-quels-travaux",
        "title": "Architecte des Bâtiments de France : quels travaux ?",
        "h1": "Travaux à Paris : quand faut-il l'accord de l'architecte des Bâtiments de France ?",
        "description": "Abords d'un monument historique, Marais, 7e : les travaux soumis à l'accord de l'architecte des Bâtiments de France à Paris, les délais et le recours possible.",
        "date": "2026-12-25",
        "category": "Aides & règles",
        "read": 6,
        "guide": "fenetres-pvc-bois-aluminium-ou-mixte",
        "image": "/img/og/architecte-des-batiments-de-france-quels-travaux.jpg",
        "answer": """<p>À Paris, l'accord de l'<strong>architecte des Bâtiments de France</strong> est nécessaire pour les travaux qui peuvent modifier l'aspect extérieur d'un immeuble situé aux abords d'un monument historique, ou dans le Marais et l'essentiel du 7e arrondissement, les deux sites patrimoniaux remarquables de la ville. Sans cet accord, l'autorisation d'urbanisme ne peut pas être délivrée. L'intérieur d'un appartement n'est en principe pas concerné, sauf éléments protégés par le plan de sauvegarde de ces deux sites ou immeuble lui-même protégé au titre des monuments historiques.</p>""",
        "body": """<p>Changer des fenêtres, ravaler une façade, refaire une toiture : à Paris, beaucoup de projets passent par l'<strong>architecte des Bâtiments de France</strong> (ABF), dont l'accord conditionne l'autorisation de travaux dès que l'immeuble se trouve dans un espace protégé. Nous avons repris les pages du ministère de la Culture sur les {{lien:Culture travaux abords MH|travaux en abords d'un monument historique}} et dans un {{lien:Culture travaux SPR|site patrimonial remarquable}}, sa {{lien:Culture fiche abords SPR|fiche pratique}} sur ces deux régimes, la fiche {{lien:Service-Public Entreprendre monuments historiques|« Travaux sur monuments historiques ou ses alentours »}} de Service-Public (vérifiée le 14 août 2026), la page de la Ville de Paris sur ses {{lien:Paris SPR PSMV|sites patrimoniaux remarquables}} (mise à jour le 5 juin 2026) et celle de l'{{lien:Culture UDAP Paris|UDAP de Paris}} (mise à jour le 29 juin 2026), consultées le 25 décembre 2026.</p>

<h2>Le rôle de l'architecte des Bâtiments de France</h2>
<p>L'ABF exerce au sein de l'unité départementale de l'architecture et du patrimoine (UDAP), un service du ministère de la Culture. Celle de Paris intervient sur les vingt arrondissements : elle participe à l'instruction des projets situés aux abords des monuments historiques, en site patrimonial remarquable ou en site protégé, et conseille les maîtres d'ouvrage. Le ministère résume sa mission : vérifier que les travaux ne portent pas atteinte au monument ou à ses abords, et veiller à la qualité des constructions comme à leur insertion dans le milieu environnant.</p>

<h2>Abords d'un monument historique : la règle des 500 mètres</h2>
<p>Un immeuble est protégé « au titre des abords » lorsqu'il forme un ensemble cohérent avec un monument historique, ou qu'il contribue à sa conservation ou à sa mise en valeur. Sont visés les travaux susceptibles de modifier l'aspect extérieur d'un immeuble, bâti ou non bâti (une cour, un jardin). Deux situations se présentent :</p>
<ul>
<li><strong>un périmètre délimité des abords existe</strong>, fixé en général par le préfet de région selon Service-Public : tous les travaux sur les immeubles qu'il contient sont soumis à l'accord de l'ABF ;</li>
<li><strong>aucun périmètre n'a été délimité</strong> : seuls les immeubles situés à moins de 500 mètres du monument <em>et</em> dans son champ de visibilité, c'est-à-dire visibles avec lui, sont concernés.</li>
</ul>
<p>Hors du champ de visibilité, l'accord n'est pas requis, mais l'ABF peut formuler des observations ou des recommandations, précise la fiche pratique du ministère.</p>

<h2>Le Marais et le 7e : deux sites patrimoniaux remarquables</h2>
<p>Paris compte deux sites patrimoniaux remarquables, indique la Ville : le Marais (3e et 4e arrondissements, 126 hectares) et l'essentiel du 7e arrondissement (194 hectares, avec les Invalides et des îlots le long du boulevard des Invalides). Contrairement au reste de Paris, ils ne relèvent pas du plan local d'urbanisme bioclimatique mais de plans de sauvegarde et de mise en valeur (PSMV), et leurs autorisations d'urbanisme sont soumises à l'accord des ABF.</p>
<p>Dans ces sites, l'autorisation concerne les travaux qui peuvent modifier les parties extérieures des immeubles, les cours et jardins, et les éléments d'architecture et de décoration. L'intérieur peut aussi être visé : selon la fiche pratique du ministère, une déclaration préalable est exigée pour les travaux qui modifient les éléments d'architecture et de décoration protégés par un PSMV approuvé (et les parties intérieures, tant qu'un PSMV est à l'étude). Avant de déposer une cheminée, des boiseries ou des moulures dans le Marais ou le 7e, vérifiez donc ce que protège le plan.</p>

<h2>Quels travaux, quelle autorisation ?</h2>
<p>Dans ces espaces protégés, la plupart des projets passent par une autorisation d'urbanisme classique, déposée à la mairie, sur laquelle l'ABF donne son accord :</p>
<ul>
<li>une <strong>déclaration préalable</strong> pour les travaux de faible ampleur, comme un ravalement ou une réfection de toiture, que Justice.fr cite en exemple (voir notre article <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable : quand la déposer ?</a>) ;</li>
<li>un <strong>permis de construire</strong> pour les projets plus importants ;</li>
<li>un <strong>permis de démolir</strong>, que {{lien:Justice.fr travaux monument historique|Justice.fr}} dit obligatoire avant toute démolition, partielle ou totale, en abords ou en site patrimonial remarquable ;</li>
<li>une <strong>autorisation spéciale</strong> (formulaire cerfa n° 16291) pour les travaux qui ne relèvent d'aucune de ces autorisations, un cas que le ministère qualifie de très résiduel.</li>
</ul>
<p>L'accord de l'ABF peut être assorti de prescriptions ; sans accord, l'autorisation ne peut pas être accordée. Si l'immeuble est lui-même classé ou inscrit au titre des monuments historiques, d'autres règles s'appliquent : pour un immeuble classé, Service-Public indique que les travaux soumis à l'autorisation du préfet de région peuvent concerner l'intérieur.</p>

<h2>Délais, conseil en amont et recours</h2>
<p>En espace protégé, les délais maximaux d'instruction sont, selon le ministère de la Culture, de deux mois pour une déclaration préalable, trois mois pour un permis de démolir ou un permis de construire de maison individuelle, et quatre mois pour les autres permis de construire. L'ABF dispose d'un mois pour se prononcer sur une déclaration préalable, de deux mois pour un permis. À Paris, la Ville propose un rendez-vous pour constituer ou déposer son dossier, et l'instructeur de l'arrondissement peut aider à évaluer la faisabilité d'un projet.</p>
<p>L'ABF peut aussi être consulté en amont, sur un avant-projet, pour adapter le projet avant le dépôt ; à l'UDAP de Paris, les architectes des Bâtiments de France reçoivent uniquement sur rendez-vous. Enfin, si la décision repose sur un refus d'accord de l'ABF, la {{lien:DRAC IDF recours ABF|DRAC Île-de-France}} indique que le demandeur peut saisir le préfet de région jusqu'à deux mois après réception de la décision.</p>

<h2>Notre conseil : vérifier avant de choisir les matériaux</h2>
<p>Pour savoir si votre immeuble est concerné, Service-Public et l'UDAP de Paris renvoient à l'{{lien:Atlas des patrimoines|Atlas des patrimoines}} du ministère de la Culture, dont les données n'ont qu'une valeur d'information : la mairie et l'UDAP peuvent confirmer. Faites-le avant de choisir des fenêtres, une teinte de façade ou une couverture, puisque l'accord de l'ABF peut être assorti de prescriptions. En copropriété, il faut en plus l'<a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">autorisation de l'assemblée générale</a> pour les travaux qui touchent l'aspect extérieur ; pour une façade, voir aussi les règles du <a href="/journal/ravalement-facade-obligatoire-paris.html">ravalement à Paris</a>. Notre guide <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois, alu ou mixte</a> compare les matériaux, et notre <a href="/estimateurs/?t=fenetres">simulateur de prix</a> donne des fourchettes sourcées.</p>
<p>Vous préparez des travaux dans un immeuble ancien à Paris ou en Île-de-France ? <a href="/contact.html">Demandez un devis</a> : nous visitons le logement et vous remettons une proposition détaillée, poste par poste.</p>""",
        "faq": [
            ("Comment savoir si mon immeuble est aux abords d'un monument historique ?",
             "<p>Service-Public et l'UDAP de Paris renvoient à l'Atlas des patrimoines du ministère de la Culture, qui n'a qu'une valeur d'information. La mairie ou l'UDAP peuvent confirmer si l'immeuble est dans un périmètre délimité des abords ou, à défaut, à moins de 500 mètres d'un monument et dans son champ de visibilité.</p>"),
            ("Faut-il l'accord de l'ABF pour rénover l'intérieur d'un appartement ?",
             "<p>En abords d'un monument historique, non : le régime vise les travaux qui peuvent modifier l'aspect extérieur. Dans le Marais et le 7e, une déclaration préalable est exigée pour les travaux qui modifient des éléments d'architecture ou de décoration protégés par le PSMV. Pour un immeuble classé monument historique, l'autorisation du préfet de région peut aussi viser les travaux intérieurs.</p>"),
            ("Combien de temps l'architecte des Bâtiments de France a-t-il pour répondre ?",
             "<p>Un mois pour une déclaration préalable et deux mois pour un permis, selon le ministère de la Culture. En espace protégé, l'instruction complète d'une déclaration préalable prend jusqu'à deux mois.</p>"),
            ("Peut-on contester un refus de l'architecte des Bâtiments de France ?",
             "<p>Oui. En abords de monument historique et en site patrimonial remarquable, le demandeur peut saisir le préfet de région dans les deux mois suivant la réception d'une décision fondée sur un refus d'accord de l'ABF, indique la DRAC Île-de-France. La mairie peut elle aussi former un recours.</p>"),
        ],
        "sources": [
            ("Ministère de la Culture — Réaliser des travaux en abords d'un monument historique (consulté le 25 décembre 2026)", "https://www.culture.gouv.fr/fr/Thematiques/Monuments-Sites/Interventions-demarches/Travaux-sur-un-objet-un-immeuble-un-espace/Realiser-des-travaux-en-abords-d-un-monument-historique"),
            ("Ministère de la Culture — Réaliser des travaux dans un site patrimonial remarquable (consulté le 25 décembre 2026)", "https://www.culture.gouv.fr/fr/thematiques/monuments-sites/interventions-demarches/travaux-sur-un-objet-un-immeuble-un-espace/realiser-des-travaux-dans-un-site-patrimonial-remarquable"),
            ("Ministère de la Culture — Fiche pratique « Les travaux en abords de monuments historiques et dans les sites patrimoniaux remarquables » (novembre 2020)", "https://www.culture.gouv.fr/content/download/164962/2797573?version=16"),
            ("Service-Public Entreprendre — Travaux sur monuments historiques ou ses alentours (vérifié le 14 août 2026)", "https://entreprendre.service-public.gouv.fr/vosdroits/F32380"),
            ("Ville de Paris — Les sites patrimoniaux remarquables et leurs PSMV (mise à jour le 5 juin 2026)", "https://www.paris.fr/pages/secteurs-sauvegardes-psmv-2351"),
            ("Ministère de la Culture, DRAC Île-de-France — UDAP de Paris (mise à jour le 29 juin 2026)", "https://www.culture.gouv.fr/Regions/DRAC-Ile-de-France/Missions-et-actions/Les-UDAP-d-Ile-de-France/UDAP-de-Paris"),
            ("Ministère de la Culture, DRAC Île-de-France — Architecture, urbanisme et sites patrimoniaux (recours contre les avis des ABF)", "https://www.culture.gouv.fr/Regions/DRAC-Ile-de-France/Patrimoines-et-architecture/Architecture-urbanisme-et-sites-patrimoniaux"),
            ("Justice.fr — Travaux concernant un monument historique ou ses alentours (mise à jour le 26 juillet 2023)", "https://www.justice.fr/fiche/travaux-concernant-monument-historique-alentours"),
            ("Ministère de la Culture, DRAC Centre — Fiche pratique « Localiser votre projet : Atlas des patrimoines mode d'emploi » (mise à jour d'octobre 2013)", "https://www.culture.gouv.fr/fr/Media/medias-creation-rapide/Fiche-Pratique-Localiser-votre-projet.pdf"),
        ],
    },
    {
        "slug": "attestation-consuel-renovation-electrique-obligatoire",
        "title": "Attestation Consuel : obligatoire après une rénovation ?",
        "h1": "Rénovation électrique : l'attestation Consuel est-elle obligatoire ?",
        "description": "Attestation Consuel après une rénovation électrique : quand elle est obligatoire, qui la remplit et la fait viser, et ce qu'elle change pour louer ou vendre.",
        "date": "2026-12-24",
        "category": "Rénovation",
        "read": 5,
        "guide": "radiateur-electrique-convecteur-rayonnant-ou-inertie",
        "image": "/img/og/attestation-consuel-renovation-electrique-obligatoire.jpg",
        "answer": """<p>Après une rénovation, l'<strong>attestation Consuel</strong> n'est obligatoire que dans un cas : toute l'installation électrique a été refaite et le distributeur a coupé le courant à votre demande pour permettre les travaux. Une attestation de conformité visée est alors exigée avant la remise sous tension. Pour une rénovation partielle, elle reste facultative : vous pouvez la demander, et elle peut servir plus tard, notamment pour louer.</p>""",
        "body": """<p>Dès qu'un projet de rénovation touche au tableau électrique ou aux circuits d'un appartement ancien, la même question arrive : faudra-t-il une <strong>attestation Consuel</strong> à la fin du chantier ? La réponse dépend de l'ampleur des travaux et d'un détail que l'on oublie souvent, la coupure du courant par le distributeur. Nous avons repris les articles D342-18 à D342-21 du {{lien:Légifrance contrôle installations électriques|code de l'énergie}}, la {{lien:Consuel questions fréquentes|foire aux questions du Consuel}}, sa {{lien:Consuel tarifs 2026|grille tarifaire en vigueur}} et la fiche {{lien:Service-Public diagnostic électricité|« Diagnostic électricité »}} de Service-Public (vérifiée le 17 septembre 2026), consultées le 24 décembre 2026.</p>

<h2>L'attestation de conformité et le rôle du Consuel</h2>
<p>L'attestation de conformité est un formulaire par lequel celui qui a réalisé l'installation déclare qu'elle respecte les règles de sécurité en vigueur. Selon l'article D342-20 du code de l'énergie, elle est établie sous la responsabilité de l'installateur, ou du maître d'ouvrage s'il réalise lui-même l'installation, puis soumise au visa d'un organisme agréé : c'est le rôle du Consuel, le Comité national pour la sécurité des usagers de l'électricité. Cet organisme peut contrôler l'installation, éventuellement par sondage, et ne donner son visa qu'une fois les défauts corrigés.</p>

<h2>Rénovation complète avec coupure : l'attestation est obligatoire</h2>
<p>L'article D342-19 exige l'attestation avant la mise sous tension par le distributeur dans trois cas : une nouvelle installation à caractère définitif raccordée au réseau public, certaines installations de production de moins de 250 kVA (des panneaux solaires, par exemple) et une installation <strong>entièrement rénovée</strong>, lorsque le distributeur l'a mise hors tension à la demande de son client pour permettre la rénovation.</p>
<p>« Entièrement rénovée » a un sens précis : l'article D342-18 vise une installation dont tous les éléments déposables situés en aval du point de livraison ont été déposés, puis reposés ou remplacés. Autrement dit, une électricité refaite de bout en bout, du tableau jusqu'aux prises. Si le distributeur a coupé le courant pour ce chantier, il ne le rétablit qu'une fois l'attestation visée transmise.</p>

<h2>Rénovation partielle : facultative, mais utile</h2>
<p>Quand les travaux ne refont qu'une partie de l'installation (un tableau, les circuits de la cuisine, la salle de bains), ou quand la rénovation s'est faite sans coupure par le distributeur, l'attestation n'est pas exigée. Le même article D342-19 prévoit qu'elle peut alors être établie à la demande du maître d'ouvrage, qui la conserve. Pour la rénovation partielle ou la mise en sécurité d'un logement, le Consuel indique qu'il faut utiliser son formulaire « jaune ».</p>
<p>Pourquoi la demander si rien ne l'impose ? Parce qu'un contrôle par un organisme extérieur apporte un regard indépendant sur le travail réalisé, et parce que le document peut servir plus tard, si vous mettez le logement en location (voir plus bas). Le formulaire est payant, aux tarifs publiés par le Consuel (grille des non-professionnels applicable depuis le 1er septembre 2026 en métropole).</p>

<h2>Qui s'en occupe, et comment se passe le contrôle</h2>
<p>Quand un électricien réalise les travaux, c'est lui qui remplit et envoie l'attestation : la grille du Consuel précise que seul l'installateur ayant réalisé l'installation, ou le maître d'ouvrage qui la réalise lui-même ou la fait exécuter sous sa responsabilité, peut acheter le formulaire, et qu'il ne peut pas être cédé à un tiers. Pour des raisons de confidentialité, c'est aussi l'auteur des travaux qui suit le dossier auprès du Consuel.</p>
<p>Lorsqu'une visite est prévue, le Consuel indique la programmer dans les 10 à 20 jours suivant la réception du formulaire. Une personne doit accompagner l'inspecteur, et tous les ouvrages doivent être accessibles. Si des non-conformités touchant à la sécurité sont relevées, ou si la visite n'a pas pu avoir lieu (logement fermé, installation non terminée), une nouvelle visite payante est notifiée. Une attestation visée ne peut plus être modifiée. Prévoyez ce délai dans le planning, surtout si le courant doit être rétabli avant un emménagement.</p>

<h2>Louer ou vendre : ce que l'attestation change</h2>
<p>Pour louer ou vendre un logement dont l'installation électrique a plus de 15 ans, le propriétaire doit fournir un diagnostic électricité, rappelle Service-Public : il doit dater de moins de 6 ans à la signature du bail, de moins de 3 ans pour une vente. En location, une attestation de conformité du Consuel établie depuis moins de 6 ans peut remplacer ce diagnostic. La fiche ne prévoit pas cette possibilité pour la vente : le vendeur fournit le diagnostic, comme les autres <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>.</p>
<p>D'où l'intérêt, même pour une rénovation partielle, de demander l'attestation et de la ranger avec les factures du chantier.</p>

<h2>Notre conseil : en parler dès le devis</h2>
<p>Le bon moment pour régler la question, c'est le devis. Demandez à l'électricien si les travaux prévus forment une rénovation complète avec coupure par le distributeur, et si l'attestation et son visa sont compris dans sa proposition. Vérifiez aussi son <a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale</a> et relisez les <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">points à vérifier sur un devis</a>. Pour une première idée du budget, notre <a href="/estimateurs/?t=electricite">simulateur de prix des travaux</a> donne des fourchettes sourcées ; et si vous refaites l'électricité, c'est le moment de choisir vos radiateurs avec notre guide <a href="/guides/radiateur-electrique-convecteur-rayonnant-ou-inertie.html">convecteur, rayonnant ou inertie</a>. À la fin du chantier, testez chaque circuit lors de la <a href="/journal/reception-des-travaux-comment-emettre-des-reserves.html">réception des travaux</a>.</p>
<p>Vous rénovez un appartement à Paris ou en Île-de-France et l'électricité fait partie du projet ? <a href="/contact.html">Demandez un devis</a> : nous visitons le logement et vous remettons une proposition détaillée, poste par poste.</p>""",
        "faq": [
            ("Faut-il une attestation Consuel pour changer un tableau électrique ?",
             "<p>Pas si le remplacement du tableau fait partie d'une rénovation partielle : l'attestation n'est exigée que pour une installation neuve ou entièrement rénovée après une mise hors tension par le distributeur. Le maître d'ouvrage peut toutefois la demander, selon l'article D342-19 du code de l'énergie.</p>"),
            ("Un particulier peut-il demander lui-même l'attestation ?",
             "<p>Oui, s'il réalise lui-même l'installation ou la fait exécuter sous sa responsabilité : la grille tarifaire du Consuel réserve l'achat du formulaire à l'installateur ou à ce maître d'ouvrage. Si un électricien a fait les travaux, c'est lui qui remplit le formulaire et suit le dossier.</p>"),
            ("L'attestation Consuel remplace-t-elle le diagnostic électricité ?",
             "<p>Pour une location, oui, si elle a été faite depuis moins de 6 ans, selon Service-Public. Pour une vente, la fiche ne prévoit pas ce remplacement : le diagnostic reste à fournir si l'installation a plus de 15 ans.</p>"),
            ("Que se passe-t-il si le Consuel relève des non-conformités ?",
             "<p>L'organisme peut subordonner son visa à la correction des défauts (article D342-20 du code de l'énergie). Le Consuel indique qu'une nouvelle visite, payante, est alors notifiée au demandeur.</p>"),
        ],
        "sources": [
            ("Légifrance — Code de l'énergie, articles D342-18 à D342-21 (contrôle des installations intérieures)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000023983208/LEGISCTA000031749125/"),
            ("Consuel — Questions fréquentes (consulté le 24 décembre 2026)", "https://www.consuel.com/questions-frequentes/"),
            ("Consuel — Tarifs applicables à partir du 1er septembre 2026, métropole, non-professionnels", "https://www.consuel.com/wp-content/uploads/2026/08/SC127_26.pdf"),
            ("Service-Public — Diagnostic immobilier : état de l'installation intérieure d'électricité (vérifié le 17 septembre 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F18692"),
        ],
    },
    {
        "slug": "travaux-votes-copropriete-vente-qui-paie",
        "title": "Travaux votés en copropriété : qui paie à la vente ?",
        "h1": "Travaux votés en copropriété avant la vente : qui paie, le vendeur ou l'acheteur ?",
        "description": "Travaux votés en copropriété avant une vente : la règle des appels de fonds exigibles, l'accord possible dans l'acte, le fonds de travaux et l'état daté.",
        "date": "2026-12-23",
        "category": "Copropriété",
        "read": 5,
        "guide": None,
        "image": "/img/og/travaux-votes-copropriete-vente-qui-paie.jpg",
        "answer": """<p>Pour des travaux votés en copropriété avant la vente, la règle tient à une date : chaque appel de fonds est payé par celui qui est copropriétaire le jour où il devient exigible. Le vendeur règle donc les appels exigibles avant la vente, l'acheteur ceux qui tombent après, même si le chantier n'a pas commencé. Vendeur et acheteur peuvent convenir d'une autre répartition dans l'acte, mais elle n'engage pas le syndic.</p>""",
        "body": """<p>Un ravalement voté au printemps, une toiture ou un ascenseur à refaire : quand des <strong>travaux votés en copropriété</strong> sont en cours au moment de vendre ou d'acheter un appartement à Paris, la même question revient chez le notaire : qui paie ? La réponse est fixée par les textes, et elle se joue sur le calendrier des appels de fonds plus que sur la date du vote ou du chantier.</p>

<h2>La règle : celui qui est propriétaire quand l'appel de fonds est exigible</h2>
<p>Le décret du 17 mars 1967 (article 6-2) pose le principe, repris par {{lien:Justice.fr charges année de vente|la fiche du ministère de la Justice}} (mise à jour le 13 février 2026) : pour les travaux votés avant la vente, le vendeur paie les appels de fonds établis avant la vente selon le calendrier voté en assemblée générale ; l'acheteur paie ceux émis après. Ce qui compte, c'est la <strong>date d'exigibilité</strong> de chaque appel, même si les travaux n'ont pas encore commencé.</p>
<p>Concrètement, si l'assemblée a étalé le paiement d'un ravalement en plusieurs appels, le vendeur règle ceux dont l'échéance tombe avant la signature de l'acte, et l'acheteur reprend les suivants. Un vote récent ne suffit donc pas à mettre toute la dépense à la charge du vendeur.</p>

<h2>Charges courantes et travaux : deux régimes proches</h2>
<p>{{lien:Service-Public vente copropriété|Service-Public}} (fiche vérifiée le 21 août 2025) distingue :</p>
<ul>
<li><strong>la provision du budget prévisionnel</strong> (entretien courant, fonctionnement, administration) : le vendeur paie la provision exigible, en principe au premier jour de chaque trimestre ou à la période fixée par l'assemblée ;</li>
<li><strong>les dépenses hors budget prévisionnel</strong> (travaux d'amélioration, travaux autres que l'entretien) : elles sont dues par le propriétaire au moment où elles deviennent exigibles ;</li>
<li><strong>la régularisation annuelle</strong> (trop-perçu ou complément) : elle revient à celui qui est propriétaire à la date d'approbation des comptes, souvent l'acheteur, rappelle l'{{lien:ANIL vente copropriété état daté|ANIL}}.</li>
</ul>

<h2>Vendeur et acheteur peuvent s'entendre autrement</h2>
<p>Rien n'interdit une autre répartition. L'article 6-3 du même décret permet au vendeur et à l'acheteur de convenir, par exemple dans l'acte de vente, que l'un prendra en charge tout ou partie des travaux votés. C'est fréquent quand des travaux importants ont été votés juste avant la vente : l'acheteur obtient que le vendeur supporte les appels à venir, ou le prix en tient compte.</p>
<p>Attention, cet accord <strong>ne vaut qu'entre vous</strong> : il n'est pas opposable au syndic. Le syndicat continuera d'appeler les fonds auprès du copropriétaire en titre, à charge pour lui de se faire rembourser selon ce que prévoit l'acte. D'où l'intérêt de rédiger la clause avec le notaire, en visant précisément les travaux et les appels concernés.</p>

<h2>Le fonds de travaux reste attaché au lot</h2>
<p>Les cotisations versées au fonds de travaux obligatoire ne sont pas remboursées au vendeur : elles restent attachées au lot, et donc à la copropriété. Service-Public et l'ANIL le rappellent tous deux. Pour comprendre son fonctionnement, voir notre article sur le <a href="/journal/fonds-de-travaux-copropriete-comment-ca-marche.html">fonds de travaux en copropriété</a>. Là encore, vendeur et acheteur peuvent en tenir compte dans la négociation du prix.</p>

<h2>Les documents à lire avant de signer</h2>
<p>Pour savoir ce qui a été voté et ce qui reste à payer, l'acheteur reçoit avant la promesse un ensemble de documents listés par Service-Public : procès-verbaux des assemblées générales des trois dernières années, carnet d'entretien, conclusions du diagnostic technique global s'il existe, {{lien:Service-Public plan pluriannuel|plan pluriannuel de travaux}} ou son projet, montant de la part du fonds de travaux rattachée au lot, sommes que l'acheteur pourrait devoir. Le délai de rétractation de l'acheteur ne court qu'à réception des principaux documents.</p>
<p>Avant la vente, le syndic établit à la demande du vendeur l'<strong>état daté</strong>, transmis au notaire : il indique les sommes dues par le vendeur à la copropriété, celles qu'elle lui doit, et permet à l'acheteur de connaître les charges à venir. L'ANIL précise que ses frais sont à la charge du vendeur. Ajoutez les <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires</a> et vous aurez une vision complète de ce qui vous attend.</p>

<h2>Notre conseil : chiffrer aussi les travaux privatifs</h2>
<p>Les travaux votés concernent les parties communes. Mais un acheteur qui prévoit de rénover l'appartement lui-même a tout intérêt à mettre les deux budgets côte à côte avant de faire une offre : appels de fonds à venir d'un côté, travaux privatifs de l'autre. Si votre projet touche des parties communes ou l'aspect extérieur, pensez aussi à l'<a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">autorisation de l'assemblée générale</a>.</p>
<p>Vous achetez ou vendez un appartement à Paris ou en Île-de-France et souhaitez savoir ce que coûterait sa rénovation ? <a href="/contact.html">Demandez un devis</a> : nous visitons le logement et vous remettons une proposition détaillée, utile pour négocier en connaissance de cause.</p>""",
        "faq": [
            ("Qui paie les travaux votés avant la signature du compromis ?",
             "<p>Le compromis ne change pas la règle : seuls comptent la date de la vente définitive et la date d'exigibilité de chaque appel de fonds. Le vendeur paie les appels exigibles avant la vente, l'acheteur ceux qui tombent après, sauf accord différent dans l'acte.</p>"),
            ("Le vendeur peut-il récupérer ce qu'il a versé au fonds de travaux ?",
             "<p>Non. Selon Service-Public et l'ANIL, les sommes versées au fonds de travaux sont attachées au lot et ne sont pas remboursées au vendeur. Les parties peuvent en tenir compte dans le prix.</p>"),
            ("Un accord dans l'acte de vente engage-t-il le syndic ?",
             "<p>Non. La répartition convenue entre vendeur et acheteur ne lie qu'eux. Le syndic appelle les fonds auprès de celui qui est copropriétaire à la date d'exigibilité ; l'autre partie le rembourse selon l'acte.</p>"),
            ("Qui paie l'état daté ?",
             "<p>D'après l'ANIL, les frais de l'état daté établi par le syndic sont à la charge du vendeur.</p>"),
        ],
        "sources": [
            ("Justice.fr — Qui paie les charges de copropriété l'année de la vente d'un logement ? (mise à jour le 13 février 2026)", "https://www.justice.fr/fiche/paie-charges-copropriete-annee-vente-logement"),
            ("Service-Public — Vente d'un logement en copropriété (vérifié le 21 août 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2604"),
            ("ANIL — Vente d'un logement en copropriété : que devez-vous savoir ? (à jour au 25 octobre 2022)", "https://www.anil.org/parole-expert-copropriete-frais-etat-date/"),
        ],
    },
    {
        "slug": "peinture-au-plomb-que-faire-avant-de-repeindre",
        "title": "Peinture au plomb : que faire avant de repeindre ?",
        "h1": "Peinture au plomb dans un appartement ancien : que faire avant de repeindre ?",
        "description": "Peinture au plomb : avant de repeindre un logement d'avant 1949, consultez le CREP, évitez ponçage et décapage, éloignez les enfants. Règles et précautions.",
        "date": "2026-12-22",
        "category": "Décoration",
        "read": 5,
        "guide": "finition-peinture-mate-velours-satinee-brillante",
        "image": "/img/og/peinture-au-plomb-que-faire-avant-de-repeindre.jpg",
        "answer": """<p>Dans un logement construit avant le 1<sup>er</sup> janvier 1949, les anciennes couches de peinture peuvent contenir du plomb. Avant de repeindre, consultez le constat de risque d'exposition au plomb (CREP) ou faites-en réaliser un ; si du plomb est présent, le ministère de la Santé recommande d'éviter grattage, ponçage et décapage, de recouvrir plutôt que de retirer, et de confier ces travaux à une entreprise.</p>""",
        "body": """<p>Moulures, lambris, portes et fenêtres d'origine : c'est souvent ce qui fait le charme d'un appartement parisien ancien, et ce que l'on a envie de rafraîchir en premier. Mais sous les couches récentes se cache parfois une <strong>peinture au plomb</strong>. D'après {{lien:Service-Public habitat plomb|Service-Public}} (page vérifiée le 13 février 2025), le plomb est présent dans les peintures des logements construits avant le 1<sup>er</sup> janvier 1949 ; le {{lien:Écologie risques plomb|ministère de la Transition écologique}} rappelle que la céruse, un pigment au plomb, était couramment employée dans l'habitat jusqu'à cette date. Avant de sortir la ponceuse, voici ce qu'il faut savoir.</p>

<h2>Pourquoi la peinture au plomb pose problème</h2>
<p>Tant qu'elle est intacte et recouverte, une ancienne peinture au plomb ne se voit pas. Le risque apparaît quand elle se dégrade (écailles, fissures, humidité) ou quand on la travaille : poussières et éclats peuvent alors être inhalés ou avalés. Service-Public explique que le plomb, ingéré ou inhalé, provoque le saturnisme, une intoxication particulièrement grave pour les femmes enceintes et les jeunes enfants.</p>
<p>C'est pourquoi la question se pose surtout au moment des travaux de décoration. Repeindre un mur sain n'a rien de dangereux en soi ; c'est la préparation du support, quand elle consiste à gratter ou poncer les anciennes couches, qui libère les poussières.</p>

<h2>Le CREP : le document qui dit s'il y a du plomb</h2>
<p>Le constat de risque d'exposition au plomb (CREP) est le diagnostic qui repère les revêtements contenant du plomb. Selon la {{lien:Service-Public CREP|fiche Service-Public consacrée au CREP}} (vérifiée le 17 août 2026), il est obligatoire pour la vente ou la location d'un logement construit avant le 1<sup>er</sup> janvier 1949, à la charge du propriétaire. Sa durée de validité dépend du résultat :</p>
<ul>
<li><strong>absence de plomb, ou concentration inférieure à 1 mg/cm²</strong> : validité illimitée ;</li>
<li><strong>concentration supérieure à 1 mg/cm²</strong> : le CREP doit dater de moins d'un an pour une vente, de moins de six ans à la signature d'un bail.</li>
</ul>
<p>Si vous avez acheté votre appartement, le CREP figure normalement dans le dossier de diagnostic remis lors de la vente : c'est le premier document à relire avant de repeindre. Pour les immeubles collectifs d'avant 1949, les parties communes devaient aussi avoir fait l'objet d'un CREP avant le 12 août 2008, d'après le ministère de la Transition écologique ; votre syndic peut vous le communiquer. Sans document, un diagnostiqueur certifié, que l'on trouve dans l'{{lien:Annuaire diagnostiqueurs|annuaire officiel}}, peut réaliser le repérage.</p>

<h2>Les gestes à éviter sur une peinture au plomb</h2>
<p>Le {{lien:Santé prévention plomb|ministère de la Santé}} (page mise à jour le 8 août 2024) est explicite : sur des supports recouverts de revêtements contenant du plomb, il faut éviter tout grattage, ponçage (surtout à sec), décapage, percements importants et démolition. Ce sont précisément les gestes de la préparation classique d'une peinture : il faut donc revoir la méthode avant de commencer.</p>
<p>Le ministère déconseille fortement de réaliser ces travaux sans une entreprise professionnelle. Si une intervention est malgré tout nécessaire, il demande de se protéger, d'éviter la dispersion des poussières et de faire un nettoyage attentif à la fin du chantier.</p>

<h2>Recouvrir plutôt que décaper</h2>
<p>La solution recommandée est souvent la plus simple : ne pas retirer l'ancienne peinture, mais la recouvrir. Le ministère de la Santé cite le papier peint ou la toile de verre dans les pièces sèches, et le carrelage dans les pièces humides. Service-Public décrit les travaux de suppression du risque de la même façon : poser des revêtements de recouvrement sur les surfaces dégradées, remplacer certains éléments si nécessaire et supprimer les causes de dégradation, comme les fuites, sans disperser de poussières de plomb.</p>
<p>Côté décoration, cela ouvre de vraies possibilités : une toile de verre à peindre accepte ensuite la teinte et la finition de votre choix (voir notre <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">guide des finitions de peinture</a>). Pour les menuiseries et boiseries d'origine, très exposées aux frottements, la décision se prend au cas par cas avec l'entreprise : recouvrir, remplacer l'élément, ou laisser en l'état une peinture saine.</p>

<h2>Protéger les occupants pendant les travaux</h2>
<p>Le ministère de la Santé recommande de tenir les enfants et les femmes en âge d'avoir des enfants éloignés du logement pendant la durée des travaux. L'{{lien:ARS IDF saturnisme|Agence régionale de santé d'Île-de-France}} ajoute des conseils pour le quotidien dans un logement ancien : nettoyer les sols avec une serpillère humide, en particulier lors de travaux sur des peintures, ne pas utiliser d'aspirateur sans filtre spécifique, laver souvent les mains des enfants, surtout avant les repas. Elle recommande aussi, pendant une grossesse, de faire repérer le risque d'exposition au plomb.</p>
<p>Ces précautions valent aussi pour les voisins : dans un immeuble, les poussières circulent par les paliers et les gaines. Un chantier bien protégé et bien nettoyé est la meilleure garantie, comme pour l'<a href="/journal/reperage-amiante-avant-travaux-obligatoire.html">amiante</a>, l'autre diagnostic à connaître avant de toucher à un logement ancien.</p>

<h2>Propriétaire bailleur ou vendeur : des obligations en plus</h2>
<p>Si le CREP relève des revêtements dégradés au-delà de 1 mg/cm², Service-Public indique que le propriétaire doit faire réaliser des travaux avant la vente ou la location, et protéger les occupants, par exemple en empêchant l'accès aux revêtements dégradés. Pour un bailleur, ne pas faire ces travaux avant de louer engage sa responsabilité pénale. Le CREP doit aussi être remis aux personnes qui interviennent dans le logement, rappelle le ministère de la Transition écologique.</p>
<p>Vous rénovez un appartement ancien à Paris ou en Île-de-France ? Joignez votre CREP à votre <a href="/contact.html">demande de devis</a> : nous en tenons compte pour proposer une méthode adaptée, recouvrement, remplacement ou simple remise en peinture, avant de rafraîchir vos murs et vos boiseries.</p>""",
        "faq": [
            ("Comment savoir si ma peinture contient du plomb ?",
             "<p>Si le logement a été construit avant le 1<sup>er</sup> janvier 1949, le risque existe. Le constat de risque d'exposition au plomb (CREP), obligatoire à la vente et à la location de ces logements, indique les revêtements concernés. À défaut, un diagnostiqueur certifié peut réaliser le repérage.</p>"),
            ("Peut-on poncer une ancienne peinture au plomb ?",
             "<p>Le ministère de la Santé recommande d'éviter tout grattage, ponçage (surtout à sec), décapage, percement important et démolition sur ces supports, car ils libèrent des poussières de plomb. Il conseille de recouvrir les surfaces et de confier les travaux à une entreprise.</p>"),
            ("Peut-on simplement repeindre par-dessus ?",
             "<p>La solution recommandée est de recouvrir les surfaces dégradées : papier peint ou toile de verre dans les pièces sèches, carrelage dans les pièces humides, selon le ministère de la Santé. Le point délicat est la préparation du support, qui ne doit pas disperser de poussières : faites-vous conseiller par l'entreprise.</p>"),
            ("Le CREP est-il valable longtemps ?",
             "<p>D'après Service-Public, il est valable sans limite de durée s'il ne relève pas de plomb ou une concentration inférieure à 1 mg/cm². Au-delà, il doit dater de moins d'un an pour une vente et de moins de six ans à la signature d'un bail.</p>"),
        ],
        "sources": [
            ("Service-Public — Habitat contenant du plomb (vérifié le 13 février 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F1141"),
            ("Service-Public — Diagnostic immobilier : constat de risque d'exposition au plomb (CREP) (vérifié le 17 août 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F1142"),
            ("Ministère de la Santé — Recommandations pour la prévention de l'exposition au plomb (mis à jour le 8 août 2024)", "https://sante.gouv.fr/sante-et-environnement/batiments/article/recommandations-pour-la-prevention-de-l-exposition-au-plomb"),
            ("ARS Île-de-France — Saturnisme : conseils pour se protéger des expositions au plomb (11 décembre 2025)", "https://www.iledefrance.ars.sante.fr/saturnisme-conseils-pour-se-proteger-des-expositions-au-plomb-logement-ancien-activites"),
            ("Ministère de la Transition écologique — Risques liés au plomb (publié le 2 novembre 2016)", "https://www.ecologie.gouv.fr/politiques-publiques/risques-lies-plomb-autres-risques-sanitaires"),
        ],
    },
    {
        "slug": "vente-immobiliere-que-doit-on-laisser-dans-le-logement",
        "title": "Vente immobilière : que doit-on laisser dans le logement ?",
        "h1": "Vente immobilière : que doit-on laisser dans le logement, que peut-on emporter ?",
        "description": "Vente immobilière : que doit-on laisser dans le logement ? Éléments scellés, miroirs, cuisine, luminaires, meubles vendus à part : les règles du Code civil.",
        "date": "2026-12-21",
        "category": "Home staging",
        "read": 5,
        "guide": None,
        "image": "/img/og/vente-immobiliere-que-doit-on-laisser-dans-le-logement.jpg",
        "answer": """<p>Lors d'une <strong>vente immobilière</strong>, ce que l'on doit laisser dans le logement dépend d'une distinction du Code civil : les meubles, qui se déplacent, repartent avec le vendeur, tandis que les éléments qu'il a attachés au logement « à perpétuelle demeure » (scellés, ou impossibles à retirer sans dégât) sont vendus avec lui. Pour tout ce qui se discute, cuisine, luminaires, miroirs, rangements, la seule réponse sûre est une liste écrite dans l'avant-contrat.</p>""",
        "body": """<p>Le miroir au-dessus de la cheminée, la cuisine posée il y a trois ans, les appliques du couloir, la bibliothèque faite sur mesure : au moment d'une <strong>vente immobilière</strong>, que doit-on laisser dans le logement et que peut-on emporter ? La question arrive souvent trop tard, le jour de la remise des clés. La réponse se trouve dans les articles 517 à 535 du Code civil, que nous avons relus sur Légifrance ({{lien:Légifrance distinction des biens|titre « De la distinction des biens »}}, version en vigueur en décembre 2026, et {{lien:Légifrance Code civil 525|article 525}}), et, pour les meubles vendus avec le logement, dans la {{lien:BOFiP vente meubles et immeubles|doctrine fiscale publiée au BOFiP}} (en vigueur depuis le 12 septembre 2012).</p>

<h2>Meubles ou immeubles : la distinction qui décide de tout</h2>
<p>Le Code civil classe les biens en deux familles. Sont meubles par nature ceux qui peuvent se transporter d'un lieu à un autre (article 528). Les immeubles, eux, le sont par leur nature, comme le bâtiment lui-même, ou « par destination » (article 517).</p>
<p>Cette seconde catégorie est celle qui crée les malentendus. Selon l'article 524, les objets mobiliers que le propriétaire a attachés à son bien « à perpétuelle demeure » deviennent des immeubles par destination. Juridiquement, ils font alors partie de l'appartement ou de la maison : ils sont compris dans ce que vous vendez, sauf si l'avant-contrat prévoit expressément le contraire.</p>

<h2>Ce qui reste : les éléments attachés « à perpétuelle demeure »</h2>
<p>L'article 525 précise quand le propriétaire est censé avoir attaché un objet à perpétuelle demeure :</p>
<ul>
<li>lorsqu'il est <strong>scellé</strong> en plâtre, à chaux ou à ciment ;</li>
<li>lorsqu'il <strong>ne peut pas être détaché sans être fracturé ou détérioré</strong>, ou sans abîmer la partie du logement à laquelle il est fixé ;</li>
<li>pour les <strong>glaces, tableaux et autres ornements</strong>, lorsque le panneau sur lequel ils sont fixés fait corps avec la boiserie ;</li>
<li>pour les <strong>statues</strong>, lorsqu'elles sont placées dans une niche faite exprès pour les recevoir, même si elles peuvent être enlevées sans dégât.</li>
</ul>
<p>Dans un appartement parisien ancien, ces critères désignent par exemple un miroir pris dans la boiserie au-dessus d'une cheminée ou des éléments de décor scellés dans le mur. Ce n'est donc pas la valeur de l'objet ni son ancienneté qui compte, mais la manière dont il est attaché au logement.</p>

<h2>Ce que le vendeur peut emporter</h2>
<p>À l'inverse, tout ce qui se déplace sans dégât reste un meuble. L'article 534 appelle « meubles meublants » ceux qui servent à l'usage et à l'ornement des pièces : sièges, tables, lits, glaces et pendules posées, tableaux accrochés qui font partie du mobilier. Ils ne sont pas compris dans la vente d'un logement, sauf accord entre vendeur et acheteur.</p>
<p>Et si le bien est vendu « meublé » ? L'article 535 répond que la vente d'une maison meublée ne comprend que les meubles meublants. Autant dire que le mot ne suffit pas : mieux vaut une liste qu'une formule.</p>

<h2>Cuisine, luminaires, rangements : les cas à écrire noir sur blanc</h2>
<p>Entre le canapé, que personne ne s'attend à trouver, et le miroir scellé, qui reste, il y a une zone grise : cuisine équipée, électroménager encastré, luminaires, tringles, étagères fixées, dressing ou bibliothèque sur mesure. Le Code civil ne dresse pas de liste pour ces équipements ; les critères de l'article 525 s'appliquent au cas par cas, selon la façon dont chaque élément est fixé, et deux personnes de bonne foi peuvent les lire différemment.</p>
<p>Notre conseil est donc pratique : avant de signer la promesse ou le compromis, faites le tour du logement pièce par pièce et notez ce qui reste et ce qui part. Faites figurer cette liste dans l'avant-contrat ou en annexe, et demandez à votre notaire de la relire : c'est lui qui tranchera les cas douteux. Une liste claire évite la plupart des désaccords le jour de la signature.</p>

<h2>Home staging : ce que l'acheteur voit n'est pas toujours ce qu'il achète</h2>
<p>La question se pose davantage encore quand le bien a été mis en scène. Après un <a href="/home-staging-paris.html">home staging</a>, une partie des meubles, des luminaires et des accessoires visibles sur les photos et pendant les visites peut avoir été installée pour la vente : elle repartira. D'autres éléments, posés pendant la remise en état, sont fixés et resteront.</p>
<p>Pour éviter toute déception, dites-le dès les visites et gardez la même cohérence dans l'<a href="/journal/annonce-immobiliere-mentions-obligatoires-photos.html">annonce et les photos</a>. Avant la mise en vente, c'est aussi le moment de <a href="/journal/desencombrer-avant-de-vendre-que-faire-des-meubles.html">désencombrer</a> : ce que vous ne comptez ni laisser ni emporter n'a pas besoin d'être montré. Et si vous déposez un élément fixé avant les visites, une remise en état propre du mur ou du plafond évite que l'acheteur ne découvre une trace à la place de ce qu'il avait vu.</p>

<h2>Vendre des meubles avec le logement : la liste chiffrée</h2>
<p>Vendeur et acheteur peuvent aussi s'entendre pour que des meubles restent, contre un prix. Le point a une conséquence fiscale, décrite par l'administration au BOFiP : lorsqu'un même acte porte sur des meubles et un immeuble, les droits d'enregistrement sont calculés sur la totalité du prix au tarif des immeubles, sauf si deux conditions sont réunies. Il faut un prix particulier pour les meubles, et il faut que ces meubles soient désignés et estimés article par article, dans l'acte ou dans un état annexé.</p>
<p>L'administration précise que ces conditions doivent être rigoureusement remplies, et rappelle que les parties ont intérêt à majorer la part des meubles : l'estimation doit donc correspondre à la valeur réelle de chaque objet. Les éléments qui sont devenus immeubles par destination, eux, font partie de l'immeuble. La rédaction de cette liste se prépare avec le notaire ; côté vendeur, voir aussi notre article sur la <a href="/journal/plus-value-immobiliere-travaux-deductibles.html">plus-value immobilière</a>.</p>
<p>Vous préparez la vente d'un appartement à Paris ou en Île-de-France ? Décrivez-le dans une <a href="/contact.html">demande de devis</a> : nous voyons avec vous ce qui mérite d'être rafraîchi, déposé ou mis en valeur avant les photos et les visites.</p>""",
        "faq": [
            ("Le vendeur peut-il emporter la cuisine équipée ?",
             "<p>Le Code civil ne cite pas la cuisine. Tout dépend de la manière dont elle est fixée : d'après l'article 525, un élément scellé ou qui ne peut pas être retiré sans dégât est attaché au logement à perpétuelle demeure et vendu avec lui. Comme l'appréciation se fait au cas par cas, précisez dans l'avant-contrat ce qui reste (meubles, plan de travail, électroménager) et demandez l'avis du notaire.</p>"),
            ("Les luminaires et les tringles à rideaux restent-ils dans le logement ?",
             "<p>Aucun texte ne les vise expressément. Un élément qui se démonte sans abîmer le logement est en principe un meuble que le vendeur peut emporter, mais l'acheteur qui l'a vu en visite peut s'attendre à le trouver. Le plus simple est de l'écrire : une ligne dans la liste annexée à l'avant-contrat suffit.</p>"),
            ("Un miroir fixé au-dessus de la cheminée fait-il partie de la vente ?",
             "<p>Oui s'il répond aux critères de l'article 525 du Code civil : les glaces d'un appartement sont censées être attachées à perpétuelle demeure lorsque le panneau sur lequel elles sont fixées fait corps avec la boiserie, ou lorsqu'elles sont scellées. Un miroir simplement posé ou accroché reste un meuble.</p>"),
            ("Que comprend la vente d'un logement « meublé » ?",
             "<p>Selon l'article 535 du Code civil, la vente d'une maison meublée ne comprend que les meubles meublants, c'est-à-dire ceux qui servent à l'usage et à l'ornement des pièces (article 534). Pour éviter toute discussion, mieux vaut annexer à l'acte une liste détaillée des meubles laissés.</p>"),
            ("Pourquoi lister et estimer les meubles vendus avec le logement ?",
             "<p>D'après la doctrine fiscale publiée au BOFiP, lorsque l'acte porte à la fois sur des meubles et sur un immeuble, les droits sont calculés sur la totalité du prix au tarif des immeubles, sauf si un prix particulier est stipulé pour les meubles et s'ils sont désignés et estimés article par article. L'estimation doit correspondre à leur valeur réelle.</p>"),
        ],
        "sources": [
            ("Légifrance — Code civil, « De la distinction des biens », articles 516 à 543 (version en vigueur en décembre 2026)", "https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006117894/"),
            ("Légifrance — Code civil, article 525 (en vigueur depuis le 21 mars 1804)", "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006428682"),
            ("BOFiP — BOI-ENR-DMTOI-10-120, vente simultanée de meubles et d'immeubles (en vigueur depuis le 12 septembre 2012)", "https://bofip.impots.gouv.fr/bofip/7337-PGP.html/identifiant=BOI-ENR-DMTOI-10-120-20120912"),
        ],
    },
    {
        "slug": "logement-classe-g-peut-on-encore-le-louer",
        "title": "Logement classé G : peut-on encore le louer en 2027 ?",
        "h1": "Logement classé G au DPE : peut-on encore le louer en 2027 ?",
        "description": "Logement classé G : interdiction de louer selon la date du bail, reconduction tacite, recours du locataire, nouveau calcul du DPE en 2027 et travaux.",
        "date": "2026-12-20",
        "category": "Vendre / louer",
        "read": 5,
        "guide": "isolation-murs-par-l-interieur-quelle-technique",
        "image": "/img/og/logement-classe-g-peut-on-encore-le-louer.jpg",
        "answer": """<p>En France métropolitaine, un <strong>logement classé G</strong> au DPE n'est plus considéré comme décent pour tout bail signé, renouvelé ou reconduit tacitement depuis le 1er janvier 2025 : il ne peut donc plus être proposé à la location en l'état. Un bail plus ancien se poursuit, mais la règle le rattrape à sa prochaine reconduction. Avant d'engager des travaux, vérifiez l'étiquette : le calcul du DPE change au 1er janvier 2027 pour les logements chauffés à l'électricité.</p>""",
        "body": """<p>Studio sous les toits, deux-pièces chauffé par de vieux convecteurs : à Paris, l'étiquette énergie pèse sur beaucoup de locations. Que devient un <strong>logement classé G</strong> quand il est loué, ou quand on veut le louer ? Nous avons repris la fiche Service-Public {{lien:Service-Public logement décent|« Logement à louer décent »}} (vérifiée le 21 mars 2025), les actualités Service-Public {{lien:Service-Public interdiction location G|sur l'interdiction de louer les logements G}} (3 janvier 2025) et {{lien:Service-Public nouveau calcul DPE 2027|sur le nouveau calcul du DPE}} (1er septembre 2026), ainsi que deux pages de l'ANIL, {{lien:ANIL obligations étiquette G|« Nouvelles obligations pour les logements avec une étiquette G »}} (31 janvier 2026) et {{lien:ANIL loyer logements énergivores|sur le loyer des logements énergivores}} (à jour au 20 septembre 2022), consultées le 20 décembre 2026.</p>

<h2>Ce que dit la règle : un logement G n'est plus « décent »</h2>
<p>Un bailleur doit louer un logement décent, et la performance énergétique fait partie des critères. La loi « climat et résilience » du 22 août 2021 a fixé un calendrier progressif, que Service-Public résume ainsi pour la métropole, selon la date à laquelle le bail est signé, renouvelé ou reconduit tacitement :</p>
<ul>
<li><strong>de 2025 à 2027</strong> : le logement doit être classé entre A et F ; la classe G est donc exclue ;</li>
<li><strong>de 2028 à 2033</strong> : entre A et E ; la classe F sort à son tour au 1er janvier 2028 ;</li>
<li><strong>à partir de 2034</strong> : entre A et D ; la classe E est concernée au 1er janvier 2034.</li>
</ul>
<p>L'étiquette est celle du diagnostic de performance énergétique, l'un des <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires</a> à fournir pour vendre comme pour louer.</p>

<h2>Bail en cours : la règle s'applique à la reconduction</h2>
<p>L'interdiction ne met pas fin aux locations en cours. Selon Service-Public, elle vise les contrats signés, renouvelés ou tacitement reconduits à partir du 1er janvier 2025 : un bail signé avant cette date n'est pas concerné tout de suite, il le devient à son renouvellement ou à sa reconduction tacite.</p>
<p>L'ANIL donne un exemple d'actualité : pour un bail signé le 1er janvier 2024 pour trois ans, le propriétaire doit avoir réalisé les travaux avant le 1er janvier 2027, date de reconduction du bail; à défaut, le logement est non décent à cette date. Le locataire, lui, n'a pas à partir : la législation ne lui interdit pas de continuer à y vivre, précise l'ANIL.</p>
<p>Premier réflexe du bailleur : noter la date de la prochaine reconduction du bail. Un logement G vacant, ou acheté pour être loué, ne peut pas être mis en location en l'état : les travaux passent avant le nouveau bail.</p>

<h2>Que peut faire le locataire d'un logement classé G ?</h2>
<p>Une fois le bail concerné, le locataire peut demander la mise en conformité. Service-Public décrit les étapes : signaler par écrit au bailleur les signes de non-décence, de préférence par lettre recommandée avec accusé de réception ; le mettre en demeure de réaliser les travaux s'il conteste ; puis, après deux mois sans réponse ou si le désaccord persiste, saisir le juge des contentieux de la protection. Une conciliation préalable, gratuite, est possible sans être obligatoire.</p>
<p>Le juge peut fixer les travaux à réaliser et leur délai, réduire le loyer, ou suspendre son paiement et la durée du bail jusqu'à l'exécution des travaux. En revanche, le locataire ne doit en aucun cas cesser de lui-même de payer tout ou partie du loyer.</p>
<p>La fiche prévoit aussi des cas où le juge ne peut pas ordonner les travaux, par exemple lorsqu'ils risquent d'abîmer le bâti (ce qu'atteste une note d'architecte) ou lorsqu'ils ont été refusés par l'autorité chargée de l'urbanisme ou du patrimoine parce qu'ils modifient l'extérieur ou le décor de l'immeuble. C'est au propriétaire d'en apporter la preuve ; pour les immeubles en copropriété, reportez-vous à la fiche Service-Public, les règles dépendant de la date du bail.</p>

<h2>Peut-on augmenter le loyer d'un logement G ?</h2>
<p>Non. D'après l'ANIL, depuis le 24 août 2022, le loyer d'un logement classé F ou G ne peut plus être augmenté : ni lors d'une remise en location, où le nouveau loyer ne peut pas dépasser celui du locataire précédent, ni par la révision en cours de bail, ni au renouvellement. La mesure vaut pour les contrats conclus depuis cette date et, progressivement, pour les baux plus anciens à leur reconduction. Un logement F reste donc louable jusqu'en 2028, mais son loyer est déjà gelé.</p>

<h2>Janvier 2027 : vérifiez d'abord votre étiquette</h2>
<p>Avant de chiffrer des travaux, regardez si l'étiquette est toujours la bonne. Service-Public annonce qu'à partir du 1er janvier 2027, le facteur de conversion de l'électricité utilisé dans le DPE passe de 1,9 à 1,7 (arrêté du 19 août 2026). Pour les logements qui utilisent l'électricité pour le chauffage ou l'eau chaude, l'étiquette peut gagner une classe, plus rarement deux pour de petits logements ; certains sortiront ainsi des classes F ou G. L'amélioration n'est pas systématique, mais aucun logement ne sera moins bien classé.</p>
<p>Les DPE déjà réalisés restent valables dix ans. Si le nouveau calcul améliore votre classement, la mise à jour est gratuite et sans nouvelle visite du diagnostiqueur, sur le site de l'{{lien:Observatoire DPE ADEME|Observatoire DPE-Audit de l'ADEME}}.</p>

<h2>Quels travaux pour sortir de la classe G ?</h2>
<p>Le DPE propose des scénarios de travaux, mais l'ANIL rappelle que seul un professionnel peut déterminer précisément ce qui est nécessaire. En appartement, les leviers sont connus : l'isolation des murs donnant sur l'extérieur (voir notre <a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">guide de l'isolation par l'intérieur</a>), le remplacement des <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres</a>, des <a href="/guides/radiateur-electrique-convecteur-rayonnant-ou-inertie.html">radiateurs</a> et du <a href="/guides/chauffe-eau-electrique-instantane-ou-thermodynamique.html">chauffe-eau</a>, et une ventilation qui fonctionne. Ceux qui touchent aux parties communes ou à la façade demandent l'accord de la copropriété.</p>
<p>Côté financement, l'ANIL cite MaPrimeRénov', l'<a href="/journal/eco-ptz-conditions-travaux-finances.html">éco-prêt à taux zéro</a> et les aides locales, et renvoie vers l'ADIL et France Rénov' pour un conseil gratuit. Si le logement est occupé, les travaux s'organisent avec le locataire : voir <a href="/journal/travaux-logement-loue-droits-bailleur.html">Travaux dans un logement loué : droits du bailleur</a>.</p>
<p>Vous êtes bailleur à Paris ou en Île-de-France et votre bien est classé F ou G ? Décrivez-le dans une <a href="/contact.html">demande de devis</a> : nous regardons avec vous quels travaux de <a href="/renovation-appartement-paris.html">rénovation</a> sont réalisables dans l'appartement et dans quel ordre les mener.</p>""",
        "faq": [
            ("Un logement classé G peut-il encore être loué ?",
             "<p>En métropole, plus pour un bail signé, renouvelé ou reconduit tacitement depuis le 1er janvier 2025 : selon Service-Public, le logement doit alors être classé entre A et F pour être décent. Un bail signé avant 2025 se poursuit jusqu'à sa prochaine reconduction ou son renouvellement, date à laquelle la règle s'applique.</p>"),
            ("Mon locataire doit-il quitter un logement classé G ?",
             "<p>Non. L'ANIL précise que la législation n'interdit pas au locataire de continuer à vivre dans le logement. Une fois le bail reconduit, il peut en revanche demander au propriétaire de réaliser les travaux, puis saisir le juge des contentieux de la protection si rien n'est fait.</p>"),
            ("Quand les logements classés F et E seront-ils concernés ?",
             "<p>Selon le calendrier repris par Service-Public pour la métropole, les logements classés F ne seront plus décents à partir du 1er janvier 2028 et les logements classés E à partir du 1er janvier 2034, toujours selon la date de signature, de renouvellement ou de reconduction du bail.</p>"),
            ("Le nouveau calcul du DPE de 2027 peut-il faire sortir mon logement de la classe G ?",
             "<p>C'est possible si le logement utilise l'électricité pour le chauffage ou l'eau chaude : Service-Public indique que l'étiquette peut gagner une classe, parfois deux pour de petits logements, sans que ce soit systématique. La mise à jour se fait gratuitement sur le site de l'Observatoire DPE-Audit de l'ADEME, sans nouvelle visite.</p>"),
            ("Le locataire peut-il arrêter de payer son loyer si le logement est classé G ?",
             "<p>Non. Service-Public indique que le locataire ne doit en aucun cas cesser de payer tout ou partie de son loyer de sa propre initiative. Seul le juge peut réduire le loyer ou en suspendre le paiement jusqu'à la réalisation des travaux.</p>"),
        ],
        "sources": [
            ("Service-Public — Logement à louer décent (vérifié le 21 mars 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2042"),
            ("Service-Public — Les passoires thermiques les moins bien isolées ne peuvent plus être mises en location (3 janvier 2025)", "https://www.service-public.gouv.fr/particuliers/actualites/A17975"),
            ("Service-Public — Nouveau calcul du DPE : votre logement est-il concerné ? (1er septembre 2026)", "https://www.service-public.gouv.fr/particuliers/actualites/A18446"),
            ("ANIL — Nouvelles obligations pour les logements avec une étiquette G (31 janvier 2026)", "https://www.anil.org/parole-expert-logement-renovation-energetique/nouvelles-obligations-logements-etiquette-g/"),
            ("ANIL — Bailleur : est-il possible d'augmenter le loyer des logements énergivores ? (à jour au 20 septembre 2022)", "https://www.anil.org/parole-expert-logement-energivore-location-loyer/"),
        ],
    },
    {
        "slug": "travaux-bruyants-paris-quels-horaires",
        "title": "Travaux bruyants à Paris : quels horaires respecter ?",
        "h1": "Travaux bruyants à Paris : quels horaires respecter dans un appartement ?",
        "description": "Travaux bruyants à Paris : horaires autorisés en semaine et le samedi, dimanches et jours fériés interdits, règlement de copropriété, recours et sanctions.",
        "date": "2026-12-18",
        "category": "Aides & règles",
        "read": 5,
        "guide": None,
        "image": "/img/og/travaux-bruyants-paris-quels-horaires.jpg",
        "answer": """<p>À Paris, les <strong>travaux bruyants</strong> qui gênent le voisinage sont interdits avant 7 h et après 22 h en semaine, avant 8 h et après 20 h le samedi, et toute la journée les dimanches et jours fériés, à l'intérieur des immeubles comme sur la voie publique (arrêté municipal du 12 juillet 2017). Le règlement de copropriété peut prévoir des plages plus courtes, et même aux heures permises un bruit excessif par sa durée, sa répétition ou son intensité reste sanctionnable.</p>""",
        "body": """<p>Perceuse, ponceuse à parquet, démolition d'une cloison : dans un immeuble parisien, tout le monde entend le chantier du voisin. Avant de lancer des <strong>travaux bruyants à Paris</strong>, mieux vaut connaître les horaires à respecter, pour vous comme pour l'entreprise qui intervient chez vous. Nous avons repris l'{{lien:Paris arrêté bruits de voisinage 2017|arrêté municipal du 12 juillet 2017}} relatif aux bruits de voisinage (Bulletin municipal officiel du 18 juillet 2017), la page {{lien:Paris signaler nuisances sonores|« Comment signaler les nuisances sonores ? »}} de la Ville de Paris (mise à jour le 29 avril 2025) et les fiches Service-Public sur les {{lien:Service-Public bruits de voisinage|bruits de voisinage}} (vérifiée le 24 octobre 2025) et les {{lien:Service-Public bruits de chantier|bruits de chantier}} (vérifiée le 26 mai 2026), consultés le 18 décembre 2026.</p>

<h2>Les horaires fixés par l'arrêté parisien</h2>
<p>Service-Public le rappelle : au niveau national, il n'existe pas de plages horaires précises pour le bruit, en dehors du tapage nocturne entre 22 h et 7 h. Ce sont les arrêtés du maire ou du préfet qui fixent les horaires, commune par commune. À Paris, l'article 2 de l'arrêté du 12 juillet 2017 interdit les travaux bruyants et gênant le voisinage, « en tous lieux, à l'intérieur des immeubles comme sur le domaine public » :</p>
<ul>
<li><strong>en semaine</strong> : avant 7 h et après 22 h ;</li>
<li><strong>le samedi</strong> : avant 8 h et après 20 h ;</li>
<li><strong>les dimanches et jours fériés</strong> : toute la journée.</li>
</ul>
<p>La Ville de Paris reprend ces mêmes horaires pour les chantiers sur sa page consacrée aux nuisances sonores. La règle vaut pour un chantier confié à une entreprise comme pour le bricolage du samedi : le texte vise les travaux, sans distinguer qui les réalise. Ces horaires sont propres à Paris : dans les autres communes d'Île-de-France, c'est l'arrêté municipal ou préfectoral local qui s'applique, et il peut être différent. Renseignez-vous auprès de la mairie.</p>

<h2>Respecter les horaires ne suffit pas toujours</h2>
<p>Une plage qui va de 7 h à 22 h ne donne pas le droit de poncer quinze heures d'affilée. L'article 1 du même arrêté interdit, de jour comme de nuit, d'émettre « sans nécessité ou par défaut de précautions » des bruits qui portent atteinte à la tranquillité du voisinage par leur durée, leur répétition ou leur intensité. Service-Public retient les mêmes critères pour apprécier un trouble anormal de voisinage, en tenant compte du contexte local.</p>
<p>Pour les chantiers, Service-Public observe d'ailleurs qu'en pratique les travaux sont généralement réalisés les jours ouvrables de 8 h à 20 h (ou de 7 h 30 à 19 h 30), et que l'entreprise doit éviter tout bruit excessif ou évitable. Autre point de l'arrêté parisien, souvent ignoré : les travaux réalisés dans un bâtiment ne doivent pas diminuer sensiblement l'isolement acoustique des parois (article 8). C'est à garder en tête quand on remplace une moquette par un sol dur : voir notre <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">guide des revêtements de sol</a>.</p>

<h2>Le règlement de copropriété peut être plus strict</h2>
<p>L'arrêté fixe un cadre général ; votre immeuble peut en avoir un plus serré. Selon Service-Public, le règlement de copropriété peut interdire de troubler la tranquillité des occupants par tout bruit, et ses clauses s'imposent aux propriétaires comme aux locataires ; c'est le syndic qui en est le garant. Un règlement peut ainsi prévoir pour les travaux des plages plus courtes que celles de l'arrêté.</p>
<p>Relisez donc le règlement avant de fixer le planning, et transmettez-le à l'entreprise. Si les travaux touchent aux parties communes ou à l'aspect extérieur de l'immeuble, une autorisation de l'assemblée générale s'ajoute : voir notre article <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">Travaux en copropriété : faut-il une autorisation ?</a></p>

<h2>Peut-on travailler le soir, le dimanche ou un jour férié ?</h2>
<p>Pour des travaux bruyants, non : le dimanche et les jours fériés sont interdits toute la journée. L'arrêté prévoit seulement que des dérogations peuvent être accordées aux entreprises, sur demande expresse, quand la nécessité de poursuivre les travaux est avérée. D'après la Ville de Paris, l'entreprise doit adresser sa demande au Bureau d'actions contre les nuisances professionnelles au plus tard 8 jours avant la date prévue.</p>
<p>Rien n'empêche en revanche de garder pour ces créneaux les tâches silencieuses : peinture, joints, montage de meubles, nettoyage.</p>

<h2>Que risque-t-on en cas de non-respect ?</h2>
<p>Pour les bruits de voisinage, dont ceux des outils de bricolage, la Ville de Paris précise que le constat ne nécessite aucune mesure acoustique. Le voisin gêné peut s'adresser au syndic ou au bailleur, puis au commissariat de son arrondissement : les agents peuvent adresser une mise en garde ou verbaliser. Service-Public indique, en cas de plainte, une amende pouvant aller jusqu'à 450 €, et pour le tapage une amende forfaitaire de 68 € (180 € au-delà de 45 jours).</p>
<p>Pour un chantier, Service-Public mentionne une amende pouvant atteindre 1 500 € (3 000 € en cas de récidive), l'interruption du chantier après injonction du maire si les prescriptions de l'arrêté ne sont pas respectées, et des dommages et intérêts si le juge reconnaît un trouble anormal. Mieux vaut un planning bien pensé qu'un chantier arrêté.</p>

<h2>Organiser un chantier qui ménage les voisins</h2>
<ul>
<li><strong>Prévenir</strong> : un mot dans le hall ou dans les boîtes aux lettres, avec les dates, la nature des travaux et un contact. Service-Public le conseille aussi, pour que les voisins tolèrent le bruit occasionné.</li>
<li><strong>Regrouper les phases bruyantes</strong> (démolition, saignées, ponçage) sur quelques jours annoncés, en journée et en semaine.</li>
<li><strong>Éviter les heures sensibles</strong> : tôt le matin, l'heure du déjeuner, la fin de journée.</li>
<li><strong>Protéger les parties communes</strong> et organiser l'évacuation des gravats, souvent aussi bruyante que les travaux.</li>
<li><strong>Demander le planning à l'entreprise</strong> dès le devis : voir <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">que vérifier avant de signer un devis de travaux</a>.</li>
</ul>
<p>Vous préparez une <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a> ? Décrivez votre projet dans une <a href="/contact.html">demande de devis</a> : nous verrons avec vous le règlement de l'immeuble et l'organisation du chantier, phases bruyantes comprises.</p>""",
        "faq": [
            ("Jusqu'à quelle heure peut-on faire des travaux bruyants à Paris ?",
             "<p>Selon l'arrêté municipal du 12 juillet 2017, jusqu'à 22 h en semaine et jusqu'à 20 h le samedi, à partir de 7 h en semaine et de 8 h le samedi. Le règlement de copropriété peut imposer des horaires plus courts, et un bruit excessif par sa durée, sa répétition ou son intensité reste sanctionnable à toute heure.</p>"),
            ("Peut-on faire des travaux le dimanche à Paris ?",
             "<p>Pas de travaux bruyants : l'arrêté parisien les interdit toute la journée les dimanches et jours fériés. Seules les entreprises peuvent obtenir une dérogation, sur demande expresse et si la nécessité de poursuivre les travaux est avérée. Les tâches silencieuses restent possibles.</p>"),
            ("Ces horaires s'appliquent-ils aussi au bricolage d'un particulier ?",
             "<p>Oui : l'arrêté vise les travaux bruyants et gênant le voisinage « en tous lieux, à l'intérieur des immeubles comme sur le domaine public », sans distinguer le particulier de l'entreprise. La Ville de Paris range les outils de bricolage parmi les bruits de voisinage, constatés sans mesure acoustique.</p>"),
            ("Que faire si un voisin fait des travaux en dehors des horaires ?",
             "<p>Service-Public conseille d'abord d'aller voir l'occupant, puis de lui écrire, et en copropriété d'avertir le syndic. Sans arrangement, la Ville de Paris indique de contacter le commissariat de l'arrondissement au 34 30 ; une tentative de règlement amiable (conciliateur, médiateur) est obligatoire avant de saisir le tribunal.</p>"),
        ],
        "sources": [
            ("Ville de Paris — Arrêté du 12 juillet 2017, réglementation relative aux bruits de voisinage (Bulletin municipal officiel du 18 juillet 2017)", "https://cdn.paris.fr/paris/2020/01/31/5ff5e7e00454eae2e5174aa15b0dcde5.pdf"),
            ("Ville de Paris — Comment signaler les nuisances sonores ? (mise à jour le 29 avril 2025)", "https://www.paris.fr/pages/nuisances-sonores-qui-faut-il-alerter-8198"),
            ("Service-Public — Troubles de voisinage : bruits créés par des comportements anormaux (vérifié le 24 octobre 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F612"),
            ("Service-Public — Troubles de voisinage : bruits d'activité professionnelle, chantier (vérifié le 26 mai 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F31117"),
        ],
    },
    {
        "slug": "reception-des-travaux-comment-emettre-des-reserves",
        "title": "Réception des travaux : comment émettre des réserves ?",
        "h1": "Réception des travaux : comment vérifier le chantier et émettre des réserves sur le procès-verbal ?",
        "description": "Réception des travaux : visite de fin de chantier, procès-verbal, réserves à noter, consignation du solde et garanties qui démarrent. La méthode pas à pas.",
        "date": "2026-12-17",
        "category": "Rénovation",
        "read": 6,
        "guide": "revetement-de-sol-parquet-stratifie-vinyle-carrelage",
        "image": "/img/og/reception-des-travaux-comment-emettre-des-reserves.jpg",
        "answer": """<p>La <strong>réception des travaux</strong> est l'acte par lequel vous acceptez le chantier, avec ou sans réserves, en signant un procès-verbal avec l'entreprise. Tout défaut visible qui n'y est pas noté est considéré comme accepté : faites la visite pièce par pièce, décrivez chaque réserve précisément et fixez par écrit un délai pour la reprendre. La signature fait aussi démarrer les garanties de parfait achèvement (1 an), de bon fonctionnement (2 ans) et décennale (10 ans).</p>""",
        "body": """<p>Les derniers coups de pinceau sont donnés, les bâches sont pliées : reste une étape que beaucoup de particuliers expédient en dix minutes sur le palier, alors qu'elle conditionne tout ce qui suit. La <strong>réception des travaux</strong> fixe ce que vous acceptez, ce qui reste à reprendre et le point de départ des garanties légales. Nous avons repris la fiche {{lien:Service-Public garanties après réception|« Garanties après la réception des travaux »}} de Service-Public (vérifiée le 25 septembre 2026), la page {{lien:France Rénov' réceptionner travaux|« Bien réceptionner vos travaux »}} de France Rénov' et la page {{lien:ANIL déroulement des travaux|« Déroulement des travaux »}} de l'ANIL, consultées le 17 décembre 2026.</p>

<h2>Qu'est-ce que la réception des travaux ?</h2>
<p>Service-Public la définit comme l'acte par lequel le maître d'ouvrage, c'est-à-dire vous, accepte les travaux réalisés par les entreprises, avec ou sans réserves. Elle marque officiellement la fin du chantier. France Rénov' précise qu'elle n'est pas obligatoire mais fortement recommandée, et que c'est à ce moment que vous devenez responsable de l'ouvrage réalisé.</p>
<p>Elle se fait en présence de l'entreprise, et la réception ne peut pas se faire sans vous, insiste l'ANIL. Si plusieurs corps de métier sont intervenus (plombier, électricien, peintre…), vous pouvez organiser une réception unique ou une réception avec chaque entreprise ; l'ANIL note qu'une réception unique facilite la mise en jeu éventuelle des garanties. Si un maître d'œuvre coordonne le chantier, c'est lui qui conduit cette visite.</p>

<h2>Préparer la visite de fin de chantier</h2>
<p>Avant le rendez-vous, ressortez le devis signé et ses éventuels avenants : la visite consiste d'abord à vérifier que tout ce qui était prévu a été fait, et fait comme prévu. Venez avec de quoi noter et photographier, de la lumière (une lampe révèle les défauts d'une peinture ou d'un enduit), et prévoyez du temps : une visite au pas de course est la meilleure façon d'oublier une réserve. Si vous ne vous sentez pas à l'aise, l'ANIL rappelle que vous pouvez vous faire assister par un professionnel du bâtiment.</p>

<h2>Que vérifier, pièce par pièce ?</h2>
<p>France Rénov' et l'ANIL recommandent une inspection minutieuse et le test de chaque équipement. Dans un appartement rénové, cela donne par exemple :</p>
<ul>
<li><strong>Électricité</strong> : chaque prise, chaque interrupteur, chaque point lumineux, le tableau et ses repérages.</li>
<li><strong>Plomberie</strong> : faire couler l'eau chaude et froide partout, vérifier l'évacuation, l'absence de fuite sous l'évier et derrière les trappes, les joints de silicone.</li>
<li><strong>Menuiseries</strong> : ouverture et fermeture des fenêtres et des portes, réglage des quincailleries, état des seuils.</li>
<li><strong>Chauffage et ventilation</strong> : mise en route, bouches d'extraction en place et dégagées.</li>
<li><strong>Finitions</strong> : sols (planéité, plinthes, raccords entre revêtements : voir notre <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">guide des revêtements de sol</a>), murs et plafonds sous lumière rasante, faïence, angles, joints.</li>
<li><strong>Propreté</strong> : France Rénov' conseille de vérifier que le logement est débarrassé des déchets du chantier et laissé en bon état.</li>
</ul>
<p>Pour tout nouvel appareil (chaudière, chauffe-eau, VMC), demandez qu'on vous en explique le fonctionnement et récupérez les notices.</p>

<h2>Comment rédiger une réserve sur le procès-verbal</h2>
<p>Le procès-verbal de réception est un écrit daté et signé par vous et par l'entreprise ; chacun en garde un exemplaire. Une réserve utile est <strong>précise</strong> : la pièce, l'endroit, le défaut constaté. « Peinture à reprendre » ne suffit pas ; « chambre 1, mur côté fenêtre : traces de rouleau et manque de couverture sous l'appui » permet à chacun de savoir ce qui est attendu. Joignez des photos datées si possible.</p>
<p>L'ANIL conseille de fixer par écrit avec l'entreprise le <strong>délai dans lequel les réserves seront levées</strong>. Retenez surtout la règle rappelée par Service-Public : si vous ne signalez pas un désordre visible, il est considéré comme accepté, et vous ne pourrez plus demander sa réparation au titre des garanties. Les défauts qui n'étaient pas visibles le jour de la réception restent, eux, couverts selon leur nature.</p>
<p>Si le chantier n'est manifestement pas terminé, l'ANIL indique que vous pouvez refuser la réception et la reporter à l'amiable. Si vous devez vous réinstaller avant la réception, prévoyez par écrit que l'entrée dans les lieux ne vaut pas réception.</p>

<h2>Le solde, la retenue de garantie et la levée des réserves</h2>
<p>Selon l'ANIL, un contrat d'entreprise peut prévoir qu'une part du prix, au plus 5 %, soit consignée jusqu'à la réparation des désordres signalés ; sans clause en ce sens, la consignation du solde suppose l'accord de l'entrepreneur ou une décision du juge. La consignation se fait auprès d'un tiers (Caisse des dépôts, notaire ou autre professionnel présentant une garantie financière). D'après l'{{lien:Légifrance retenue de garantie|article 2 de la loi du 16 juillet 1971}}, les sommes sont libérées un an après la réception, sauf opposition motivée notifiée par lettre recommandée. Notre article sur le <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">devis de travaux</a> explique comment prévoir cette retenue dès la signature.</p>
<p>Quand les reprises sont faites, constatez-le par écrit (une levée de réserves signée des deux parties), puis réglez le solde et récupérez les factures : France Rénov' rappelle qu'elles servent pour les aides. Si vous aviez déposé une autorisation d'urbanisme, France Rénov' conseille aussi de transmettre une copie du procès-verbal à la mairie.</p>

<h2>Après la réception : les garanties qui démarrent</h2>
<p>Service-Public détaille trois garanties qui courent à partir de la réception :</p>
<ol>
<li>la <strong>garantie de parfait achèvement</strong>, un an : l'entreprise répare tous les désordres notés au procès-verbal et ceux signalés pendant l'année, par lettre recommandée avec avis de réception, en lui fixant un délai ;</li>
<li>la <strong>garantie de bon fonctionnement</strong>, deux ans : les équipements qu'on peut retirer sans abîmer le bâti, comme un ballon d'eau chaude ;</li>
<li>la <strong>garantie décennale</strong>, dix ans : les dommages graves qui n'étaient pas décelables à la réception. Voir notre article sur l'<a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale d'un artisan</a>.</li>
</ol>
<p>Sans réparation dans le délai fixé, une médiation puis le tribunal judiciaire sont possibles, à condition d'agir avant la fin de la garantie concernée. Rangez ensemble devis, procès-verbal, levée des réserves, factures et attestations : on vous les demandera en cas de sinistre ou lors de la vente.</p>
<p>À l'atelier, la réception se fait avec vous, pièce par pièce, et chaque réserve est notée puis levée par écrit. Si vous préparez une <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>, décrivez votre projet dans une <a href="/contact.html">demande de devis</a> : nous vous expliquerons comment se déroulera le chantier, jusqu'à sa réception.</p>""",
        "faq": [
            ("La réception des travaux est-elle obligatoire ?",
             "<p>Non, mais France Rénov' la recommande fortement : c'est l'acte qui marque la fin du chantier, fixe ce que vous acceptez et fait démarrer les garanties légales. Sans procès-verbal écrit, il est plus difficile de prouver la date de réception et les défauts signalés.</p>"),
            ("Que se passe-t-il si j'oublie une réserve à la réception ?",
             "<p>Selon Service-Public, un désordre visible non signalé est considéré comme accepté et ne peut plus être réparé au titre des garanties. Un défaut qui n'était pas visible le jour de la réception reste couvert : signalez-le à l'entreprise par lettre recommandée avec avis de réception pendant l'année de parfait achèvement.</p>"),
            ("Peut-on retenir une partie du paiement en cas de réserves ?",
             "<p>Oui, si le contrat le prévoit : l'ANIL indique qu'au plus 5 % du montant des travaux peuvent être consignés jusqu'à la levée des réserves, auprès d'un tiers. Sans clause, il faut l'accord de l'entreprise ou une décision du juge.</p>"),
            ("Peut-on refuser la réception des travaux ?",
             "<p>Oui, si les travaux prévus au devis ne sont pas exécutés ou si les défauts sont tels que le chantier peut être considéré comme inachevé, selon l'ANIL. La réception est alors reportée à l'amiable, ou le juge peut être saisi pour obtenir l'achèvement.</p>"),
        ],
        "sources": [
            ("Service-Public — Garanties après la réception des travaux (vérifié le 25 septembre 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2958"),
            ("France Rénov' — Bien réceptionner vos travaux (consulté le 17 décembre 2026)", "https://france-renov.gouv.fr/receptionner-travaux"),
            ("ANIL — Déroulement des travaux (consulté le 17 décembre 2026)", "https://www.anil.org/votre-projet/vous-achetez-vous-construisez/deroulement-des-travaux/"),
            ("Légifrance — Loi n° 71-584 du 16 juillet 1971, article 2 (retenues de garantie)", "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006474230"),
        ],
    },
    {
        "slug": "ravalement-facade-obligatoire-paris",
        "title": "Ravalement de façade à Paris : est-il obligatoire ?",
        "h1": "Ravalement de façade à Paris : est-il obligatoire, et comment se déroule-t-il en copropriété ?",
        "description": "Ravalement de façade à Paris : obligation tous les 10 ans, injonction de la Ville, vote en copropriété, déclaration préalable et isolation à prévoir.",
        "date": "2026-12-16",
        "category": "Copropriété",
        "read": 6,
        "guide": "isolation-murs-par-l-interieur-quelle-technique",
        "image": "/img/og/ravalement-facade-obligatoire-paris.jpg",
        "answer": """<p>Oui : à Paris, le <strong>ravalement de façade</strong> est obligatoire au moins une fois tous les dix ans, en application des articles L126-2 et L126-3 du code de la construction et de l'habitation et d'un arrêté municipal. Si l'immeuble est en mauvais état, la Ville peut adresser une injonction, puis faire réaliser les travaux d'office aux frais des propriétaires. En copropriété, c'est l'assemblée générale qui vote le ravalement, et un ravalement important peut imposer d'isoler la façade.</p>""",
        "body": """<p>Dans un immeuble haussmannien comme dans un bâtiment des années 1970, le <strong>ravalement de façade obligatoire à Paris</strong> finit toujours par arriver à l'ordre du jour de l'assemblée générale. Pour un copropriétaire, un acheteur ou un vendeur, mieux vaut savoir d'où vient cette obligation, ce que la Ville peut imposer et ce que le chantier change pour son propre appartement. Nous avons repris la fiche {{lien:Service-Public ravalement fréquence|« Ravalement de façade : à quelle fréquence ? »}} de Service-Public (vérifiée le 15 mars 2024), la page {{lien:Paris rénover immeuble|« Rénover son logement ou son immeuble »}} de la Ville de Paris (mise à jour le 18 août 2026) et la fiche {{lien:Service-Public ravalement|Service-Public sur les autorisations}} (vérifiée le 11 décembre 2026), toutes consultées le 16 décembre 2026.</p>

<h2>D'où vient l'obligation de ravalement à Paris ?</h2>
<p>Le principe figure dans le code de la construction et de l'habitation (articles L126-1 à L126-6). Selon Service-Public, dans les communes concernées par un arrêté préfectoral, les propriétaires, ou le syndicat des copropriétaires, doivent refaire les façades <strong>au moins tous les dix ans</strong>. La fiche cite Paris parmi ces communes ; ailleurs, sans arrêté, il n'y a pas d'obligation périodique, et c'est le service urbanisme de la mairie qui renseigne.</p>
<p>La Ville de Paris rappelle de son côté les articles L126-2 et L126-3 et un arrêté municipal du 27 octobre 2000 sur le ravalement obligatoire.</p>

<h2>Comment la Ville de Paris contrôle les façades</h2>
<p>La page de la Ville décrit une procédure en plusieurs étapes :</p>
<ol>
<li>des agents assermentés inspectent les façades ; si un immeuble a besoin de travaux, le propriétaire ou la copropriété reçoit un courrier l'invitant à les faire rapidement ;</li>
<li>un contrôle a lieu un an plus tard ; si rien n'a été fait, un <strong>arrêté d'injonction</strong> donne six mois pour commencer les travaux ;</li>
<li>sans suite, un <strong>arrêté de sommation</strong> donne douze mois pour les terminer ;</li>
<li>au-delà, des poursuites peuvent être engagées : la Ville indique une amende pouvant atteindre 3 750 € (7 500 € en cas de récidive) et la possibilité de faire réaliser les travaux d'office, aux frais des propriétaires.</li>
</ol>
<p>Après une injonction, la copropriété dispose d'un mois pour demander un délai supplémentaire, avec un formulaire et des justificatifs : la Ville précise qu'une demande incomplète n'est pas étudiée.</p>

<h2>En copropriété : qui décide et qui paie ?</h2>
<p>Le ravalement porte sur les parties communes : c'est donc l'assemblée générale qui le vote, sur la base des devis présentés par le syndic. Selon l'{{lien:ANIL travaux et majorités|ANIL}}, les travaux d'entretien de l'immeuble et ceux rendus obligatoires par la loi ou un arrêté se votent à la majorité de l'article 24 de la loi du 10 juillet 1965 ; des travaux d'économie d'énergie qui vont au-delà de l'entretien, comme une isolation, relèvent de l'article 25.</p>
<p>Les frais sont répartis entre copropriétaires selon leurs tantièmes, rappelle Service-Public. C'est là que le <a href="/journal/fonds-de-travaux-copropriete-comment-ca-marche.html">fonds de travaux de la copropriété</a> et le plan pluriannuel de travaux prennent tout leur sens : un ravalement prévu de longue date pèse moins lourd qu'un appel de fonds imposé par une injonction. Un éco-PTZ collectif peut aussi financer certains travaux de rénovation énergétique : voir notre article sur l'<a href="/journal/eco-ptz-conditions-travaux-finances.html">éco-PTZ</a>.</p>

<h2>Déclaration préalable : obligatoire à Paris</h2>
<p>Partout en France, un ravalement à l'identique peut être dispensé de formalité, sauf en secteur protégé ou si la commune a décidé de soumettre les ravalements à autorisation (Service-Public). La page « {{lien:Paris autorisations urbanisme|Les permis de construire, les déclarations préalables}} » de la Ville de Paris (mise à jour le 10 septembre 2026) range le ravalement parmi les travaux qui modifient l'aspect extérieur et demandent une <strong>déclaration préalable</strong>, avec une fiche ravalement à joindre au dossier. L'échafaudage sur le trottoir demande, lui, une autorisation d'occupation de la voie publique. Pour la procédure en détail, lisez notre article sur la <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable de travaux</a>.</p>

<h2>Ravalement important : l'isolation peut devenir obligatoire</h2>
<p>Selon la fiche de {{lien:Justice.fr isolation ravalement|Justice.fr / Service-Public}} (mise à jour le 29 juillet 2025), lorsqu'un ravalement touche au moins 50 % d'une paroi hors ouvertures (réfection de l'enduit, remplacement ou ajout d'un parement), il faut en principe isoler cette paroi si elle donne sur l'extérieur, appartient à un local chauffé et se compose majoritairement de terre cuite, béton, ciment ou métal (article L173-1 et articles R173-1 à R173-7 du code de la construction).</p>
<p>Il existe de nombreuses exceptions : risque pour le bâti, règles d'urbanisme ou de protection du patrimoine, atteinte à l'aspect de la façade, ou disproportion manifeste entre avantages et inconvénients (par exemple des modénatures à reconstituer à l'identique, ou un temps de retour sur investissement supérieur à dix ans après aides). Sur une façade parisienne en pierre de taille ornée, l'isolation par l'extérieur est donc souvent écartée ; l'isolation se fait alors, le cas échéant, côté intérieur, logement par logement : notre guide <a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">isolation des murs par l'intérieur</a> compare les techniques.</p>

<h2>Ce que le ravalement change pour votre appartement</h2>
<ul>
<li><strong>Vous achetez ?</strong> Demandez les derniers procès-verbaux d'AG et le plan pluriannuel : un ravalement voté ou une injonction en cours se répercutera sur vos charges. Voir aussi les <a href="/journal/diagnostics-obligatoires-vente-appartement.html">documents à fournir pour vendre un appartement</a>.</li>
<li><strong>Vous vendez ?</strong> Un ravalement récent est un argument ; un ravalement à venir doit être signalé et se négocie.</li>
<li><strong>Vous rénovez ?</strong> Calez vos propres travaux sur le calendrier de l'immeuble : changer ses fenêtres juste avant l'échafaudage, ou refaire ses peintures intérieures pendant que la façade est bâchée, n'a pas toujours de sens. Les fenêtres touchent à l'aspect extérieur : lisez <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></li>
</ul>
<p>Pour l'accompagnement d'un projet collectif, la Ville de Paris oriente vers le dispositif Éco-rénovons Paris+ et la plateforme CoachCopro de l'Agence parisienne du climat ; pour une question juridique, l'{{lien:ANIL|ADIL}} renseigne gratuitement. Et si vous voulez profiter du chantier de l'immeuble pour rénover votre appartement, l'atelier organise vos travaux intérieurs autour de ce calendrier : décrivez votre projet de <a href="/renovation-appartement-paris.html">rénovation</a> dans une <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Le ravalement est-il obligatoire tous les 10 ans à Paris ?",
             "<p>Oui. Selon Service-Public et la Ville de Paris, les façades doivent être remises en bon état au moins tous les dix ans à Paris, en application des articles L126-2 et L126-3 du code de la construction et de l'habitation. La Ville contrôle les façades et peut adresser une injonction aux propriétaires.</p>"),
            ("Que se passe-t-il si la copropriété ne fait pas le ravalement ?",
             "<p>Après un courrier puis un contrôle, la Ville peut prendre un arrêté d'injonction (six mois pour commencer), puis de sommation (douze mois pour finir). Ensuite, elle peut engager des poursuites, avec une amende pouvant atteindre 3 750 € selon Service-Public, et faire réaliser les travaux d'office aux frais des propriétaires.</p>"),
            ("Quelle majorité pour voter un ravalement en copropriété ?",
             "<p>Selon l'ANIL, les travaux d'entretien et ceux rendus obligatoires par la loi ou un arrêté se votent à la majorité de l'article 24 de la loi du 10 juillet 1965. Des travaux d'isolation qui vont au-delà de l'entretien relèvent de l'article 25.</p>"),
            ("Faut-il une déclaration préalable pour un ravalement à Paris ?",
             "<p>Oui : la Ville de Paris classe le ravalement parmi les travaux qui modifient l'aspect extérieur et demandent une déclaration préalable, avec une fiche ravalement à joindre. L'échafaudage sur la voie publique demande une autorisation séparée.</p>"),
            ("Faut-il isoler la façade lors d'un ravalement ?",
             "<p>En principe oui, si le ravalement touche au moins la moitié d'une paroi et que celle-ci est en terre cuite, béton, ciment ou métal. Mais les exceptions sont nombreuses (patrimoine, aspect de la façade, disproportion technique ou économique), si bien que beaucoup de façades parisiennes anciennes en sont dispensées.</p>"),
        ],
        "sources": [
            ("Service-Public — Ravalement de façade d'un immeuble : à quelle fréquence doit-il être réalisé ? (vérifié le 15 mars 2024)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F640"),
            ("Ville de Paris — Rénover son logement ou son immeuble (mise à jour le 18 août 2026)", "https://www.paris.fr/pages/renover-son-logement-ou-son-immeuble-121"),
            ("Ville de Paris — Les permis de construire, les déclarations préalables (mise à jour le 10 septembre 2026)", "https://www.paris.fr/pages/permis-de-construire-declaration-de-travaux-40"),
            ("Justice.fr / Service-Public — Obligation d'isolation lors de ravalements ou de réfections de toiture (mise à jour le 29 juillet 2025)", "https://www.justice.fr/fiche/obligation-isolation-batiments-ravalements-refections-toiture"),
            ("ANIL — Travaux en copropriété : à quelle majorité les voter ? (consulté le 16 décembre 2026)", "https://www.anil.org/votre-besoin/gerer-un-bien/copropriete/travaux-et-majorites/"),
        ],
    },
    {
        "slug": "rideaux-isolants-efficaces-contre-le-froid",
        "title": "Rideaux isolants : sont-ils efficaces contre le froid ?",
        "h1": "Rideaux isolants : sont-ils efficaces contre le froid, et comment bien les choisir ?",
        "description": "Rideaux isolants : ce qu'ils apportent vraiment contre le froid selon l'ADEME, comment les choisir et les poser sans couvrir les radiateurs, et leurs limites.",
        "date": "2026-12-15",
        "category": "Décoration",
        "read": 5,
        "guide": "fenetres-pvc-bois-aluminium-ou-mixte",
        "image": "/img/og/rideaux-isolants-efficaces-contre-le-froid.jpg",
        "answer": """<p>Oui, des <strong>rideaux isolants</strong> aident contre le froid, à condition de les tirer tous les soirs et de les poser au plus près de la fenêtre : l'ADEME conseille des rideaux épais « de type isolant thermique » devant toutes les fenêtres, avec les volets fermés la nuit. Ils ne doivent jamais couvrir un radiateur, et ils ne remplacent pas des joints en bon état ni une fenêtre performante : c'est un complément de confort, pas une isolation.</p>""",
        "body": """<p>En décembre, dans un appartement parisien aux grandes fenêtres anciennes, on sent vite l'air froid descendre le long des vitres. Avant d'envisager des travaux, beaucoup se demandent si des <strong>rideaux isolants</strong> suffisent à gagner en confort. Nous avons repris les conseils de l'ADEME ({{lien:ADEME bons gestes chauffage|« Les bons gestes pour un chauffage plus économique »}}, publié le 12 décembre 2025), la page {{lien:France Rénov' bons gestes chauffage|« Les bons gestes en matière de chauffage »}} de France Rénov' et le guide {{lien:Écologie guide hiver tout confort|« Un hiver tout confort »}} du ministère de la Transition écologique (édition de décembre 2021), consultés le 15 décembre 2026. Voici ce qu'ils disent, et comment nous l'appliquons en décoration.</p>

<h2>Ce que disent l'ADEME et le ministère</h2>
<p>Les recommandations officielles vont toutes dans le même sens :</p>
<ul>
<li><strong>Des rideaux épais devant toutes les fenêtres</strong> : l'ADEME parle de rideaux « de type isolant thermique ».</li>
<li><strong>Volets fermés et rideaux tirés tous les soirs</strong> : le geste compte autant que le tissu.</li>
<li><strong>Le moins d'espace possible entre la fenêtre et le rideau</strong> : c'est la précision du guide du ministère.</li>
<li><strong>Jamais de rideau devant un radiateur</strong> : l'ADEME rappelle que meubles, linge ou rideaux devant un radiateur bloquent la diffusion de la chaleur.</li>
</ul>
<p>Le même guide indique que des volets fermés réduisent « jusqu'à 60 % » les déperditions de chaleur par les fenêtres. Ce chiffre concerne les volets, pas les rideaux : aucune des sources consultées ne chiffre le gain d'un rideau seul, et nous ne l'inventerons pas.</p>

<h2>Comment un rideau limite la sensation de froid</h2>
<p>Le principe est simple : un tissu épais, tiré le soir, crée une couche d'air plus calme entre la vitre froide et la pièce. On sent moins la paroi froide et les petits courants d'air autour d'une fenêtre peu étanche. L'ADEME rappelle d'ailleurs que le ressenti peut être bien inférieur à la température affichée par le thermostat à cause de l'humidité, des courants d'air ou des murs froids.</p>
<p>Le rideau agit donc surtout sur le confort, la nuit. Il n'empêche pas l'air de passer par des joints usés ou un coffre de volet roulant mal isolé.</p>

<h2>Bien choisir ses rideaux isolants</h2>
<p>Côté décoration, quelques critères font la différence :</p>
<ul>
<li><strong>L'épaisseur et la doublure</strong> : un tissu lourd ou doublé (souvent vendu comme « thermique » ou « isolant ») plutôt qu'un voilage léger. Lisez la fiche du fabricant : la mention commerciale ne dit pas tout.</li>
<li><strong>La largeur</strong> : prévoyez des rideaux qui débordent de chaque côté de la fenêtre, pour couvrir aussi l'encadrement.</li>
<li><strong>La hauteur</strong> : sur une porte-fenêtre sans radiateur, un rideau qui effleure le sol limite l'air froid au ras du parquet.</li>
<li><strong>La couleur</strong> : dans un séjour parisien souvent peu lumineux, une teinte claire côté pièce garde la clarté quand les rideaux sont ouverts ; vous pouvez superposer un voilage pour la journée.</li>
<li><strong>L'entretien</strong> : un rideau lourd se lave moins facilement ; vérifiez s'il passe en machine.</li>
</ul>

<h2>La pose : au plus près de la fenêtre, sans couvrir le radiateur</h2>
<p>Dans beaucoup d'immeubles anciens, le radiateur est placé sous la fenêtre. Dans ce cas, choisissez une longueur qui s'arrête au niveau de l'appui de fenêtre, ou posez le rideau dans l'embrasure, au plus près du vitrage : la chaleur du radiateur doit rester du côté de la pièce. Une tringle ou un rail fixé près du mur, avec des rideaux qui retombent contre lui, laisse moins d'espace pour que l'air circule.</p>
<p>Le ministère suggère aussi le rideau épais pour s'isoler d'une cage d'escalier ou d'une entrée froide. Le jour, à l'inverse, ouvrez grand rideaux et volets quand il fait soleil, surtout au sud et à l'ouest, pour profiter des apports gratuits.</p>

<h2>Les gestes qui comptent autant que les rideaux</h2>
<ul>
<li><strong>Les joints</strong> : l'ADEME conseille de vérifier l'étanchéité des fenêtres et des portes, et de remplacer les joints si besoin ; le guide du ministère conseille aussi des bas de porte.</li>
<li><strong>Les coffres de volets roulants</strong> : ils s'isolent avec de la laine de roche, une mousse dite « massique » ou des kits dédiés.</li>
<li><strong>La température</strong> : l'ADEME recommande 19 °C dans les pièces de vie occupées et 17 °C dans les chambres la nuit ; France Rénov' indique qu'un degré de moins peut représenter 7 % d'économie d'énergie.</li>
<li><strong>L'aération</strong> : même en hiver, ouvrez 5 minutes le matin et 5 minutes le soir, radiateurs coupés. Un logement qui manque de renouvellement d'air devient humide : notre guide <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC</a> fait le point.</li>
</ul>

<h2>Quand faut-il aller plus loin ?</h2>
<p>Si, rideaux tirés et joints refaits, la pièce reste froide, le problème vient sans doute des menuiseries ou des murs. Notre guide <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois, alu ou mixte</a> compare les options, et celui sur l'<a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">isolation des murs par l'intérieur</a> détaille les techniques. En copropriété, changer des fenêtres touche à l'aspect extérieur de l'immeuble : lisez avant notre article <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></p>
<p>Vous voulez rendre une pièce plus chaleureuse, dans tous les sens du terme ? L'atelier conçoit des projets de <a href="/design-interieur-paris.html">design d'intérieur</a> qui associent textiles, éclairage et petits travaux. Décrivez votre pièce via la <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Les rideaux thermiques remplacent-ils le double vitrage ?",
             "<p>Non. L'ADEME les présente comme un geste de confort, à côté des volets fermés la nuit et de joints en bon état. Ils limitent la sensation de paroi froide le soir, mais n'isolent pas la fenêtre en permanence. Si une pièce reste froide, ce sont les menuiseries qu'il faut examiner.</p>"),
            ("Peut-on mettre un rideau devant un radiateur ?",
             "<p>Non. L'ADEME et le ministère de la Transition écologique déconseillent de placer meubles, linge ou rideaux devant les radiateurs, car cela bloque la diffusion de la chaleur. Sous une fenêtre, arrêtez le rideau à l'appui ou posez-le dans l'embrasure.</p>"),
            ("Faut-il fermer les rideaux en journée en hiver ?",
             "<p>Pas quand il fait soleil : le guide du ministère conseille d'ouvrir grand volets et rideaux les jours ensoleillés, surtout au sud et à l'ouest, puis de les fermer quand le soir tombe.</p>"),
            ("Quelle température viser dans un appartement en hiver ?",
             "<p>L'ADEME recommande 19 °C dans les pièces de vie quand elles sont occupées, 16 à 17 °C quand elles sont inoccupées, 17 °C dans les chambres la nuit et 22 °C dans la salle de bains quand on l'utilise.</p>"),
        ],
        "sources": [
            ("ADEME — Les bons gestes pour un chauffage plus économique (publié le 12 décembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/chauffer/bons-gestes-chauffage-plus-economique"),
            ("France Rénov' — Les bons gestes en matière de chauffage (consulté le 15 décembre 2026)", "https://france-renov.gouv.fr/bons-gestes-energetiques/chauffage"),
            ("Ministère de la Transition écologique — Un hiver tout confort (édition de décembre 2021)", "https://www.ecologie.gouv.fr/sites/default/files/documents/guide-hiver-tout-confort.pdf"),
        ],
    },
    {
        "slug": "desencombrer-avant-de-vendre-que-faire-des-meubles",
        "title": "Désencombrer avant de vendre : que faire des meubles ?",
        "h1": "Désencombrer avant de vendre : que faire des meubles et objets en trop à Paris ?",
        "description": "Désencombrer avant de vendre son appartement à Paris : méthode de tri, et où donner, faire reprendre ou déposer les meubles (ressourceries, encombrants).",
        "date": "2026-12-14",
        "category": "Home staging",
        "read": 5,
        "guide": None,
        "image": "/img/og/desencombrer-avant-de-vendre-que-faire-des-meubles.jpg",
        "answer": """<p>Pour <strong>désencombrer avant de vendre</strong>, triez pièce par pièce en quatre piles (garder pour les visites, donner ou vendre, réparer, jeter), puis ne gardez que les meubles qui montrent l'usage de chaque pièce. À Paris, les meubles en bon état peuvent partir en ressourcerie ou recyclerie ; les autres en déchèterie ou via l'enlèvement gratuit des encombrants sur rendez-vous auprès de la Ville. Les déposer sur le trottoir sans rendez-vous est interdit et puni d'une amende.</p>""",
        "body": """<p>Avant les photos et les premières visites, le premier geste de home staging ne coûte presque rien : <strong>désencombrer avant de vendre</strong>. Une pièce dégagée paraît plus grande et laisse l'acheteur s'y projeter. Reste une question très concrète, surtout dans un appartement parisien sans cave ni voiture : que faire des meubles et des cartons qui sortent ? Nous avons repris la méthode de l'ADEME ({{lien:ADEME gagner de la place|« Comment gagner de la place chez soi ? »}}, publiée le 27 novembre 2025) et les pages de la Ville de Paris sur les {{lien:Paris meubles usagés|meubles usagés}} (mise à jour du 25 août 2026), les {{lien:Paris déchèteries|déchèteries}} (30 octobre 2026) et les {{lien:Paris encombrants|encombrants}} (19 mars 2024), consultées le 14 décembre 2026. Les conditions pratiques peuvent changer : vérifiez-les sur ces pages au moment de vous organiser.</p>

<h2>Pourquoi désencombrer avant les photos et les visites</h2>
<p>L'annonce se joue sur les photos : un séjour chargé de meubles, de bibelots et de piles de papiers paraît plus petit qu'il n'est et détourne l'œil des volumes, de la lumière, des moulures ou du parquet. Désencombrer, c'est aussi préparer le déménagement : ce qui part maintenant n'aura pas à être emballé ensuite.</p>
<p>Le désencombrement reste une mise en valeur honnête : on dégage, on nettoie, on répare, sans masquer un défaut. Nous détaillons la limite dans notre article <a href="/journal/home-staging-vices-caches-que-peut-on-rafraichir.html">home staging et vices cachés</a>.</p>

<h2>Une méthode de tri en quelques séances</h2>
<p>L'ADEME propose une méthode simple, que nous adaptons à la vente :</p>
<ul>
<li><strong>Trier pièce par pièce ou par catégorie</strong>, en plusieurs séances sur quelques semaines, avec un objectif par séance plutôt qu'un grand week-end épuisant.</li>
<li><strong>Préparer des contenants étiquetés</strong> : « à donner », « à vendre », « à réparer », « à recycler », plus un carton « à traiter » pour ce qui demande réflexion.</li>
<li><strong>Se poser quelques questions</strong> pour chaque objet : est-ce que je l'utilise, est-ce que je l'aime, a-t-il une valeur sentimentale ou financière ? Face au « au cas où », l'ADEME suggère de se demander « au cas où quoi ? ».</li>
<li><strong>Ne jamais trier les affaires de quelqu'un d'autre sans son accord</strong> : c'est la règle d'or rappelée par l'ADEME, utile quand on vend un logement familial.</li>
</ul>
<p>Pour la vente, ajoutez une cinquième pile : <strong>« à garder pour les visites »</strong>. Ce sont les meubles qui expliquent l'usage de chaque pièce : un lit fait dans la chambre, une table et des chaises dans la pièce à vivre, un bureau si un coin peut servir d'espace de travail.</p>

<h2>Ce qu'il faut garder pour les visites</h2>
<p>Un appartement vide n'est pas toujours idéal : sans repères, il est difficile d'estimer si un lit double ou une table pour quatre tiennent dans la pièce. Visez plutôt une pièce « habitée mais dégagée » :</p>
<ul>
<li>un meuble principal par fonction (dormir, manger, s'asseoir, ranger) ;</li>
<li>des passages libres et des fenêtres dégagées pour laisser entrer la lumière ;</li>
<li>des plans de travail, rebords et étagères presque vides ;</li>
<li>des objets personnels (photos de famille, collections, documents) rangés hors de vue ;</li>
<li>des placards à moitié pleins : les acheteurs les ouvrent pour juger le rangement.</li>
</ul>
<p>Pour la séance photo, notre article <a href="/journal/annonce-immobiliere-mentions-obligatoires-photos.html">annonce immobilière : mentions obligatoires et photos</a> donne la liste des points à soigner.</p>

<h2>Donner ou vendre : les meubles en bon état</h2>
<p>Ce qui est en bon état mérite une seconde vie, et l'ADEME rappelle que vendre redonne de la valeur aux objets tout en rapportant un peu d'argent. Plusieurs solutions existent :</p>
<ul>
<li><strong>Ressourceries et recycleries</strong> : la Ville de Paris publie leur carte et conseille de les contacter avant de venir, car certaines ont peu de place de stockage.</li>
<li><strong>Espaces de réemploi en déchèterie</strong> : selon la Ville, les déchèteries de la porte de Pantin et Hyacinthe Vincent disposent d'un espace où une ressourcerie récupère les meubles en bon état.</li>
<li><strong>Dons à des associations et vente entre particuliers</strong> : la carte « bonnes adresses » de l'ADEME recense aussi des lieux pour donner, vendre, échanger ou faire réparer.</li>
</ul>
<p>Commencez tôt : un meuble se vend ou se donne rarement en quelques jours.</p>

<h2>Jeter : déchèteries et encombrants à Paris</h2>
<p>Pour le reste, la Ville de Paris propose des services gratuits :</p>
<ul>
<li><strong>Les déchèteries</strong> : la page de la Ville en liste douze dans Paris, dont trois mini-déchèteries réservées aux usagers à pied. Elles acceptent notamment meubles, matelas, objets encombrants, cartons et équipements électriques ; elles refusent entre autres gravats, verre, textiles et déchets contenant de l'amiante. Les meubles y partent dans une benne dédiée, collectée par l'éco-organisme Ecomaison.</li>
<li><strong>L'enlèvement des encombrants au pied de l'immeuble</strong> : gratuit, sur rendez-vous pris via le téléservice de la Ville ou par téléphone. La page de la Ville (mise à jour le 19 mars 2024) indique une limite de 3 m³ par demande.</li>
<li><strong>Le gros électroménager</strong> : la Ville indique qu'Ecosystem le collecte gratuitement à domicile, sur rendez-vous. Le mobilier électrique ou électronique ne va pas dans la filière meubles, mais avec les équipements électriques.</li>
<li><strong>Le Trimobile</strong> : un point de collecte mobile et gratuit pour les petits encombrants, présent sur différents sites selon un calendrier par arrondissement ({{lien:Paris Trimobile|voir la page de la Ville}}).</li>
</ul>
<p>Attention : déposer un meuble sur le trottoir sans rendez-vous est un dépôt sauvage, interdit. La Ville rappelle qu'il est puni d'une amende de 135 € à 750 €.</p>

<h2>Après le tri : rafraîchir ce qui reste</h2>
<p>Une fois la pièce dégagée, les petits défauts se voient davantage : murs marqués, joints ternis, luminaires dépareillés. C'est le bon moment pour un rafraîchissement ciblé : peinture (notre guide <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">finition peinture</a> aide à choisir), éclairage, petites réparations. Pensez aussi aux <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre</a>, à commander en parallèle.</p>
<p>Vous vendez un appartement à Paris et manquez de temps pour le préparer ? Notre offre de <a href="/home-staging-paris.html">home staging</a> couvre la mise en scène, les petits travaux et les photos. Décrivez votre bien via la <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Faut-il vider complètement un appartement avant de le vendre ?",
             "<p>Pas forcément. Un logement vide aide moins l'acheteur à se représenter les dimensions. Mieux vaut garder un meuble principal par fonction (lit, table, canapé, rangement) et retirer le reste, en particulier les objets personnels.</p>"),
            ("L'enlèvement des encombrants est-il gratuit à Paris ?",
             "<p>Oui, selon la Ville de Paris : l'enlèvement au pied de l'immeuble est gratuit, sur rendez-vous pris en ligne ou par téléphone. La page de la Ville indique une limite de 3 m³ par demande ; vérifiez les conditions au moment de la réservation.</p>"),
            ("Peut-on laisser un meuble sur le trottoir pour qu'il soit récupéré ?",
             "<p>Non. Sans rendez-vous, c'est un dépôt sauvage, interdit et puni d'une amende de 135 € à 750 € selon la Ville de Paris. Prenez rendez-vous pour l'enlèvement des encombrants ou passez par une déchèterie ou une ressourcerie.</p>"),
            ("Où donner des meubles en bon état à Paris ?",
             "<p>Aux ressourceries et recycleries (carte sur paris.fr, à contacter avant de venir), à l'espace de réemploi des déchèteries de la porte de Pantin et Hyacinthe Vincent, ou à des associations. La carte « bonnes adresses » de l'ADEME recense aussi des lieux de don et d'échange.</p>"),
        ],
        "sources": [
            ("ADEME — Comment gagner de la place chez soi ? (publié le 27 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/meubler-equiper/gagner-place-chez-soi"),
            ("Ville de Paris — Donner une seconde vie à nos meubles usagés (mise à jour du 25 août 2026)", "https://www.paris.fr/pages/donner-une-seconde-vie-a-nos-meubles-usages-paris-engagee-pour-faciliter-le-tri-et-le-reemploi-36096"),
            ("Ville de Paris — Les déchèteries parisiennes (mise à jour du 30 octobre 2026)", "https://www.paris.fr/pages/huit-decheteries-parisiennes-recyclent-vos-encombrants-17799"),
            ("Ville de Paris — Les encombrants (mise à jour du 19 mars 2024)", "https://www.paris.fr/pages/les-encombrants-un-service-public-hors-norme-17519"),
        ],
    },
    {
        "slug": "location-meublee-liste-meubles-obligatoires",
        "title": "Location meublée : la liste des meubles obligatoires",
        "h1": "Location meublée : la liste des meubles obligatoires et comment bien équiper le logement",
        "description": "Location meublée : la liste des meubles obligatoires fixée par décret, l'inventaire à joindre au bail et le risque de requalification en location vide.",
        "date": "2026-12-13",
        "category": "Vendre / louer",
        "read": 5,
        "guide": None,
        "image": "/img/og/location-meublee-liste-meubles-obligatoires.jpg",
        "answer": """<p>Pour une <strong>location meublée</strong> louée en résidence principale, un décret de 2015 fixe la liste des meubles obligatoires : literie avec couette ou couverture, volets ou rideaux dans les chambres, plaques de cuisson, four ou micro-ondes, réfrigérateur avec congélateur (ou compartiment à -6 °C au plus), vaisselle, ustensiles de cuisine, table et sièges, étagères de rangement, luminaires et matériel d'entretien adapté. Un inventaire et un état détaillé du mobilier sont annexés au bail. S'il manque des éléments, le juge peut requalifier le bail en location vide.</p>""",
        "body": """<p>Vous mettez en location un studio ou un deux-pièces à Paris et hésitez entre location vide et <strong>location meublée</strong> ? Le meublé obéit à des règles propres (durée du bail, dépôt de garantie) qui ne s'appliquent que si le logement est réellement équipé. Nous avons repris la fiche Service-public {{lien:Service-Public logement meublé|« Bail d'habitation : qu'est-ce qu'un logement meublé ? »}} (vérifiée le 6 mars 2026), l'{{lien:ANIL liste mobilier meublé|analyse juridique de l'ANIL sur le décret du 31 juillet 2015}} et sa page {{lien:ANIL équipements meublé|« Logement meublé : quels équipements mettre à disposition du locataire ? »}} (à jour au 20 février 2024). Cet article résume le principe ; les cas particuliers se lisent dans ces pages.</p>

<h2>Ce que dit la loi : de quoi « vivre convenablement »</h2>
<p>La loi du 6 juillet 1989 (article 25-4) définit le logement meublé loué en résidence principale comme un logement décent, équipé d'un mobilier en nombre et en qualité suffisants pour permettre au locataire d'y dormir, manger et vivre convenablement au regard des exigences de la vie courante. Le décret n° 2015-981 du 31 juillet 2015, entré en vigueur le 1<sup>er</sup> septembre 2015, a traduit cette formule en une liste minimale. Service-public précise qu'elle vaut aussi pour le bail mobilité.</p>
<p>La location saisonnière d'un meublé de tourisme suit d'autres règles : cet article ne concerne que le logement loué comme résidence principale du locataire.</p>

<h2>La liste des meubles obligatoires</h2>
<p>Le logement doit comporter au minimum :</p>
<ul>
<li><strong>literie</strong> comprenant couette ou couverture ;</li>
<li><strong>dispositif d'occultation des fenêtres</strong> (volets ou rideaux) dans les pièces utilisées comme chambre ;</li>
<li><strong>plaques de cuisson</strong> ;</li>
<li><strong>four ou four à micro-ondes</strong> ;</li>
<li><strong>réfrigérateur et congélateur</strong> ou, au minimum, un réfrigérateur avec un compartiment à une température inférieure ou égale à -6 °C ;</li>
<li><strong>vaisselle</strong> nécessaire à la prise des repas ;</li>
<li><strong>ustensiles de cuisine</strong> ;</li>
<li><strong>table et sièges</strong> ;</li>
<li><strong>étagères de rangement</strong> ;</li>
<li><strong>luminaires</strong> ;</li>
<li><strong>matériel d'entretien ménager</strong> adapté au logement : Service-public cite un aspirateur pour une moquette, un balai et une serpillière pour un carrelage.</li>
</ul>
<p>L'ANIL rappelle que ces équipements n'ont pas à être neufs, mais doivent être en bon état de fonctionnement. Lave-linge, lave-vaisselle, cafetière, miroir ou linge de maison restent facultatifs.</p>

<h2>L'inventaire et l'état détaillé du mobilier</h2>
<p>Selon Service-public, un inventaire et un état détaillé du mobilier sont établis à la remise des clés et à leur restitution, signés par le bailleur et le locataire et annexés au bail, en plus de l'état des lieux. C'est ce document qui permet, au départ du locataire, de comparer l'état des meubles. L'ANIL indique qu'un meuble détérioré par le locataire doit être réparé ou remplacé par un meuble de qualité équivalente.</p>
<p>Un inventaire précis (nombre de couverts, état de chaque meuble, photos datées) évite bien des discussions sur le dépôt de garantie.</p>

<h2>Ce que le meublé change pour le bail</h2>
<p>La fiche Service-public sur les {{lien:Service-Public règles meublé|règles de la location meublée}} (vérifiée le 6 mars 2026) rappelle les principales différences avec la location vide :</p>
<ul>
<li><strong>durée du bail</strong> : un an minimum, ou neuf mois si le locataire est étudiant ;</li>
<li><strong>dépôt de garantie</strong> : deux mois de loyer hors charges au maximum.</li>
</ul>
<p>Ces règles supposent que le logement soit vraiment meublé. En cas de litige, le juge des contentieux de la protection peut <strong>requalifier le bail en location vide</strong> si la liste n'est pas respectée, préviennent Service-public et l'ANIL. Le bail suit alors les règles de la location vide.</p>

<h2>Équiper un meublé : nos conseils d'aménagement</h2>
<p>Respecter la liste est un minimum ; un meublé bien pensé se loue aussi plus facilement. Dans les petites surfaces parisiennes, quelques principes nous guident :</p>
<ul>
<li><strong>Du rangement intégré</strong> : des étagères et placards sur mesure, jusqu'au plafond, libèrent le sol mieux qu'une accumulation de meubles.</li>
<li><strong>Un vrai coin repas</strong> : table et sièges sont obligatoires ; une table extensible ou un plan snack évitent d'encombrer un séjour étroit.</li>
<li><strong>Un éclairage par zones</strong> : plafonnier, lampe de lecture, éclairage du plan de travail. Notre article <a href="/journal/ampoule-led-comment-choisir-lumens-kelvins.html">ampoule LED : comment choisir lumens, kelvins et culot</a> vous aidera à choisir.</li>
<li><strong>Des matériaux faciles à entretenir</strong> : sols et plans de travail résistants limitent l'usure entre deux locataires. Voir nos guides <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">revêtement de sol</a> et <a href="/guides/plan-de-travail-cuisine-quel-materiau-choisir.html">plan de travail de cuisine</a>.</li>
<li><strong>Des photos soignées</strong> pour l'annonce : voir <a href="/journal/annonce-immobiliere-mentions-obligatoires-photos.html">annonce immobilière : mentions obligatoires et photos</a>.</li>
</ul>
<p>Si des travaux sont nécessaires alors que le logement est déjà loué, d'autres règles s'appliquent : voir notre article <a href="/journal/travaux-logement-loue-droits-bailleur.html">travaux dans un logement loué</a>.</p>
<p>Vous préparez la mise en location d'un appartement meublé à Paris ? Nous pouvons repenser l'aménagement, rafraîchir le logement et l'équiper avec vous, dans le cadre de notre offre de <a href="/design-interieur-paris.html">design d'intérieur</a>. Décrivez votre projet via la <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Quels meubles sont obligatoires dans une location meublée ?",
             "<p>Le décret du 31 juillet 2015 en liste onze : literie avec couette ou couverture, occultation des fenêtres des chambres, plaques de cuisson, four ou micro-ondes, réfrigérateur et congélateur (ou compartiment à -6 °C au plus), vaisselle, ustensiles de cuisine, table et sièges, étagères de rangement, luminaires, matériel d'entretien ménager adapté.</p>"),
            ("Le lave-linge est-il obligatoire dans un meublé ?",
             "<p>Non. Le lave-linge, comme le lave-vaisselle ou le linge de maison, ne figure pas dans la liste du décret : l'ANIL le classe parmi les équipements facultatifs.</p>"),
            ("Que risque le bailleur si un équipement manque ?",
             "<p>En cas de litige, le juge des contentieux de la protection peut requalifier le bail meublé en bail de location vide, avec les règles de durée et de dépôt de garantie de la location vide.</p>"),
            ("L'inventaire du mobilier est-il obligatoire ?",
             "<p>Oui. Selon Service-public, un inventaire et un état détaillé du mobilier sont établis à l'entrée et à la sortie du locataire, signés par les deux parties et annexés au bail.</p>"),
        ],
        "sources": [
            ("Service-public — Bail d'habitation : qu'est-ce qu'un logement meublé ? (vérifié le 6 mars 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F34769"),
            ("Service-public — Quelles sont les règles de location que le propriétaire d'un logement meublé doit respecter ? (vérifié le 6 mars 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2315"),
            ("ANIL — Liste des éléments de mobilier d'un logement meublé (décret n° 2015-981, à jour au 6 août 2015)", "https://www.anil.org/documentation-experte/analyses-juridiques-jurisprudence/analyses-juridiques/analyses-juridiques-2015/liste-des-elements-de-mobilier-dun-logement-meuble/"),
            ("ANIL — Logement meublé : quels équipements mettre à disposition du locataire ? (à jour au 20 février 2024)", "https://anil.org/parole-expert-logement-location-meublee-quels-equipement"),
        ],
    },
    {
        "slug": "tva-reduite-travaux-10-ou-5-5",
        "title": "TVA réduite sur les travaux : 10 % ou 5,5 % ?",
        "h1": "TVA réduite sur les travaux : 10 % ou 5,5 %, et à quelles conditions ?",
        "description": "TVA réduite sur les travaux : quand appliquer 10 % ou 5,5 %, travaux exclus à 20 %, matériaux achetés soi-même et simple mention sur le devis depuis mars 2025.",
        "date": "2026-12-11",
        "category": "Aides & règles",
        "read": 5,
        "guide": "isolation-murs-par-l-interieur-quelle-technique",
        "image": "/img/og/tva-reduite-travaux-10-ou-5-5.jpg",
        "answer": """<p>La <strong>TVA réduite sur les travaux</strong> s'applique dans un logement achevé depuis plus de deux ans : 10 % pour l'amélioration, la transformation, l'aménagement et l'entretien, 5,5 % pour la rénovation énergétique qui respecte des critères techniques. Le taux normal de 20 % reste dû pour les travaux qui reviennent à produire un logement neuf, pour les équipements et matériaux que vous achetez vous-même, et, depuis le 1<sup>er</sup> mars 2025, pour les chaudières à combustibles fossiles. Depuis cette même date, une simple mention sur le devis ou la facture remplace l'ancienne attestation.</p>""",
        "body": """<p>Sur un devis de rénovation, le taux de TVA change sensiblement la somme à payer. Encore faut-il savoir lequel s'applique, et ce que l'on certifie en signant. Nous avons repris la page d'impots.gouv.fr {{lien:Impots.gouv TVA travaux logements|« Quel taux de TVA appliquer pour les travaux réalisés dans les logements ? »}} (modifiée le 14 octobre 2026), la fiche Entreprendre.Service-Public sur le {{lien:Entreprendre TVA rénovation logement|taux de TVA des travaux de rénovation}} (vérifiée le 21 février 2026) et la page du ministère de l'Économie {{lien:Economie.gouv TVA travaux|« TVA à taux réduit : pour quels travaux ? »}} (écrite le 11 décembre 2025). Cet article résume le principe : les cas particuliers se lisent dans ces pages.</p>

<h2>Les conditions communes aux deux taux réduits</h2>
<p>Deux conditions s'appliquent quel que soit le taux réduit :</p>
<ul>
<li><strong>Un logement achevé depuis plus de deux ans</strong> à la date de début des travaux ;</li>
<li><strong>Un usage d'habitation</strong>, actuel ou après les travaux, en résidence principale ou secondaire.</li>
</ul>
<p>Peu importe qui commande : propriétaire occupant ou bailleur, locataire, occupant à titre gratuit, SCI ou syndicat de copropriétaires pour les parties communes. Un bureau ou un local commercial reste en revanche au taux normal.</p>

<h2>10 % : amélioration, transformation, aménagement, entretien</h2>
<p>C'est le taux de la plupart des chantiers de rénovation intérieure : reprise des peintures et des sols, redistribution des pièces, réfection d'une cuisine ou d'une salle de bains, électricité, plomberie. Il porte sur la main-d'œuvre et sur les matériaux et équipements <strong>fournis et posés par l'entreprise</strong>.</p>
<p>Restent au taux normal, même posés par un professionnel : les équipements électroménagers et le mobilier, ainsi que certains gros équipements listés par le Code général des impôts. Depuis le 1<sup>er</sup> mars 2025, la fourniture et l'installation d'une chaudière fonctionnant au gaz ou au fioul sont aussi à 20 % en métropole ; leur entretien reste à 10 %, précise impots.gouv.fr.</p>

<h2>5,5 % : les travaux de rénovation énergétique</h2>
<p>Le taux de 5,5 % vise la pose, l'installation, l'adaptation ou l'entretien de matériaux et d'équipements d'économie d'énergie. Les pages officielles citent notamment l'isolation, les portes d'entrée et volets isolants, la ventilation, la régulation du chauffage, les pompes à chaleur, les chauffe-eau thermodynamiques et les équipements solaires. Ces matériaux doivent respecter des critères techniques et des niveaux de performance minimaux fixés par arrêté (en vigueur depuis le 1<sup>er</sup> janvier 2025) : c'est à l'entreprise de vérifier que ses produits y répondent.</p>
<p>Dans un appartement parisien, c'est typiquement le cas d'une isolation des murs par l'intérieur ou du remplacement de menuiseries. Notre guide <a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">isolation des murs par l'intérieur</a> compare les techniques, et notre guide <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois, alu ou mixte</a> les matériaux de menuiserie.</p>

<h2>Les travaux qui restent à 20 %</h2>
<p>Le taux réduit ne s'applique pas aux travaux qui reviennent à produire un immeuble neuf. Impots.gouv.fr en donne la liste, appréciée sur deux ans :</p>
<ul>
<li>une surélévation ou une addition de construction ;</li>
<li>la remise à neuf de plus de la moitié du gros œuvre (fondations, structure porteuse, façades hors ravalement) ;</li>
<li>la remise à neuf de plus des deux tiers de chaque élément de second œuvre (planchers non porteurs, huisseries extérieures, cloisons, sanitaires et plomberie, électricité, chauffage) ;</li>
<li>une augmentation de la surface de plancher de plus de 10 %.</li>
</ul>
<p>Une rénovation lourde d'appartement peut donc s'approcher de ces seuils : c'est un point à examiner avec l'entreprise dès le devis.</p>

<h2>Matériaux achetés vous-même : attention</h2>
<p>Si vous achetez vous-même le carrelage, le parquet ou les sanitaires en magasin, ils sont payés avec une TVA à 20 %. Seule la pose facturée par l'artisan peut alors bénéficier du taux réduit. C'est un élément à intégrer quand vous comparez un devis « fourniture et pose » à un devis « pose seule ». Pour bien lire et comparer ces documents, voir notre article <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">devis de travaux : que vérifier avant de signer ?</a></p>

<h2>La mention sur le devis ou la facture</h2>
<p>Depuis le 1<sup>er</sup> mars 2025, les formulaires d'attestation (normale ou simplifiée) ne sont plus demandés : le client certifie, par une <strong>mention sur le devis ou la facture</strong>, que les conditions du taux réduit sont remplies (logement de plus de deux ans, usage d'habitation, nature des travaux). Les documents sont établis en deux exemplaires : l'un est remis à l'entreprise, vous conservez l'autre jusqu'au 31 décembre de la cinquième année qui suit les travaux. Si le taux réduit a été appliqué à tort par la faute du client, celui-ci peut devoir rembourser la différence de taxe.</p>
<p>Le taux réduit se cumule avec les autres dispositifs, comme l'<a href="/journal/eco-ptz-conditions-travaux-finances.html">éco-prêt à taux zéro</a>.</p>
<p>Vous préparez des travaux dans votre appartement à Paris ? Décrivez votre projet via la <a href="/contact.html">demande de devis</a> : nous vous remettons un devis détaillé poste par poste, avec le taux de TVA appliqué à chaque ligne, pour votre <a href="/renovation-appartement-paris.html">rénovation d'appartement</a>.</p>""",
        "faq": [
            ("Quels travaux bénéficient de la TVA à 10 % ?",
             "<p>Les travaux d'amélioration, de transformation, d'aménagement et d'entretien d'un logement achevé depuis plus de deux ans, matériaux fournis et posés par l'entreprise compris. L'électroménager, le mobilier, certains gros équipements et, depuis le 1<sup>er</sup> mars 2025, les chaudières au gaz ou au fioul restent à 20 %.</p>"),
            ("Quels travaux bénéficient de la TVA à 5,5 % ?",
             "<p>Les travaux de rénovation énergétique : isolation, portes et volets isolants, ventilation, régulation, pompes à chaleur, chauffe-eau thermodynamiques ou solaires, à condition que les matériaux respectent les critères techniques fixés par arrêté.</p>"),
            ("Faut-il encore remplir une attestation de TVA ?",
             "<p>Non, depuis le 1<sup>er</sup> mars 2025. Le client certifie par une simple mention sur le devis ou la facture que les conditions du taux réduit sont remplies, et conserve son exemplaire jusqu'au 31 décembre de la cinquième année suivant les travaux.</p>"),
            ("Les matériaux achetés soi-même ont-ils une TVA réduite ?",
             "<p>Non. Les matériaux et équipements achetés directement par le particulier sont soumis au taux normal de 20 %. Seule la pose réalisée et facturée par l'entreprise peut bénéficier du taux réduit.</p>"),
        ],
        "sources": [
            ("impots.gouv.fr — Quel taux de TVA appliquer pour les travaux réalisés dans les logements ? (modifié le 14 octobre 2026)", "https://www.impots.gouv.fr/professionnel/questions/quel-taux-de-tva-appliquer-pour-les-travaux-realises-dans-les-logements"),
            ("Entreprendre.Service-Public — Taux de TVA pour les travaux de rénovation d'un logement (vérifié le 21 février 2026)", "https://entreprendre.service-public.gouv.fr/vosdroits/F23568"),
            ("Ministère de l'Économie — TVA à taux réduit : pour quels travaux ? (11 décembre 2025)", "https://www.economie.gouv.fr/particuliers/impots-et-fiscalite/gerer-mes-autres-impots-et-taxes/tva-taux-reduit-pour-quels-travaux"),
        ],
    },
    {
        "slug": "reperage-amiante-avant-travaux-obligatoire",
        "title": "Repérage amiante avant travaux : est-ce obligatoire ?",
        "h1": "Repérage amiante avant travaux : est-ce obligatoire dans un appartement ancien ?",
        "description": "Repérage amiante avant travaux : quand il est obligatoire, qui le commande, ce qu'il change pour un appartement ancien à Paris et comment préparer le chantier.",
        "date": "2026-12-10",
        "category": "Rénovation",
        "read": 5,
        "guide": "revetement-de-sol-parquet-stratifie-vinyle-carrelage",
        "image": "/img/og/reperage-amiante-avant-travaux-obligatoire.jpg",
        "answer": """<p>Oui, dès que vous confiez des travaux à un professionnel dans un bâtiment ancien : le <strong>repérage amiante avant travaux</strong> (RAT) est à la charge de celui qui commande le chantier, propriétaire compris, et son rapport doit être transmis à l'entreprise avant qu'elle intervienne. Il est réalisé par un opérateur de repérage certifié, sur le périmètre des travaux prévus. Si vous bricolez vous-même, il n'est pas imposé, mais les autorités sanitaires le conseillent fortement.</p>""",
        "body": """<p>Vous allez abattre une cloison, refaire un sol ou une salle de bains dans un appartement haussmannien ou un immeuble des années 1960 ? Avant même de comparer les devis, une question se pose : faut-il faire un <strong>repérage amiante avant travaux</strong> ? Nous avons repris les pages du ministère chargé de la santé sur {{lien:Santé.fr amiante travaux|l'amiante, les travaux et le bricolage}} (publiée le 17 février 2026) et sur {{lien:Santé.fr repérage amiante bâtiments|le repérage de l'amiante dans les bâtiments}}, ainsi que le {{lien:INRS repérage amiante avant travaux|focus juridique de l'INRS}} (mis à jour le 27 octobre 2026). Cet article résume le principe ; le détail se lit dans ces pages officielles.</p>

<h2>Pourquoi l'amiante concerne encore les logements parisiens</h2>
<p>L'amiante est interdit en France depuis le 1<sup>er</sup> janvier 1997, mais il reste présent dans de nombreux bâtiments plus anciens. Tant qu'il n'est pas touché, un matériau en bon état libère peu de fibres ; c'est au moment des travaux (perçage, ponçage, découpe, démolition) que le risque apparaît, pour les ouvriers comme pour les occupants et les voisins. Santé.fr cite par exemple des matériaux cachés, invisibles lors d'un simple coup d'œil : dans une cloison ou sous un revêtement de sol, comme d'anciennes dalles vinyle. À Paris, où l'essentiel du parc de logements date d'avant 1997, la question se pose sur presque tous les chantiers de rénovation.</p>

<h2>Le repérage avant travaux : qui doit le faire ?</h2>
<p>Le Code du travail fait peser l'obligation sur le <strong>donneur d'ordres, le maître d'ouvrage ou le propriétaire</strong>, rappelle l'INRS. Santé.fr le formule simplement : en amont de l'intervention de professionnels dans un immeuble bâti, le commanditaire des travaux doit faire réaliser un repérage avant travaux. Si vous faites intervenir un artisan dans votre appartement, c'est donc à vous de le commander.</p>
<ul>
<li><strong>Bâtiments concernés</strong> : Santé.fr vise les bâtiments construits avant le 1<sup>er</sup> janvier 1997 ; l'INRS invite à une vigilance particulière pour les immeubles dont le permis de construire a été délivré avant le 1<sup>er</sup> juillet 1997, date retenue par les autres repérages réglementaires.</li>
<li><strong>Travaux concernés</strong> : tout type de travaux confiés à un professionnel mandaté, pas seulement la démolition.</li>
<li><strong>Qui le réalise</strong> : un opérateur de repérage certifié, indépendant des entreprises qui feront les travaux. La liste des diagnostiqueurs certifiés est consultable dans l'{{lien:Annuaire diagnostiqueurs|annuaire officiel}}.</li>
</ul>

<h2>Ce que le repérage change pour votre chantier</h2>
<p>Le RAT porte sur le <strong>périmètre des travaux programmés</strong> et examine une liste de matériaux plus large que les repérages classiques, qui se limitent souvent à ce qui est visible. Son rapport (ou un pré-rapport) est joint aux documents remis aux entreprises consultées : celles-ci en ont besoin pour chiffrer et organiser le chantier. Le commanditaire qui ne le transmet pas à l'entreprise s'expose à une amende.</p>
<p>Selon le résultat :</p>
<ul>
<li><strong>Pas d'amiante dans le périmètre</strong> : le chantier suit son cours normal.</li>
<li><strong>Amiante présent, travaux qui l'enlèvent ou l'encapsulent</strong> : l'intervention doit être confiée à une entreprise certifiée pour le retrait et le confinement de l'amiante. Santé.fr renvoie aux listes publiées par les organismes certificateurs (AFNOR, GLOBAL, Qualibat).</li>
<li><strong>Amiante présent, travaux qui le touchent sans l'enlever</strong> (percer, fixer, réparer) : il est souhaitable de faire appel à une entreprise dont le personnel est formé à ces interventions et qui dispose d'un mode opératoire adapté.</li>
</ul>

<h2>Les cas où le repérage n'est pas exigé</h2>
<p>L'INRS liste quatre dispenses prévues par le Code du travail : l'urgence liée à un sinistre présentant un risque grave pour la sécurité, la salubrité publique ou l'environnement ; l'urgence liée à un sinistre présentant un risque grave pour les personnes ou les biens ; un risque jugé excessif pour l'opérateur de repérage ; certaines petites réparations ou maintenances à faible empoussièrement. Dans ces situations, les protections s'appliquent comme si la présence d'amiante était avérée. Une rénovation de cuisine ou de salle de bains programmée n'entre en principe pas dans ces cas.</p>

<h2>Et si vous faites les travaux vous-même ?</h2>
<p>Pour le particulier qui bricole chez lui, le repérage n'est pas imposé, mais Santé.fr le conseille fortement et déconseille fortement toute intervention sur un matériau amianté. Le particulier reste responsable des conséquences pour lui-même et son voisinage. Si vous intervenez malgré tout, la page recommande notamment combinaison et gants jetables, masque FFP3, matériau humidifié, outils manuels plutôt qu'électriques et nettoyage à l'humide ; les déchets amiantés sont des déchets dangereux, à emballer et déposer dans une installation qui les accepte.</p>

<h2>Préparer votre projet : nos conseils</h2>
<ul>
<li><strong>Rassemblez d'abord ce que vous avez</strong> : l'état amiante remis lors de votre achat (voir nos <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>), votre dossier amiante des parties privatives (DA-PP) et la fiche récapitulative du dossier technique amiante des parties communes, à demander au syndic. Ces documents ne remplacent pas le RAT, qui examine plus de matériaux, mais ils orientent le diagnostiqueur.</li>
<li><strong>Commandez le repérage avant de consulter les entreprises</strong>, pour que tous les devis partent de la même base. Notre article sur les <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">points à vérifier sur un devis de travaux</a> vous aidera à les comparer.</li>
<li><strong>Pensez aux sols</strong> : sous un vieux revêtement, dalles et colles anciennes sont des points d'attention. Notre guide <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">parquet, stratifié, vinyle ou carrelage</a> vous aide à choisir le nouveau sol.</li>
<li><strong>En copropriété</strong>, certains travaux demandent aussi l'accord de l'assemblée générale : voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></li>
</ul>
<p>Vous préparez la rénovation d'un appartement ancien à Paris ? Décrivez-nous votre projet via la <a href="/contact.html">demande de devis</a> : nous étudions le rapport de repérage avec vous et vous remettons un devis détaillé, poste par poste, pour votre <a href="/renovation-appartement-paris.html">rénovation d'appartement</a>.</p>""",
        "faq": [
            ("Le repérage amiante avant travaux est-il obligatoire pour un particulier ?",
             "<p>Oui s'il fait intervenir un professionnel : le commanditaire des travaux, propriétaire compris, doit faire réaliser le repérage et en transmettre le rapport à l'entreprise. S'il fait les travaux lui-même, le repérage n'est pas imposé mais fortement conseillé par Santé.fr.</p>"),
            ("Quels logements sont concernés par le repérage amiante avant travaux ?",
             "<p>Les bâtiments anciens : Santé.fr vise ceux construits avant le 1<sup>er</sup> janvier 1997, et l'INRS ceux dont le permis de construire a été délivré avant le 1<sup>er</sup> juillet 1997. La grande majorité des appartements parisiens est donc concernée.</p>"),
            ("Le diagnostic amiante fait lors de l'achat suffit-il ?",
             "<p>Non. Il porte sur une liste réduite de matériaux, souvent visibles. Le repérage avant travaux examine plus de matériaux, y compris cachés, sur le périmètre précis des travaux prévus. Le diagnostic de vente reste utile pour orienter l'opérateur.</p>"),
            ("Qui peut réaliser un repérage amiante avant travaux ?",
             "<p>Un opérateur de repérage certifié, indépendant des entreprises qui réaliseront les travaux. Les diagnostiqueurs certifiés sont listés dans l'annuaire du ministère chargé du logement.</p>"),
        ],
        "sources": [
            ("Santé.fr (ministère chargé de la santé) — Amiante, travaux et bricolage : le repérage, une étape essentielle (publié le 17 février 2026)", "https://www.sante.fr/amiante-travaux-et-bricolage-le-reperage-une-etape-essentielle-0"),
            ("Santé.fr (ministère chargé de la santé) — Le repérage de l'amiante dans les bâtiments", "https://www.sante.fr/le-reperage-de-lamiante-dans-les-batiments"),
            ("INRS — Repérage amiante avant travaux : les règles essentielles à connaître (mis à jour le 27 octobre 2026)", "https://www.inrs.fr/publications/juridique/focus-juridiques/focus-juridique-reperage-amiante-avant-travaux.html"),
        ],
    },
    {
        "slug": "plus-value-immobiliere-travaux-deductibles",
        "title": "Plus-value immobilière : quels travaux déduire ?",
        "h1": "Plus-value immobilière : quels travaux peut-on ajouter au prix d'achat ?",
        "description": "Plus-value immobilière : quels travaux majorent le prix d'achat, forfait de 15 % ou factures réelles, travaux exclus et justificatifs à garder avant de vendre.",
        "date": "2026-12-09",
        "category": "Vendre / louer",
        "read": 5,
        "guide": None,
        "image": "/img/og/plus-value-immobiliere-travaux-deductibles.jpg",
        "answer": """<p>Pour calculer une <strong>plus-value immobilière</strong>, certains travaux viennent majorer le prix d'achat, ce qui réduit la plus-value taxable : construction, reconstruction, agrandissement et amélioration, réalisés par une entreprise et non déjà déduits de vos revenus. Vous retenez soit leur montant réel sur factures, soit un forfait de 15 % du prix d'achat si vous détenez le bien depuis plus de 5 ans. L'entretien et les réparations, même importants, ne comptent pas, et la résidence principale est de toute façon exonérée.</p>""",
        "body": """<p>Vous vendez un appartement locatif ou une résidence secondaire à Paris, et vous y avez fait des travaux ? Avant de signer chez le notaire, il est utile de savoir lesquels comptent dans le calcul de la <strong>plus-value immobilière</strong>. Nous avons repris la fiche Service-public sur le {{lien:Service-Public plus-value immobilière|calcul de la plus-value immobilière}} (vérifiée le 15 avril 2026) et la doctrine fiscale du {{lien:BOFiP plus-value travaux|BOFiP sur la majoration du prix d'acquisition}} (version en vigueur publiée le 20 décembre 2013). Cet article explique le principe : pour votre cas, le notaire qui établit la déclaration reste votre interlocuteur.</p>

<h2>Qui est concerné ?</h2>
<p>La plus-value, c'est en simplifiant la différence entre le prix de vente et le prix d'achat. Service-public rappelle que la vente de votre <strong>résidence principale</strong> est exonérée, dépendances comprises (cave, garage, place de stationnement), à condition qu'il s'agisse de votre habitation habituelle et effective au moment de la vente. La question des travaux se pose donc surtout pour un logement loué, une résidence secondaire ou un bien hérité.</p>

<h2>Le principe : les travaux augmentent le prix d'achat</h2>
<p>Le prix d'acquisition retenu n'est pas seulement le prix inscrit dans l'acte. Il peut être majoré des frais d'acquisition (frais de notaire, droits d'enregistrement : au réel ou forfaitairement à 7,5 % du prix d'achat) et des dépenses de travaux. Plus le prix d'acquisition retenu est élevé, plus la plus-value taxable est faible. Pour un bien reçu par donation ou succession, le point de départ est la valeur retenue pour les droits de donation ou de succession.</p>

<h2>Quels travaux comptent, lesquels sont exclus ?</h2>
<p>Le BOFiP retient quatre catégories :</p>
<ul>
<li><strong>Construction et reconstruction</strong> : travaux qui modifient fortement le gros œuvre, au point d'équivaloir à une reconstruction.</li>
<li><strong>Agrandissement</strong> : travaux qui augmentent le volume ou la surface habitable.</li>
<li><strong>Amélioration</strong> : un équipement ou un confort nouveau ou mieux adapté, sans toucher à la structure. Le BOFiP cite l'installation d'un ascenseur, du chauffage central, d'une climatisation ou des travaux d'isolation.</li>
</ul>
<p>Sont en revanche exclus :</p>
<ul>
<li>les dépenses d'<strong>entretien et de réparation</strong>, y compris les grosses réparations ;</li>
<li>les réparations locatives (peinture, papiers peints, moquettes, menues réparations), sauf si elles découlent de travaux de construction ou d'amélioration ;</li>
<li>les dépenses déjà déduites de vos revenus, par exemple au titre des revenus fonciers d'un bien loué (sauf exceptions prévues par le BOFiP) ;</li>
<li>les intérêts d'emprunt contractés pour financer les travaux.</li>
</ul>
<p>Concrètement, refaire à l'identique les peintures d'un appartement avant de le vendre relève de l'entretien. Créer une salle d'eau qui n'existait pas, installer un chauffage là où il n'y en avait pas ou isoler les murs relève plutôt de l'amélioration. La frontière se juge au cas par cas.</p>

<h2>Factures réelles ou forfait de 15 % ?</h2>
<p>Deux options, au choix :</p>
<ul>
<li><strong>Le montant réel</strong> : les travaux doivent avoir été réalisés par une entreprise, après l'achat, et payés par vous. Les factures doivent porter les mentions obligatoires. Les travaux faits soi-même sont exclus, de même que les matériaux que vous avez achetés directement ; la pose facturée par une entreprise est en revanche retenue. Les dépenses ne peuvent pas être évaluées « à dire d'expert ».</li>
<li><strong>Le forfait de 15 % du prix d'achat</strong> : il est possible si vous détenez le bien bâti depuis plus de 5 ans. Vous n'avez alors à prouver ni la réalité ni le montant des travaux.</li>
</ul>
<p>Le bon choix dépend donc du montant réellement facturé par rapport à ce forfait. Le notaire fait la comparaison au moment de la vente.</p>

<h2>Et la durée de détention ?</h2>
<p>Indépendamment des travaux, la plus-value bénéficie d'abattements pour durée de détention. Selon Service-public, ils commencent à partir de la 6<sup>e</sup> année ; le bien est exonéré d'impôt sur le revenu au-delà de 22 ans de détention et de prélèvements sociaux au-delà de 30 ans. Le détail des taux figure sur la fiche officielle citée plus haut.</p>

<h2>Préparer la vente : nos conseils</h2>
<ul>
<li><strong>Gardez toutes les factures</strong> de travaux depuis l'achat, avec le devis signé. Elles ne sont demandées que sur requête de l'administration, mais encore faut-il pouvoir les produire.</li>
<li><strong>Exigez un devis et une facture détaillés</strong>, poste par poste : ils permettent de distinguer ce qui relève de l'amélioration et de l'entretien. Notre article sur les <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">points à vérifier sur un devis de travaux</a> détaille les mentions utiles.</li>
<li><strong>Ne confondez pas avant-vente et home staging</strong> : un rafraîchissement (peinture, désencombrement) aide à vendre mais ne majore pas le prix d'achat. Voyez aussi notre article <a href="/journal/home-staging-vices-caches-que-peut-on-rafraichir.html">home staging et vices cachés</a>, et la liste des <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre</a>.</li>
</ul>
<p>Vous préparez la vente d'un appartement à Paris et hésitez entre quelques travaux d'amélioration et une simple remise en valeur ? Décrivez-nous le bien via la <a href="/contact.html">demande de devis</a> : nous vous remettons un devis détaillé, poste par poste, pour la <a href="/renovation-appartement-paris.html">rénovation</a> comme pour le <a href="/home-staging-paris.html">home staging</a>.</p>""",
        "faq": [
            ("Les travaux de rénovation réduisent-ils la plus-value immobilière ?",
             "<p>Oui, s'il s'agit de travaux de construction, reconstruction, agrandissement ou amélioration réalisés par une entreprise, payés par vous et non déjà déduits de vos revenus. Ils majorent le prix d'achat retenu, au réel ou forfaitairement à 15 % après 5 ans de détention.</p>"),
            ("Peut-on cumuler le forfait de 15 % et les factures réelles ?",
             "<p>Non : il faut choisir l'un ou l'autre. Le forfait n'exige aucun justificatif mais suppose une détention de plus de 5 ans ; les factures réelles peuvent être plus avantageuses si les travaux ont été importants.</p>"),
            ("Les travaux faits soi-même sont-ils pris en compte ?",
             "<p>Non. Selon le BOFiP, seuls les travaux réalisés par une entreprise sont retenus ; les matériaux achetés par le propriétaire sont exclus, mais la pose facturée par une entreprise est prise en compte.</p>"),
            ("La peinture avant la vente compte-t-elle comme travaux ?",
             "<p>En général non : la peinture et les papiers peints sont des réparations locatives ou de l'entretien, exclus du calcul, sauf s'ils font partie de travaux d'amélioration ou d'agrandissement plus larges.</p>"),
        ],
        "sources": [
            ("Service-public — Plus-value immobilière : calcul (vérifié le 15 avril 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F10864"),
            ("BOFiP — Plus-values immobilières : majoration du prix d'acquisition (BOI-RFPI-PVI-20-10-20-20, publié le 20 décembre 2013)", "https://bofip.impots.gouv.fr/doctrine/BOI-RFPI-PVI-20-10-20-20"),
        ],
    },
    {
        "slug": "degat-des-eaux-copropriete-qui-paie",
        "title": "Dégât des eaux en copropriété : qui paie quoi ?",
        "h1": "Dégât des eaux en copropriété : qui paie la recherche de fuite et les réparations ?",
        "description": "Dégât des eaux en copropriété : qui déclare le sinistre, quel assureur gère le dossier avec la convention IRSI, qui paie la recherche de fuite et les travaux.",
        "date": "2026-12-08",
        "category": "Copropriété",
        "read": 5,
        "guide": "douche-italienne-ou-receveur-extra-plat",
        "image": "/img/og/degat-des-eaux-copropriete-qui-paie.jpg",
        "answer": """<p>Lors d'un <strong>dégât des eaux en copropriété</strong>, tout dépend de l'origine de la fuite : si elle vient d'une partie commune (colonne d'eau collective), le syndic déclare le sinistre à l'assureur de l'immeuble ; si elle vient d'un logement (robinet, joint de douche), c'est l'occupant ou le copropriétaire concerné qui déclare à son propre assureur. Pour les sinistres les plus courants, la convention entre assureurs dite IRSI désigne un seul assureur gestionnaire, qui organise la recherche de fuite et l'indemnisation.</p>""",
        "body": """<p>Une tache au plafond, un parquet qui gonfle, de l'eau qui coule chez le voisin du dessous : le <strong>dégât des eaux en copropriété</strong> est l'un des sinistres les plus fréquents dans les immeubles parisiens, où les canalisations anciennes traversent souvent plusieurs appartements. La question qui suit est toujours la même : qui paie ? Nous avons repris les deux fiches de Service-public consacrées à l'{{lien:Service-Public assurance dégâts des eaux|assurance dégâts des eaux}} (vérifiée le 25 juillet 2025) et à l'{{lien:Service-Public assurance copropriété|assurance des parties communes et privatives}} (vérifiée le 22 juillet 2025).</p>

<h2>Les premiers gestes, avant toute question d'assurance</h2>
<p>Service-public recommande d'abord de limiter les dégâts :</p>
<ul>
<li><strong>Trouver l'origine</strong> (votre logement ou l'extérieur), fermer le robinet de l'appareil ou couper le compteur d'eau, et couper l'électricité si nécessaire.</li>
<li><strong>Prévenir le voisin</strong> si la fuite vient de chez lui, pour qu'il coupe son arrivée d'eau.</li>
<li><strong>Faire réparer la fuite tout de suite</strong> : c'est une mesure d'urgence, qui n'empêche pas l'indemnisation.</li>
<li><strong>Ne pas lancer la remise en état</strong> (peinture, sol, plâtre) sans l'accord de l'assureur, et conserver toutes les factures.</li>
</ul>

<h2>Partie commune ou partie privative : qui déclare ?</h2>
<p>La fiche sur l'assurance en copropriété fait la distinction selon l'origine du sinistre :</p>
<ul>
<li><strong>Origine dans les parties communes</strong> (par exemple une fuite sur une canalisation collective) : le syndic déclare le sinistre à l'assureur de l'immeuble.</li>
<li><strong>Origine dans une partie privative</strong> (par exemple un robinet qui fuit dans un appartement) : le copropriétaire concerné déclare le sinistre à son propre assureur.</li>
</ul>
<p>Point important : le contrat collectif de l'immeuble ne couvre pas un sinistre né dans un lot privatif, même s'il abîme les parties communes ou d'autres logements. D'où l'obligation pour chaque copropriétaire, occupant ou non, d'assurer son lot au minimum pour les dommages qu'il peut causer aux autres. Le locataire, lui, doit avoir une assurance habitation, qui inclut la garantie dégâts des eaux.</p>
<p>Côté calendrier, l'assureur doit être prévenu dès que vous avez connaissance du sinistre et au plus tard dans le délai prévu par le contrat, qui ne peut pas être inférieur à 5 jours ouvrés.</p>

<h2>Le constat amiable dégât des eaux</h2>
<p>Il n'est pas obligatoire, mais il accélère le traitement du dossier. Toutes les personnes concernées le remplissent et le signent : lieu, circonstances, cause, nature des dommages, coordonnées de chacun et de son assureur. Il est ensuite envoyé rapidement à l'assureur, avec une copie au syndic en copropriété (et au propriétaire si vous êtes locataire). Il n'existe pas de modèle officiel : chaque assureur fournit le sien.</p>

<h2>La convention IRSI : un seul assureur pour gérer le dossier</h2>
<p>Pour éviter que chaque assureur se renvoie le dossier, les assureurs ont signé la convention IRSI (indemnisation et recours des sinistres immeuble). Selon Service-public, elle s'applique aux dégâts des eaux et aux incendies dans les immeubles d'habitation, que l'origine soit privative ou commune, lorsque le montant des dommages matériels ne dépasse pas 5 000 € HT. Elle désigne un <strong>assureur gestionnaire</strong> qui gère le dossier, organise la recherche de fuite et indemnise.</p>
<ul>
<li>Jusqu'à 1 600 € HT de dommages, l'assureur gestionnaire indemnise sans recours contre les autres assureurs.</li>
<li>Entre 1 600 et 5 000 € HT, il mène l'expertise pour le compte des autres et indemnise, puis exerce un recours contre eux.</li>
<li>Au-delà de 5 000 € HT, ou si la cause est extérieure (intempéries, inondation, catastrophe naturelle), la convention ne s'applique pas.</li>
</ul>
<p>Ces seuils concernent la gestion entre assureurs : votre indemnisation dépend toujours de votre contrat (garanties, franchise). Pour le détail, reportez-vous aux deux fiches officielles citées plus haut.</p>

<h2>Qui paie la recherche de fuite ?</h2>
<p>C'est souvent le point de friction, surtout quand la fuite est encastrée dans un mur ou sous un carrelage. Service-public répartit ainsi la prise en charge :</p>
<ul>
<li><strong>Fuite dans les parties communes</strong> : l'assureur de l'immeuble.</li>
<li><strong>Fuite dans un logement occupé</strong> : l'assureur de l'occupant organise la recherche ; dans certains cas (occupant non assuré, risque de destruction du local, préavis du locataire expirant le jour du sinistre), c'est l'assureur du propriétaire qui la prend en charge.</li>
<li><strong>Fuite dans un logement vide</strong> : l'assureur du propriétaire, ou à défaut celui de l'immeuble.</li>
<li><strong>Fuite partie d'un lot privatif et touchant les parties communes</strong> : l'assureur du propriétaire de ce lot paie la recherche.</li>
</ul>

<h2>Après l'expertise : remettre le logement en état</h2>
<p>L'expertise n'est pas systématique : l'assureur décide, en général lorsque le dommage dépasse 1 600 €. Avant le passage de l'expert, vous pouvez faire établir des devis de remise en état, sans commencer les travaux. Un devis détaillé, poste par poste, facilite la discussion : notre article sur les <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">points à vérifier sur un devis de travaux</a> vous aidera à le lire. Si les dégâts touchent aussi les parties communes, les travaux suivent les règles de l'immeuble : voyez notre article <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></p>
<p>Une fois la cause réparée, c'est aussi le moment de traiter la source : un joint de douche ou une étanchéité de salle de bains vieillissants sont des causes fréquentes de fuite vers l'étage du dessous. Notre guide <a href="/guides/douche-italienne-ou-receveur-extra-plat.html">douche à l'italienne ou receveur extra-plat</a> explique les points d'étanchéité à surveiller.</p>
<p>Vous devez remettre en état un plafond, un sol ou une salle de bains après un dégât des eaux ? Décrivez-nous la situation via la <a href="/contact.html">demande de devis</a> : nous établissons un devis détaillé que vous pourrez transmettre à votre assureur, et nous intervenons pour la <a href="/renovation-appartement-paris.html">rénovation de votre appartement à Paris</a>.</p>""",
        "faq": [
            ("Qui déclare un dégât des eaux en copropriété ?",
             "<p>Si la fuite vient d'une partie commune, le syndic déclare le sinistre à l'assureur de l'immeuble. Si elle vient d'un logement, le copropriétaire (ou le locataire) concerné déclare à son propre assureur.</p>"),
            ("Quel est le délai pour déclarer un dégât des eaux ?",
             "<p>Il faut prévenir l'assureur dès que vous avez connaissance du sinistre, et au plus tard dans le délai fixé par le contrat, qui est d'au moins 5 jours ouvrés selon Service-public.</p>"),
            ("Qu'est-ce que la convention IRSI ?",
             "<p>C'est une convention entre assureurs qui s'applique aux dégâts des eaux et incendies en immeuble d'habitation lorsque les dommages matériels ne dépassent pas 5 000 € HT. Elle désigne un assureur gestionnaire unique, qui organise la recherche de fuite et l'indemnisation.</p>"),
            ("Le constat amiable dégât des eaux est-il obligatoire ?",
             "<p>Non, mais il accélère le traitement. Toutes les personnes concernées le remplissent et le signent, puis l'envoient à leur assureur, avec une copie au syndic en copropriété.</p>"),
            ("Peut-on commencer les travaux de réparation tout de suite ?",
             "<p>Seule la réparation de la fuite elle-même peut être faite immédiatement, comme mesure d'urgence. Pour la remise en état (peinture, sol, plâtre), attendez l'accord de l'assureur ; vous pouvez en revanche faire établir des devis.</p>"),
        ],
        "sources": [
            ("Service-public — Assurance dégâts des eaux (vérifié le 25 juillet 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F1352"),
            ("Service-public — Copropriété : quelle assurance pour les parties communes ou privatives ? (vérifié le 22 juillet 2025)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2027"),
        ],
    },
    {
        "slug": "plantes-depolluantes-purifient-elles-vraiment-l-air",
        "title": "Plantes dépolluantes : purifient-elles vraiment l'air ?",
        "h1": "Plantes dépolluantes : purifient-elles vraiment l'air de votre intérieur ?",
        "description": "Plantes dépolluantes : ce qu'en disent l'ADEME et Santé.fr, pourquoi elles n'assainissent pas l'air d'un logement et comment décorer sans polluer l'intérieur.",
        "date": "2026-12-07",
        "category": "Décoration",
        "read": 5,
        "guide": "finition-peinture-mate-velours-satinee-brillante",
        "image": "/img/og/plantes-depolluantes-purifient-elles-vraiment-l-air.jpg",
        "answer": """<p>Non : les <strong>plantes dépolluantes</strong> n'assainissent pas l'air d'un logement de façon mesurable. Selon l'ADEME, leur efficacité n'a pas pu être démontrée pour l'air intérieur et, avec un nombre de plantes réaliste dans une pièce, l'épuration est quasi nulle. Les plantes restent un bel élément de décoration ; pour un air sain, ce qui compte est d'aérer chaque jour et de limiter les sources de pollution.</p>""",
        "body": """<p>Ficus, pothos, sansevieria : les <strong>plantes dépolluantes</strong> sont souvent présentées comme un moyen simple d'assainir un appartement, surtout après des travaux ou l'achat de meubles neufs. À Paris, où beaucoup de logements sont petits et sur cour, l'idée séduit. Que disent les sources officielles ? Nous avons repris les {{lien:ADEME fausses bonnes idées air|idées reçues sur la maison saine relevées par l'ADEME}} (page publiée le 6 août 2020) et la {{lien:Santé.fr plantes air intérieur|fiche de Santé.fr sur les plantes et la qualité de l'air}} (publiée le 24 juillet 2025).</p>

<h2>D'où vient l'idée des plantes dépolluantes ?</h2>
<p>Santé.fr l'explique : en laboratoire, les plantes sont capables de capter certains polluants par leurs feuilles et par leurs racines, puis de les dégrader. Ces résultats ont été obtenus <strong>en situation expérimentale</strong>, dans des enceintes fermées et contrôlées. Ils ont nourri l'image de la « plante qui purifie l'air », reprise ensuite par le commerce.</p>
<p>Le problème, c'est le passage du laboratoire au logement réel : une pièce habitée est bien plus grande qu'une enceinte d'essai, l'air s'y renouvelle, et les sources de pollution (chauffage, cuisson, produits ménagers, meubles) émettent en continu.</p>

<h2>Ce que disent l'ADEME et Santé.fr</h2>
<p>L'ADEME classe « des plantes dépolluent l'air des logements » parmi les fausses bonnes idées. Elle écrit que l'efficacité des plantes dépolluantes n'a pas pu être démontrée concernant la qualité de l'air intérieur et que, <strong>avec un nombre de plantes réaliste dans une pièce, l'épuration de l'air est quasi nulle</strong>.</p>
<p>Santé.fr rapporte une étude menée en conditions réelles, avec des sources de pollution courantes (chauffage d'appoint, encens, parquet en pin), sur des polluants comme le monoxyde de carbone, le benzène et le formaldéhyde. Conclusion : les plantes n'y montrent pas de capacité dépolluante, le renouvellement de l'air a bien plus d'effet sur les concentrations, et <strong>l'aération et la ventilation restent plus efficaces</strong> que l'épuration par les plantes.</p>

<h2>Bien choisir et placer ses plantes d'intérieur</h2>
<p>Les plantes gardent toute leur place dans la décoration : elles adoucissent une pièce, habillent un rebord de fenêtre ou un coin vide. Quelques précautions, d'après les deux sources :</p>
<ul>
<li><strong>Allergies</strong> : certaines plantes peuvent provoquer des allergies ou des irritations cutanées ; Santé.fr conseille de choisir des espèces non allergisantes et rappelle que certaines plantes sont toxiques, un point à vérifier avec des enfants ou des animaux.</li>
<li><strong>Chambre</strong> : l'ADEME précise qu'une plante verte dans une chambre ne gêne pas la respiration ; Santé.fr recommande toutefois d'éviter d'y en mettre et d'en limiter le nombre, surtout pour les personnes sensibles.</li>
<li><strong>Arrosage</strong> : arroser modérément, car une terre détrempée favorise les moisissures.</li>
<li><strong>Entretien</strong> : dépoussiérer les feuilles et éviter les produits chimiques de traitement.</li>
</ul>

<h2>Les vrais leviers pour un air intérieur plus sain</h2>
<p>Pour l'ADEME, la priorité reste la <strong>prévention et la limitation des sources de pollution</strong>. Concrètement :</p>
<ul>
<li><strong>Aérer tous les jours, même en hiver</strong> : l'ADEME conseille d'aérer 5 à 10 minutes par jour pour évacuer l'humidité en excès ; Santé.fr recommande d'aérer deux fois par jour au moins 10 minutes, et aussi pendant le ménage, la cuisine et le bricolage.</li>
<li><strong>Se méfier des parfums d'intérieur</strong> : l'ADEME rappelle que brûler des bougies et de l'encens émet des polluants comme le benzène ou le formaldéhyde, et qu'un logement propre n'a pas d'odeur. Un parfum qui persiste signale des composés organiques volatils (COV) dans l'air.</li>
<li><strong>Ne pas compter sur les peintures « dépolluantes »</strong> : pour la photocatalyse, l'ADEME note que les conditions optimales de performance sont rarement réunies dans un logement.</li>
</ul>

<h2>Décorer et rénover sans polluer l'intérieur</h2>
<p>C'est souvent au moment des travaux de décoration que la qualité de l'air se joue. Depuis le 1<sup>er</sup> septembre 2013, les produits de construction et de décoration à usage intérieur (revêtements de sol, cloisons, isolants, peintures, vernis, colles) portent une {{lien:Écologie étiquetage COV|étiquette d'émissions de polluants}}, de A+ (très faibles émissions) à C (fortes émissions), selon le ministère de la Transition écologique. Privilégier la classe A+ est le réflexe le plus utile.</p>
<p>Sur nos chantiers, nous choisissons les peintures et colles en fonction de cette étiquette, puis nous ventilons largement la pièce pendant et après les travaux. Notre guide sur les <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">finitions de peinture, de la mate à la brillante</a>, et notre article sur le <a href="/journal/ampoule-led-comment-choisir-lumens-kelvins.html">choix des ampoules LED</a> complètent ces conseils pour une décoration réussie.</p>
<p>Vous préparez un rafraîchissement ou un projet de <a href="/design-interieur-paris.html">design d'intérieur à Paris</a> ? Décrivez-nous votre logement via la <a href="/contact.html">demande de devis</a> : nous vous proposons des matériaux adaptés et un devis détaillé, poste par poste.</p>""",
        "faq": [
            ("Les plantes dépolluantes sont-elles efficaces ?",
             "<p>Pas dans un logement réel. L'ADEME indique que leur efficacité n'a pas pu être démontrée pour l'air intérieur et qu'avec un nombre réaliste de plantes, l'épuration est quasi nulle.</p>"),
            ("Peut-on mettre des plantes dans une chambre ?",
             "<p>Selon l'ADEME, une plante verte dans une chambre ne gêne pas la respiration. Santé.fr conseille toutefois d'éviter d'en placer dans la chambre et d'en limiter le nombre, notamment en cas d'allergie.</p>"),
            ("Combien de temps faut-il aérer son logement ?",
             "<p>L'ADEME recommande d'aérer 5 à 10 minutes par jour, même en hiver. Santé.fr conseille d'aérer deux fois par jour au moins 10 minutes, et aussi pendant le ménage, la cuisine et le bricolage.</p>"),
            ("Bougies et encens assainissent-ils l'air ?",
             "<p>Non. L'ADEME rappelle que leur combustion émet des polluants, dont le benzène et le formaldéhyde.</p>"),
            ("Comment choisir une peinture qui pollue peu ?",
             "<p>Regardez l'étiquette d'émissions obligatoire sur les produits de décoration à usage intérieur : la classe A+ correspond aux très faibles émissions de polluants volatils.</p>"),
        ],
        "sources": [
            ("ADEME — Maison saine et écologique : 10 fausses bonnes idées (publié le 6 août 2020)", "https://agirpourlatransition.ademe.fr/particuliers/maison/menage/maison-saine-ecologique-10-fausses-bonnes-idees"),
            ("Santé.fr — Les plantes améliorent-elles la qualité de l'air intérieur ? (publié le 24 juillet 2025)", "https://www.sante.fr/les-plantes-ameliorent-elles-la-qualite-de-lair-interieur"),
            ("Ministère de la Transition écologique — Étiquetage des produits de construction (mis à jour le 28 septembre 2020)", "https://www.ecologie.gouv.fr/politiques-publiques/etiquetage-produits-construction"),
        ],
    },
    {
        "slug": "home-staging-vices-caches-que-peut-on-rafraichir",
        "title": "Home staging et vices cachés : que peut-on rafraîchir ?",
        "h1": "Home staging et vices cachés : ce que l'on peut rafraîchir avant de vendre",
        "description": "Home staging et vices cachés : ce que dit le Code civil, ce que l'on peut repeindre ou réparer avant de vendre et pourquoi ne jamais masquer un défaut connu.",
        "date": "2026-12-06",
        "category": "Home staging",
        "read": 6,
        "guide": "finition-peinture-mate-velours-satinee-brillante",
        "image": "/img/og/home-staging-vices-caches-que-peut-on-rafraichir.jpg",
        "answer": """<p>Le home staging est permis : désencombrer, repeindre, changer des luminaires ou réparer avant de vendre ne pose aucun problème. Le risque naît quand un coup de peinture ou un meuble sert à <strong>cacher un défaut que le vendeur connaît</strong> (humidité, fissure, infiltration) : le vendeur reste alors tenu de la garantie des vices cachés, même si l'acte contient une clause qui l'en exonère. La règle simple : réparer vraiment, ou informer l'acheteur par écrit.</p>""",
        "body": """<p>Avant de mettre un appartement en vente à Paris ou en Île-de-France, beaucoup de propriétaires veulent le rafraîchir pour les photos et les visites. Une question revient souvent : jusqu'où aller sans risquer un recours pour <strong>vices cachés</strong> après la vente ? Voici ce que prévoit le {{lien:Légifrance vices cachés|Code civil (articles 1641 à 1649)}} et ce qu'en retient la {{lien:Notaires de Paris vices cachés|Chambre des notaires de Paris}}, appliqué à la préparation d'un bien.</p>

<h2>Qu'est-ce qu'un vice caché, juridiquement ?</h2>
<p>L'article 1641 du Code civil oblige le vendeur à garantir les défauts cachés qui rendent le bien impropre à l'usage auquel on le destine, ou qui diminuent tellement cet usage que l'acheteur ne l'aurait pas acheté, ou l'aurait payé moins cher, s'il les avait connus. Les notaires de Paris résument trois conditions : le défaut est <strong>caché</strong>, il est <strong>antérieur à la vente</strong> et il rend le bien <strong>impropre à sa destination</strong>.</p>
<p>À l'inverse, l'article 1642 précise que le vendeur ne répond pas des <strong>vices apparents</strong>, ceux dont l'acheteur a pu se convaincre lui-même. C'est tout l'enjeu du home staging : un défaut visible lors des visites n'est pas caché, mais un défaut rendu invisible par des travaux de façade peut le devenir.</p>

<h2>La clause « en l'état » protège-t-elle le vendeur ?</h2>
<p>Selon l'article 1643, le vendeur est tenu des vices cachés même s'il ne les connaissait pas, sauf si l'acte stipule qu'il ne doit aucune garantie. Les notaires indiquent que, dans les ventes entre particuliers, cette clause d'exclusion est d'usage courant. Mais elle a des limites :</p>
<ul>
<li>elle ne joue pas si l'acheteur prouve que le vendeur <strong>connaissait le vice</strong> : un vendeur de mauvaise foi ne peut pas s'en prévaloir ;</li>
<li>elle a été écartée, d'après la Chambre des notaires de Paris, dans une affaire où le vendeur avait <strong>lui-même réalisé les travaux</strong> à l'origine des désordres (Cass. 3<sup>e</sup> civ., 5 juin 2025, n° 23-14.619) : il ne pouvait pas les ignorer ;</li>
<li>elle ne s'applique pas au vendeur <strong>professionnel de l'immobilier ou de la construction</strong> face à un acheteur non professionnel, présumé connaître les défauts.</li>
</ul>
<p>Autrement dit, la clause protège le vendeur de bonne foi contre ce qu'il ignorait. Elle ne couvre pas un défaut qu'il a vu et choisi de dissimuler.</p>

<h2>Ce que l'on peut faire sans risque</h2>
<p>Le home staging consiste à mettre en valeur un bien sain. Sont sans difficulté tout ce qui relève de la présentation et de l'entretien normal :</p>
<ul>
<li>désencombrer, dépersonnaliser, réorganiser le mobilier pour montrer les volumes ;</li>
<li>repeindre des murs en bon état, dans des teintes neutres et une <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">finition adaptée à chaque pièce</a> ;</li>
<li>remplacer des luminaires, des poignées, des joints de silicone usés, une prise abîmée ;</li>
<li>réparer réellement un défaut connu, en traitant sa cause, et en gardant les factures.</li>
</ul>
<p>Ces interventions améliorent les photos et les visites sans rien retirer à l'information de l'acheteur. Elles se combinent avec une <a href="/journal/annonce-immobiliere-mentions-obligatoires-photos.html">annonce et des photos conformes aux règles</a>.</p>

<h2>Ce qu'il ne faut pas faire</h2>
<p>Le danger, c'est le maquillage d'un problème connu sans le résoudre ni le signaler. Quelques exemples typiques en appartement ancien : repeindre une tache d'humidité sans avoir trouvé l'origine de l'infiltration, reboucher une fissure qui continue d'évoluer, poser un meuble ou un tapis pour masquer un sol abîmé par un dégât des eaux, ou coller un revêtement sur un mur qui moisit. Si le défaut réapparaît après la vente et que l'acheteur prouve que vous le connaissiez, la clause d'exclusion ne vous protégera pas.</p>
<p>Le Code civil prévoit alors que l'acheteur peut choisir de rendre le bien et se faire restituer le prix, ou de le garder et obtenir une réduction du prix (article 1644). Si le vendeur connaissait le vice, il doit en plus des dommages et intérêts (article 1645). L'action doit être engagée dans les <strong>deux ans à compter de la découverte</strong> du vice (article 1648).</p>

<h2>Réparer ou informer : la bonne méthode</h2>
<ol>
<li><strong>Faire l'inventaire honnête</strong> des défauts connus : traces d'humidité, fissures, sinistres passés, travaux déjà réalisés.</li>
<li><strong>Réparer la cause</strong> quand c'est possible, en confiant les travaux à une entreprise assurée (voir <a href="/journal/assurance-decennale-artisan-que-verifier.html">ce qu'il faut vérifier sur l'assurance décennale</a>) et en conservant devis, factures et attestations.</li>
<li><strong>Sinon, informer par écrit</strong> : signalez le défaut à l'acheteur et au notaire pour qu'il figure dans l'avant-contrat et l'acte. Un défaut porté à la connaissance de l'acheteur n'est plus caché.</li>
<li><strong>Joindre les diagnostics</strong> : le dossier de <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre</a> complète cette information.</li>
<li><strong>Seulement ensuite, mettre en scène</strong> : rangement, peinture, lumière, photos.</li>
</ol>
<p>En cas de doute sur une situation précise, votre notaire est le bon interlocuteur avant la signature.</p>

<h2>Préparer la vente avec un artisan</h2>
<p>C'est l'intérêt de confier la préparation à une même équipe : nous commençons par un état des lieux, réparons ce qui doit l'être, puis assurons le <a href="/home-staging-paris.html">home staging à Paris</a> et les photos. Vous gardez une trace écrite de chaque intervention pour le notaire. Pour un appartement à vendre à Paris ou en Île-de-France, décrivez-nous le bien via la <a href="/contact.html">demande de devis</a> : nous vous répondons avec un devis détaillé, poste par poste.</p>""",
        "faq": [
            ("Repeindre avant de vendre, est-ce cacher un vice ?",
             "<p>Non, pas en soi. Repeindre un mur sain est de l'entretien normal. Le problème naît si la peinture sert à masquer un défaut connu, comme une infiltration non réparée, sans en informer l'acheteur.</p>"),
            ("La clause d'exclusion de garantie des vices cachés est-elle valable ?",
             "<p>Oui entre particuliers, et elle est courante dans les actes. Elle ne protège pas un vendeur qui connaissait le vice, ni, selon les notaires, un vendeur professionnel de l'immobilier ou de la construction face à un acheteur particulier.</p>"),
            ("Combien de temps l'acheteur a-t-il pour agir ?",
             "<p>Selon l'article 1648 du Code civil, l'action doit être intentée dans un délai de deux ans à compter de la découverte du vice.</p>"),
            ("Que risque le vendeur en cas de vice caché ?",
             "<p>L'acheteur peut rendre le bien et récupérer le prix, ou le garder et obtenir une réduction du prix. Si le vendeur connaissait le vice, il doit en plus des dommages et intérêts.</p>"),
            ("Comment se protéger quand on a fait des travaux soi-même ?",
             "<p>En étant transparent : signalez les travaux réalisés et les désordres éventuels au notaire et à l'acheteur, par écrit. La clause d'exclusion a été écartée pour un vendeur ayant lui-même réalisé les travaux à l'origine des désordres.</p>"),
        ],
        "sources": [
            ("Légifrance — Code civil, garantie des défauts de la chose vendue (articles 1641 à 1649)", "https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165624"),
            ("Chambre des notaires de Paris — Vente immobilière : le vendeur est-il garant des vices cachés ?", "https://paris.notaires.fr/fr/actualites/vente-immobiliere-le-vendeur-est-il-garant-des-vices-caches"),
        ],
    },
    {
        "slug": "eco-ptz-conditions-travaux-finances",
        "title": "Éco-PTZ : conditions et travaux financés",
        "h1": "Éco-PTZ : conditions, travaux financés et démarches pour en profiter",
        "description": "Éco-PTZ : qui peut l'obtenir, quels travaux énergétiques il finance, plafonds, durée, entreprise RGE et démarches, d'après Service-Public et l'ANIL.",
        "date": "2026-12-05",
        "category": "Aides & règles",
        "read": 6,
        "guide": "fenetres-pvc-bois-aluminium-ou-mixte",
        "image": "/img/og/eco-ptz-conditions-travaux-finances.jpg",
        "answer": """<p>L'<strong>éco-PTZ</strong> (éco-prêt à taux zéro) est un prêt sans intérêts, accordé sans condition de ressources aux propriétaires, occupants ou bailleurs, d'une résidence principale achevée depuis plus de deux ans. Il finance des travaux de rénovation énergétique (isolation, fenêtres, chauffage, ventilation, rénovation globale) réalisés par une entreprise RGE, dans la limite de plafonds fixés par lot de travaux, et se cumule avec MaPrimeRénov'.</p>""",
        "body": """<p>Isoler un plancher, remplacer des fenêtres en simple vitrage, changer un mode de chauffage : à Paris et en Île-de-France, beaucoup de propriétaires cherchent comment financer ces travaux sans alourdir le coût d'un crédit. L'<strong>éco-PTZ</strong> répond à cette question : c'est un prêt dont l'État prend en charge les intérêts. Voici ses conditions, d'après la {{lien:Service-Public éco-PTZ|fiche Service-Public sur l'éco-prêt à taux zéro}} (vérifiée le 1<sup>er</sup> septembre 2026) et l'{{lien:ANIL éco-PTZ|analyse juridique de l'ANIL}} (à jour au 2 septembre 2026).</p>

<h2>Qui peut demander un éco-PTZ ?</h2>
<p>Le prêt s'adresse aux propriétaires, qu'ils occupent le logement ou qu'ils le louent. Trois conditions principales :</p>
<ul>
<li>le logement est une <strong>résidence principale</strong> (s'il est mis en location après les travaux, la location doit commencer dans les 6 mois suivant leur fin) ;</li>
<li>il est <strong>achevé depuis plus de deux ans</strong> à la date de début des travaux ;</li>
<li>il n'y a <strong>aucune condition de ressources</strong> : la banque vérifie seulement votre capacité de remboursement, comme pour tout crédit.</li>
</ul>
<p>Certaines sociétés civiles non soumises à l'impôt sur les sociétés peuvent aussi en bénéficier, sous conditions détaillées par l'ANIL. Une résidence secondaire, en revanche, n'y ouvre pas droit.</p>

<h2>Quels travaux sont financés ?</h2>
<p>En métropole, l'éco-PTZ finance des travaux qui améliorent la performance énergétique du logement :</p>
<ul>
<li>l'isolation de la toiture, des murs donnant sur l'extérieur, des planchers bas ;</li>
<li>le remplacement des fenêtres et portes donnant sur l'extérieur ;</li>
<li>l'installation ou le remplacement d'un chauffage, d'une ventilation ou d'une production d'eau chaude performants, ou utilisant une énergie renouvelable ;</li>
<li>une <strong>rénovation globale</strong>, qui doit respecter les critères de MaPrimeRénov' rénovation d'ampleur et s'appuyer sur un audit énergétique montrant un gain d'au moins deux classes au DPE ;</li>
<li>la réhabilitation d'un assainissement non collectif.</li>
</ul>
<p>Une rénovation de confort, comme une nouvelle cuisine ou une salle de bains, n'entre pas dans cette liste. Service-Public rappelle qu'il vaut mieux commencer par l'isolation et la ventilation avant de changer le chauffage.</p>

<h2>Plafonds et durée de remboursement</h2>
<p>Le montant maximal dépend de l'ampleur du projet, selon les barèmes officiels :</p>
<ul>
<li>7 000 € pour une seule action sur les parois vitrées ;</li>
<li>15 000 € pour une autre action seule, 25 000 € pour deux, 30 000 € pour trois ou plus ;</li>
<li>50 000 € pour une rénovation globale, et 10 000 € pour l'assainissement.</li>
</ul>
<p>Le remboursement s'étale sur 15 ans au plus, et jusqu'à 20 ans pour une rénovation globale ou un éco-PTZ couplé à MaPrimeRénov'. Le prêt n'est jamais un droit automatique : la banque décide en fonction de votre endettement. Un <strong>éco-PTZ complémentaire</strong> peut être demandé dans les cinq ans suivant le premier, jusqu'au 31 décembre 2027, pour financer d'autres travaux éligibles.</p>

<h2>L'entreprise doit être RGE</h2>
<p>Pour la rénovation ponctuelle comme pour la rénovation globale, les travaux doivent être réalisés par une entreprise <strong>RGE</strong> (reconnue garante de l'environnement), titulaire de la qualification qui correspond exactement aux travaux : une qualification pour l'isolation ne couvre pas une pompe à chaleur. Vérifiez-la dans l'{{lien:France Rénov' annuaire RGE|annuaire officiel des professionnels RGE}} avant de signer, et contrôlez aussi l'<a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale de l'entreprise</a>.</p>
<p>Le devis joue un rôle central : il est joint au dossier de prêt, et le devis comme les factures doivent détailler les caractéristiques techniques des matériaux (résistance thermique d'un isolant, performance d'une fenêtre). Nos conseils pour <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">vérifier un devis de travaux</a> s'appliquent pleinement.</p>

<h2>Les démarches, étape par étape</h2>
<ol>
<li><strong>Définir les travaux</strong> avec l'entreprise RGE et obtenir un devis détaillé.</li>
<li><strong>Remplir les formulaires</strong> « emprunteur » et « entreprise », le second étant complété par le professionnel.</li>
<li><strong>Déposer le dossier</strong> auprès d'une banque qui a signé une convention avec l'État (la liste est publiée par la SGFGAS), avec le descriptif, les devis et les justificatifs demandés.</li>
<li><strong>Réaliser les travaux dans les trois ans</strong> suivant l'offre de prêt ; une prolongation n'est possible que pour des motifs précis (force majeure, maladie ou accident, contentieux, catastrophe), à demander au plus tard trois mois avant l'échéance.</li>
<li><strong>Transmettre les factures</strong> détaillées qui prouvent la réalisation des travaux.</li>
</ol>
<p>Si vous demandez aussi MaPrimeRénov', l'éco-PTZ peut financer le reste à charge avec une procédure simplifiée : la décision d'octroi de l'aide suffit à la banque. En cas de doute sur votre situation, le service public France Rénov' renseigne gratuitement.</p>

<h2>En copropriété : l'éco-PTZ collectif</h2>
<p>Pour des travaux sur les parties communes, comme l'isolation d'une toiture ou d'une façade, le syndicat des copropriétaires peut souscrire un {{lien:Service-Public éco-PTZ copropriété|éco-PTZ Copropriétés}} par l'intermédiaire du syndic, après un vote à la majorité absolue en assemblée générale. Seuls les copropriétaires dont le lot est une résidence principale y participent, chacun remboursant sa quote-part. Un copropriétaire peut aussi demander un éco-PTZ individuel pour financer sa part. Le <a href="/journal/fonds-de-travaux-copropriete-comment-ca-marche.html">fonds de travaux de la copropriété</a> peut compléter le financement.</p>
<p>Vous envisagez de remplacer vos fenêtres ou d'isoler votre appartement à Paris ou en Île-de-France ? Notre <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">comparatif des fenêtres PVC, bois, alu ou mixte</a> aide à préparer le projet, et vous pouvez nous décrire vos travaux via la <a href="/contact.html">demande de devis</a> : nous vous répondons avec un devis détaillé poste par poste, à vérifier avec votre banque pour le dossier d'éco-PTZ.</p>""",
        "faq": [
            ("L'éco-PTZ est-il soumis à des conditions de ressources ?",
             "<p>Non. Il est accordé sans condition de ressources, mais la banque reste libre de l'accorder ou non selon votre endettement et votre capacité de remboursement.</p>"),
            ("Peut-on obtenir un éco-PTZ pour un logement mis en location ?",
             "<p>Oui, un propriétaire bailleur peut en bénéficier si le logement est la résidence principale du locataire. S'il est loué après les travaux, la location doit commencer dans les 6 mois suivant leur fin.</p>"),
            ("Peut-on cumuler l'éco-PTZ et MaPrimeRénov' ?",
             "<p>Oui. L'éco-PTZ peut financer le reste à charge des travaux aidés par MaPrimeRénov', avec un dossier simplifié. Il se cumule aussi avec les aides des collectivités, les certificats d'économies d'énergie et le PTZ pour l'achat d'un logement.</p>"),
            ("Combien de temps a-t-on pour faire les travaux ?",
             "<p>Les travaux doivent être réalisés dans les trois ans suivant l'offre de prêt, et les factures transmises dans ce même délai. Une prolongation n'est possible que pour des motifs prévus par la réglementation.</p>"),
            ("Faut-il obligatoirement passer par une entreprise RGE ?",
             "<p>Oui pour les travaux de rénovation énergétique, ponctuels ou globaux. Seule la réhabilitation d'un assainissement non collectif peut être confiée à une entreprise non RGE.</p>"),
        ],
        "sources": [
            ("Service-Public — Éco-prêt à taux zéro (éco-PTZ)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F19905"),
            ("ANIL — Éco-prêt à taux zéro (analyse juridique n° 2024-13)", "https://www.anil.org/aj-eco-pret-a-taux-zero/"),
            ("Service-Public — Éco-prêt à taux zéro pour les copropriétés", "https://www.service-public.gouv.fr/particuliers/vosdroits/F38064"),
            ("France Rénov' — Annuaire des professionnels RGE", "https://france-renov.gouv.fr/annuaire-rge"),
        ],
    },
    {
        "slug": "devis-travaux-que-verifier-avant-de-signer",
        "title": "Devis de travaux : que vérifier avant de signer ?",
        "h1": "Devis de travaux : les points à vérifier avant de signer",
        "description": "Devis de travaux : mentions obligatoires, assurance de l'artisan, acompte ou arrhes, rétractation. Les points à vérifier avant de signer, d'après Service-Public.",
        "date": "2026-12-04",
        "category": "Rénovation",
        "read": 6,
        "guide": None,
        "image": "/img/og/devis-travaux-que-verifier-avant-de-signer.jpg",
        "answer": """<p>Avant de signer un <strong>devis de travaux</strong>, vérifiez qu'il contient les mentions obligatoires (entreprise, lieu du chantier, détail des prestations avec quantités et prix unitaires, taux horaire, montants HT et TTC, durée de validité), l'assurance professionnelle de l'artisan et la gestion des déchets. Regardez aussi si la somme demandée à la signature est un acompte ou des arrhes, et si vous bénéficiez d'un délai de rétractation.</p>""",
        "body": """<p>Le <strong>devis de travaux</strong> est le document qui fixe ce que l'entreprise va faire, avec quels matériaux et pour quel prix. Une fois signé par les deux parties, il devient un contrat. C'est donc avant la signature qu'il faut le relire ligne à ligne, et comparer les propositions sur des bases identiques. Voici les points à contrôler, d'après la fiche {{lien:Service-Public devis travaux|Service-Public sur le devis avant des travaux}} (vérifiée en octobre 2026) et celle sur les {{lien:Service-Public devis obligatoire|activités soumises à devis obligatoire}}.</p>

<h2>Le devis est-il obligatoire ?</h2>
<p>Pour les prestations de dépannage, de réparation et d'entretien dans le bâtiment (maçonnerie, plomberie, électricité, plâtrerie, peinture, isolation, menuiserie, couverture, serrurerie…), le professionnel doit remettre un devis avant d'intervenir, y compris pour le remplacement ou l'ajout de pièces liées à ces prestations. Le devis est en général gratuit ; il peut être payant lorsqu'il demande un déplacement ou une étude particulière, et l'entreprise doit alors l'annoncer avant de l'établir.</p>
<p>Pour une rénovation plus importante, demander un devis détaillé reste la règle de bon sens : c'est la seule base solide pour comparer plusieurs entreprises et, plus tard, pour vérifier que ce qui a été livré correspond à ce qui était prévu.</p>

<h2>Les mentions obligatoires à contrôler</h2>
<p>Un devis complet indique notamment :</p>
<ul>
<li>la date de rédaction, le nom et l'adresse de l'entreprise, votre nom et le lieu d'exécution des travaux ;</li>
<li>la nature exacte des travaux ;</li>
<li>le décompte détaillé de chaque prestation et de chaque produit : dénomination, prix unitaire, unité (heure, mètre carré, mètre linéaire) et quantité prévue ;</li>
<li>le taux horaire de main-d'œuvre et les modalités de décompte du temps ;</li>
<li>les frais de déplacement, s'il y en a ;</li>
<li>les montants hors taxes et toutes taxes comprises, avec le taux de TVA appliqué ;</li>
<li>la durée de validité de l'offre ;</li>
<li>le caractère gratuit ou payant du devis ;</li>
<li>si le chantier produit des déchets, la façon dont ils seront enlevés et traités, et le coût de cette gestion.</li>
</ul>
<p>Un poste global du type « rénovation salle de bains » sans quantités ni références ne permet ni de comparer, ni de contester. Demandez le détail : surfaces, marques ou gammes des matériaux, nombre de points électriques, préparation des supports.</p>

<h2>L'assurance de l'artisan doit apparaître</h2>
<p>Les artisans soumis à une assurance professionnelle obligatoire, comme l'assurance décennale dans le bâtiment, doivent l'indiquer sur leurs devis et factures, avec les coordonnées de l'assureur et la couverture géographique du contrat ({{lien:Entreprendre documents commerciaux EI|fiche Entreprendre Service-Public}}). Vérifiez que l'activité assurée correspond bien aux travaux prévus : une entreprise assurée en peinture ne l'est pas forcément pour de l'étanchéité ou de la maçonnerie. Nous détaillons ce contrôle dans l'article <a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale d'un artisan : que vérifier ?</a></p>

<h2>Signer : acompte, arrhes et rétractation</h2>
<p>Vous acceptez le devis en ajoutant la mention « bon pour travaux » ou « bon pour accord » au-dessus de votre signature, et chaque partie conserve un original daté et signé. Deux points méritent attention :</p>
<ul>
<li><strong>Acompte ou arrhes.</strong> Un acompte marque un engagement ferme : si vous renoncez, vous le perdez et l'entreprise peut demander des dommages et intérêts. Des arrhes permettent à chacun de se dédire : vous les perdez si vous annulez, l'entreprise doit vous rembourser le double si elle se retire. Le document doit préciser de quoi il s'agit ; à défaut, la somme est considérée comme des arrhes.</li>
<li><strong>Rétractation.</strong> Un devis signé dans les locaux de l'entreprise ne peut pas être rétracté. S'il est signé à distance ou après un démarchage à domicile, vous disposez de 14 jours calendaires pour revenir dessus par lettre recommandée, sans justification, sauf pour des travaux d'urgence comme une fuite d'eau.</li>
</ul>

<h2>Au-delà des mentions : ce qui fait un bon devis</h2>
<p>Un devis conforme n'est pas forcément un devis clair. Quelques vérifications complémentaires évitent la plupart des mauvaises surprises :</p>
<ul>
<li><strong>Le périmètre</strong> : qui protège les parties communes, qui évacue les gravats, qui fait le nettoyage de fin de chantier ?</li>
<li><strong>Les autorisations</strong> : en copropriété, certains travaux demandent l'accord de l'assemblée générale (voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a>), et une modification de l'aspect extérieur peut exiger une <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable</a>.</li>
<li><strong>Le calendrier et l'échéancier</strong> : dates de début et de fin, paiements liés à l'avancement plutôt qu'à des dates fixes. Service-Public recommande aussi de prévoir une retenue de garantie de 5 % pour les réserves constatées à la réception.</li>
<li><strong>Les aides</strong> : si vous comptez sur une aide à la rénovation énergétique, vérifiez ses conditions sur France Rénov' avant de signer, car certaines exigent un dossier déposé avant le début des travaux et un professionnel RGE.</li>
</ul>
<p>En cas de litige malgré tout, la démarche commence par une lettre recommandée, puis un médiateur de la consommation ou un conciliateur de justice, avant le tribunal.</p>

<h2>Comparer plusieurs devis sans se tromper</h2>
<p>Pour comparer, ramenez chaque proposition aux mêmes quantités et aux mêmes niveaux de finition. Un écart important s'explique souvent par un poste oublié (préparation des murs, ragréage, évacuation des déchets) ou par une gamme de matériaux différente, plus que par la marge de l'entreprise. Posez la question par écrit et faites compléter le devis plutôt que de deviner.</p>
<p>Vous préparez un chantier à Paris ou en Île-de-France ? Envoyez-nous vos plans, quelques photos et la liste de ce que vous souhaitez via la <a href="/contact.html">demande de devis</a> : nous vous répondons avec un devis détaillé, poste par poste. Pour les finitions, nos comparatifs comme <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">mate, velours, satinée ou brillante</a> aident à préciser votre demande.</p>""",
        "faq": [
            ("Un artisan peut-il faire payer un devis ?",
             "<p>Oui. Le devis est en général gratuit, mais il peut être payant s'il nécessite un déplacement ou une étude particulière. L'entreprise doit vous prévenir de son caractère payant avant de l'établir, et le devis doit l'indiquer.</p>"),
            ("Un devis signé engage-t-il définitivement ?",
             "<p>Un devis signé par les deux parties vaut contrat. Vous pouvez toutefois vous rétracter sous 14 jours s'il a été signé à distance ou après un démarchage à domicile (hors travaux d'urgence). Si vous avez versé des arrhes, vous pouvez renoncer en les perdant ; un acompte, lui, engage fermement.</p>"),
            ("Que faire si le devis ne mentionne pas l'assurance décennale ?",
             "<p>Demandez à l'entreprise de compléter le devis avec son assurance professionnelle, les coordonnées de l'assureur et la couverture géographique, et réclamez l'attestation d'assurance en cours de validité avant de signer.</p>"),
            ("Faut-il plusieurs devis pour des travaux ?",
             "<p>Ce n'est pas obligatoire pour un particulier, mais c'est conseillé pour un chantier important. Comparez des devis établis sur le même descriptif, avec les mêmes quantités et les mêmes niveaux de finition.</p>"),
        ],
        "sources": [
            ("Service-Public — Doit-on signer un devis ou un contrat avant de faire réaliser des travaux dans son logement ?", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2533"),
            ("Service-Public — Devis obligatoire : activités concernées", "https://www.service-public.gouv.fr/particuliers/vosdroits/F31144"),
            ("Entreprendre.Service-Public — Documents commerciaux d'une entreprise individuelle", "https://entreprendre.service-public.gouv.fr/vosdroits/F37370"),
        ],
    },
    {
        "slug": "travaux-logement-loue-droits-bailleur",
        "title": "Travaux dans un logement loué : droits du bailleur",
        "h1": "Travaux dans un logement loué : ce que le bailleur peut faire, et comment s'y prendre",
        "description": "Travaux dans un logement loué : lesquels le bailleur peut imposer, comment prévenir le locataire, jours interdits, baisse de loyer et bon moment pour rénover.",
        "date": "2026-12-03",
        "category": "Vendre / louer",
        "read": 6,
        "guide": "revetement-de-sol-parquet-stratifie-vinyle-carrelage",
        "image": "/img/og/travaux-logement-loue-droits-bailleur.jpg",
        "answer": """<p>Le bailleur peut réaliser des <strong>travaux dans un logement loué</strong> : entretien, mise aux normes de décence, amélioration ou rénovation énergétique, et le locataire doit lui laisser l'accès. Il doit d'abord lui remettre une notification écrite (nature et modalités des travaux), ne pas intervenir les samedis, dimanches et jours fériés sans son accord exprès, et baisser le loyer si les travaux durent plus de 21 jours.</p>""",
        "body": """<p>Une fenêtre qui ferme mal, une salle de bains à reprendre, une isolation à faire avant que le DPE ne bloque la relocation : à Paris et en Île-de-France, beaucoup de propriétaires se demandent s'ils peuvent lancer des <strong>travaux dans un logement loué</strong> sans attendre le départ du locataire. La réponse est oui, à condition de respecter la loi du 6 juillet 1989 et quelques règles de forme. Voici l'essentiel, d'après la fiche {{lien:Service-Public travaux bailleur|Service-Public sur les travaux à la charge du propriétaire}} et l'{{lien:Légifrance loi 1989 article 7|article 7 de la loi de 1989}}, vérifiés en décembre 2026.</p>

<h2>Quels travaux le bailleur peut-il faire pendant le bail ?</h2>
<p>Le locataire doit permettre l'accès au logement pour la préparation et l'exécution de plusieurs catégories de travaux :</p>
<ul>
<li><strong>l'entretien normal et le maintien en état</strong> du logement (un volet défectueux, une installation vétuste) ;</li>
<li><strong>les travaux de décence</strong>, nécessaires pour que le logement respecte les critères du logement décent ;</li>
<li><strong>l'amélioration</strong> des parties communes ou des parties privatives de l'immeuble ;</li>
<li><strong>l'amélioration de la performance énergétique</strong>, par exemple l'isolation ou le remplacement de fenêtres.</li>
</ul>
<p>À l'inverse, les réparations locatives (menu entretien courant) restent à la charge du locataire, et le bailleur ne paie pas les dégâts causés par la faute de celui-ci. Les réparations dues à la vétusté ou à la force majeure restent, elles, à la charge du propriétaire.</p>

<h2>Comment prévenir le locataire ?</h2>
<p>Avant le début du chantier, le bailleur remet au locataire une <strong>notification de travaux</strong>, en main propre ou par lettre recommandée avec accusé de réception. Elle précise :</p>
<ul>
<li>la nature des travaux : amélioration recherchée, caractère urgent, gain de performance énergétique visé ;</li>
<li>les modalités : date de début, durée prévue, besoin d'accès au logement.</li>
</ul>
<p>Dans la pratique, une notification claire évite la plupart des litiges. Joindre le devis ou un planning de l'entreprise, indiquer les pièces concernées et prévoir comment le locataire pourra continuer à cuisiner ou se laver aide à faire accepter le chantier.</p>

<h2>Jours interdits, baisse de loyer et travaux abusifs</h2>
<p>La loi pose trois garde-fous en faveur de l'occupant :</p>
<ul>
<li><strong>Pas de travaux les samedis, dimanches et jours fériés</strong> sans l'accord exprès du locataire.</li>
<li><strong>Une baisse de loyer</strong> proportionnelle à la durée des travaux lorsqu'ils durent plus de 21 jours.</li>
<li><strong>Un recours contre les abus</strong> : si les travaux sont abusifs ou vexatoires, ne correspondent pas à la notification ou rendent le logement impossible ou dangereux à utiliser, le locataire peut demander au juge des contentieux de la protection de les interrompre ou de les interdire. Des dommages et intérêts pour trouble de jouissance sont possibles, et le bail peut être résilié si des réparations urgentes rendent le logement inhabitable.</li>
</ul>
<p>Pour un bailleur, ces règles plaident pour un chantier bien préparé : matériaux commandés à l'avance, corps de métier enchaînés sans temps mort, durée annoncée réaliste.</p>

<h2>Pendant le bail ou entre deux locataires ?</h2>
<p>Une petite intervention (remplacement d'un équipement, reprise d'une fenêtre) se fait sans difficulté en site occupé. Pour une rénovation plus lourde, cuisine, salle de bains, sols ou isolation par l'intérieur, la période entre deux locations reste en général la plus simple : logement vide, pas de notification ni de baisse de loyer, et un chantier qui avance plus vite.</p>
<p>C'est aussi le bon moment pour repenser les finitions qui s'usent le plus vite en location : un sol résistant (voir le <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">comparatif parquet, stratifié, vinyle et carrelage</a>) et une peinture lessivable dans les pièces de passage. Si le logement est en copropriété et que les travaux touchent aux parties communes ou à l'aspect extérieur (fenêtres, façade), pensez à l'autorisation de l'assemblée générale, détaillée dans l'article sur les <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété</a>.</p>

<h2>Et si c'est le locataire qui réclame des travaux ?</h2>
<p>Quand un locataire signale un problème qui relève du propriétaire, il doit continuer à payer son loyer. Il avertit d'abord le bailleur, puis le met en demeure par lettre recommandée. Faute de réponse dans les deux mois, il peut saisir la commission départementale de conciliation ou un conciliateur de justice, puis le juge, qui peut obliger le propriétaire à faire les travaux ou autoriser le locataire à les faire et à se faire rembourser.</p>
<p>Le bail peut aussi contenir une <strong>clause travaux</strong> lorsque le logement n'est pas en bon état d'usage à l'entrée : le locataire réalise certains travaux aux frais du propriétaire, déduits du loyer. La clause précise la nature des travaux, les modalités de déduction, sa durée et le dédommagement en cas de départ anticipé ; elle ne peut pas porter sur les travaux de décence.</p>

<h2>Préparer un chantier en site occupé</h2>
<p>Quelques réflexes facilitent les choses pour tout le monde :</p>
<ul>
<li>vérifier l'<a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale de l'entreprise</a> avant de signer le devis ;</li>
<li>faire chiffrer les travaux par lots, pour pouvoir étaler les interventions si le locataire reste en place ;</li>
<li>pour des travaux énergétiques, faire refaire le DPE ensuite, puisque l'étiquette conditionne la possibilité de relouer (voir la {{lien:Service-Public DPE|fiche DPE de Service-Public}}) ;</li>
<li>en cas de doute sur un point juridique (hausse de loyer après travaux, zone tendue, litige), interroger l'{{lien:ANIL|ADIL de votre département}}, qui renseigne gratuitement.</li>
</ul>
<p>Vous préparez la rénovation d'un appartement loué, ou d'un logement qui se libère bientôt à Paris ? Décrivez le logement, la date de départ ou les contraintes d'occupation dans une <a href="/contact.html">demande de devis</a> : le chantier pourra être organisé lot par lot ou entre deux locations, avec un planning détaillé à remettre au locataire. Voir aussi la page <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>.</p>""",
        "faq": [
            ("Le locataire peut-il refuser l'accès pour des travaux ?",
             "<p>Non, s'il s'agit de travaux d'entretien, de décence, d'amélioration ou de performance énergétique notifiés au préalable : la loi l'oblige à permettre l'accès, hors samedis, dimanches et jours fériés sauf accord exprès. Il peut en revanche saisir le juge si les travaux sont abusifs, vexatoires ou non conformes à la notification.</p>"),
            ("À partir de quand le loyer doit-il baisser pendant des travaux ?",
             "<p>Lorsque les travaux durent plus de 21 jours, le loyer est réduit en proportion de leur durée. En cas de désaccord sur le montant, la commission départementale de conciliation ou un conciliateur de justice peuvent être saisis.</p>"),
            ("Quelle forme doit prendre la notification de travaux ?",
             "<p>Un écrit remis en main propre ou envoyé par lettre recommandée avec accusé de réception, avant le début des travaux, qui indique leur nature et leurs modalités : date de début, durée, besoin d'accès au logement.</p>"),
            ("Le bailleur peut-il augmenter le loyer après des travaux ?",
             "<p>Seulement dans les cas prévus par la loi (clause du bail, renouvellement), et les règles sont plus strictes dans les zones tendues comme Paris et une grande partie de l'Île-de-France. Avant toute hausse, renseignez-vous auprès de l'ADIL de votre département.</p>"),
        ],
        "sources": [
            ("Service-Public — Bail d'habitation : travaux à la charge du propriétaire (bailleur)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F31299"),
            ("Légifrance — Article 7 de la loi n° 89-462 du 6 juillet 1989", "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051748585"),
            ("Service-Public — Diagnostic de performance énergétique (DPE)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F16096"),
        ],
    },
    {
        "slug": "fonds-de-travaux-copropriete-comment-ca-marche",
        "title": "Fonds de travaux en copropriété : comment ça marche ?",
        "h1": "Fonds de travaux en copropriété : comment ça marche, et que devient-il à la vente ?",
        "description": "Fonds de travaux en copropriété : qui est concerné, cotisation minimale, usage, lien avec le plan pluriannuel et ce qu'il devient quand vous vendez votre lot.",
        "date": "2026-12-02",
        "category": "Copropriété",
        "read": 6,
        "guide": None,
        "image": "/img/og/fonds-de-travaux-copropriete-comment-ca-marche.jpg",
        "answer": """<p>Le <strong>fonds de travaux en copropriété</strong> est une épargne obligatoire du syndicat des copropriétaires, alimentée chaque année par une cotisation d'au moins 5 % du budget prévisionnel (et au moins 2,5 % du montant des travaux du plan pluriannuel lorsqu'un plan a été adopté). Il sert à financer les gros travaux, pas l'entretien courant. Quand vous vendez, les sommes versées restent à la copropriété, sauf accord avec l'acheteur prévu dans l'acte.</p>""",
        "body": """<p>Dans un immeuble parisien, ravalement, toiture, colonnes d'eau ou isolation finissent toujours par arriver à l'ordre du jour. Le fonds de travaux en copropriété a été créé pour que ces dépenses ne tombent pas d'un coup. Voici comment il fonctionne, d'après les fiches {{lien:Service-Public fonds de travaux|Service-Public}} vérifiées en 2026, et ce qu'il change concrètement pour un copropriétaire qui rénove, achète ou vend.</p>

<h2>Quelles copropriétés doivent avoir un fonds de travaux ?</h2>
<p>Toutes les copropriétés d'immeubles à destination totale ou partielle d'habitation sont concernées, quel que soit leur nombre de lots. L'obligation s'est étendue par étapes : depuis 2023 pour les plus de 200 lots, depuis 2024 pour celles de 51 à 200 lots, et depuis le 1<sup>er</sup> janvier 2025 pour celles jusqu'à 50 lots.</p>
<p>Seule exception de principe : un immeuble neuf. Le fonds doit être constitué à l'issue d'une période de dix ans à compter de la réception des travaux de construction.</p>
<p>La création du fonds n'a pas à être votée, puisqu'elle est imposée par la loi. L'assemblée générale vote en revanche, une fois, l'ouverture d'un compte bancaire séparé au nom du syndicat, puis, chaque année, le montant de la cotisation.</p>

<h2>Combien faut-il cotiser ?</h2>
<p>La loi fixe un plancher, calculé sur des montants propres à chaque immeuble :</p>
<ul>
<li><strong>sans plan pluriannuel de travaux adopté</strong> : au moins 5 % du budget prévisionnel de la copropriété ;</li>
<li><strong>avec un plan adopté</strong> : au moins 2,5 % du montant des travaux prévus au plan, et au moins 5 % du budget prévisionnel.</li>
</ul>
<p>L'assemblée générale peut voter davantage, à la majorité absolue (article 25 de la loi de 1965) ; si la résolution recueille au moins un tiers des voix sans être adoptée, un second vote immédiat à la majorité simple est possible. Elle peut aussi suspendre les cotisations quand le fonds dépasse le montant du budget prévisionnel, ou dépasse de 50 % le montant des travaux prévus au plan.</p>
<p>Chaque copropriétaire paie selon sa quote-part de charges communes, qu'il habite l'immeuble ou le loue. Votre part réelle dépend donc du budget de votre immeuble et de vos tantièmes : c'est le syndic qui peut vous la donner, appel de fonds à l'appui.</p>

<h2>À quoi sert l'argent, et à quoi il ne sert pas</h2>
<p>Le fonds finance les dépenses qui sortent du budget courant :</p>
<ul>
<li>les travaux imposés par la réglementation ou votés en assemblée générale ;</li>
<li>l'élaboration du plan pluriannuel de travaux et, le cas échéant, du diagnostic technique global ;</li>
<li>les travaux prévus au plan adopté ;</li>
<li>les travaux urgents décidés par le syndic pour la sauvegarde de l'immeuble, et les travaux de sauvegarde, de santé, de sécurité ou d'économies d'énergie non prévus au plan.</li>
</ul>
<p>Il ne paie pas l'entretien courant (ménage des parties communes, petites réparations, contrats d'entretien), qui relève du budget prévisionnel. L'argent est placé sur un compte rémunéré au nom du syndicat, et les intérêts lui restent acquis.</p>

<h2>Le lien avec le plan pluriannuel de travaux</h2>
<p>Depuis le 1<sup>er</sup> janvier 2025, les copropriétés d'habitation de plus de quinze ans doivent en principe faire établir un projet de {{lien:Service-Public plan pluriannuel|plan pluriannuel de travaux}} par un professionnel qualifié : liste des travaux nécessaires sur dix ans, estimation de la performance énergétique visée, coût sommaire, hiérarchie et échéancier. Une dispense est possible si un diagnostic technique global ne fait apparaître aucun besoin de travaux sur dix ans.</p>
<p>Une fois adopté par l'assemblée générale, ce plan devient la feuille de route de l'immeuble, et le fonds de travaux sa caisse. Chaque chantier du plan reste ensuite soumis à un vote sur sa réalisation et son financement. Pour un copropriétaire, c'est un document précieux : il dit quels travaux communs sont prévus, et quand.</p>

<h2>Que devient le fonds quand vous vendez votre lot ?</h2>
<p>Les cotisations versées sont attachées au lot et appartiennent définitivement au syndicat. Le vendeur ne peut donc pas les récupérer auprès de la copropriété. Vendeur et acheteur peuvent toutefois convenir, dans l'acte de vente, que l'acheteur rembourse au vendeur la part non encore utilisée ; cette somme s'ajoute alors au prix.</p>
<p>Côté acheteur, la loi impose de lui transmettre dès la promesse de vente, selon l'{{lien:Légifrance L721-2|article L721-2 du code de la construction et de l'habitation}}, le montant de la part du fonds rattachée au lot, la dernière cotisation versée par le vendeur, ainsi que le plan pluriannuel adopté ou, à défaut, son projet. Ces documents s'ajoutent aux <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>. Un fonds bien alimenté et un plan clair rassurent ; un ravalement imminent sans réserve suffisante mérite d'être anticipé dans la négociation.</p>

<h2>Ce que cela change pour vos propres travaux</h2>
<p>Le fonds de travaux concerne les parties communes. Vos travaux privatifs (cuisine, salle de bains, sols, peinture) restent à votre charge et, pour la plupart, sans vote de l'assemblée générale ; les règles sont détaillées dans notre article sur les <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété et l'autorisation de l'AG</a>.</p>
<p>Notre conseil : avant de lancer une <a href="/renovation-appartement-paris.html">rénovation d'appartement</a>, lisez le plan pluriannuel de votre immeuble. Si le remplacement des colonnes ou des fenêtres communes est prévu dans deux ans, mieux vaut caler votre salle de bains ou vos menuiseries sur ce calendrier que de refaire deux fois. Nous pouvons vous aider à organiser votre chantier autour de ces échéances : décrivez votre projet dans une <a href="/contact.html">demande de devis</a>. Pour une question juridique sur votre copropriété, l'{{lien:ANIL|ADIL de votre département}} renseigne gratuitement.</p>""",
        "faq": [
            ("Le fonds de travaux est-il obligatoire dans une petite copropriété ?",
             "<p>Oui. Depuis le 1<sup>er</sup> janvier 2025, l'obligation s'applique aux copropriétés à destination totale ou partielle d'habitation quel que soit leur nombre de lots, une fois passés dix ans après la réception de l'immeuble.</p>"),
            ("Peut-on récupérer sa part du fonds de travaux en vendant ?",
             "<p>Pas auprès de la copropriété : les sommes restent au syndicat. Vendeur et acheteur peuvent en revanche prévoir dans l'acte que l'acheteur rembourse la part non utilisée, en plus du prix.</p>"),
            ("Le fonds de travaux peut-il payer l'entretien courant ?",
             "<p>Non. L'entretien courant est financé par le budget prévisionnel. Le fonds est réservé aux travaux hors budget : travaux votés ou imposés, plan pluriannuel, travaux urgents de sauvegarde.</p>"),
            ("Que se passe-t-il si la copropriété ne cotise pas assez ?",
             "<p>La loi ne prévoit pas de sanction directe. Un copropriétaire peut contester la décision devant le tribunal judiciaire, ou demander au syndic d'inscrire la question à l'ordre du jour ; un avocat est alors recommandé.</p>"),
        ],
        "sources": [
            ("Service-Public — Fonds de travaux mis en place dans les copropriétés", "https://www.service-public.gouv.fr/particuliers/vosdroits/F34026"),
            ("Service-Public — Plan pluriannuel de travaux (PPT) dans les copropriétés", "https://www.service-public.gouv.fr/particuliers/vosdroits/F36760"),
            ("Légifrance — Article L721-2 du code de la construction et de l'habitation", "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043977384"),
        ],
    },
    {
        "slug": "ampoule-led-comment-choisir-lumens-kelvins",
        "title": "Ampoule LED : comment choisir lumens, kelvins et culot",
        "h1": "Ampoule LED : comment choisir lumens, kelvins et culot, pièce par pièce",
        "description": "Ampoule LED : comment choisir les lumens, la température de couleur en kelvins, le culot et la classe énergie, pièce par pièce, pour bien éclairer chez vous.",
        "date": "2026-12-01",
        "category": "Décoration",
        "read": 6,
        "guide": "finition-peinture-mate-velours-satinee-brillante",
        "image": "/img/og/ampoule-led-comment-choisir-lumens-kelvins.jpg",
        "answer": """<p>Pour choisir une <strong>ampoule LED</strong>, on ne raisonne plus en watts mais en <strong>lumens</strong> (la quantité de lumière), puis on choisit la <strong>température de couleur</strong> en kelvins : sous 3 000 K pour une lumière chaude dans le salon et les chambres, au-delà de 4 000 K pour une lumière plus froide et dynamique. Il reste à vérifier le <strong>culot</strong> du luminaire et la classe énergie, de A à G, sur l'emballage.</p>""",
        "body": """<p>Dans un appartement parisien, souvent sur cour ou au rez-de-chaussée, l'éclairage artificiel fait autant pour l'ambiance que la peinture ou le sol. Or, depuis la fin des ampoules à incandescence et halogènes, choisir une ampoule LED demande de lire l'emballage autrement. Voici la méthode que nous appliquons sur nos chantiers, appuyée sur les {{lien:ADEME éclairage|conseils de l'ADEME pour bien choisir son éclairage}}.</p>

<h2>Lumens, pas watts : la bonne unité pour choisir une ampoule LED</h2>
<p>Les watts mesurent une consommation, pas une luminosité. Pour une LED, c'est le nombre de <strong>lumens</strong> qui compte : plus il est élevé, plus l'ampoule éclaire. L'ADEME rappelle qu'il est inutile d'équiper tout le logement avec la même luminosité :</p>
<ul>
<li><strong>Cuisine, bureau, plan de travail</strong> : un très bon éclairage, car on y fait des gestes de précision.</li>
<li><strong>Plafonniers des pièces de vie</strong> : un éclairage moyen à fort.</li>
<li><strong>Lecture ou travail</strong> : un éclairage moyen, de préférence avec une ampoule dépolie, sans regarder les LED directement.</li>
<li><strong>Chevet, coin télévision</strong> : un appoint plus doux suffit.</li>
<li><strong>Couloirs, escaliers</strong> : les LED éclairent tout de suite à pleine puissance, elles conviennent donc aux lieux de passage.</li>
</ul>
<p>Pensez aussi aux murs : un mur ou un abat-jour sombre absorbe la lumière et oblige à prendre des ampoules plus puissantes, donc plus gourmandes. Des murs clairs, avec une finition adaptée (voir notre guide <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">mate, velours, satinée ou brillante</a>), font une partie du travail.</p>

<h2>Température de couleur : des kelvins pour l'ambiance</h2>
<p>La température de couleur s'exprime en <strong>kelvins (K)</strong>. Selon l'ADEME, plus elle est basse, plus la lumière tire vers le jaune chaud et reposant (moins de 3 000 K), proche des anciennes ampoules : c'est l'idéal pour une chambre ou un salon. Plus elle est élevée, plus elle tend vers le bleu (plus de 4 000 K) et crée une ambiance dynamique, adaptée à une cuisine ou une salle de bains.</p>
<p>Un conseil d'atelier : gardez <strong>la même température de couleur dans une même pièce</strong>. Un plafonnier froid à côté d'une lampe chaude donne un éclairage incohérent, qui fait paraître les murs de deux couleurs différentes. Testez aussi votre future teinte de peinture sous l'ampoule que vous allez réellement utiliser : un blanc cassé ne rend pas pareil sous une lumière chaude et sous une lumière froide.</p>

<h2>Lumière bleue : ce que recommande l'ANSES</h2>
<p>L'ANSES a confirmé la toxicité de la lumière bleue pour la rétine et ses effets sur le sommeil en cas d'exposition le soir. Elle précise toutefois que les éclairages domestiques à LED de type « <strong>blanc chaud</strong> » ne se distinguent pas des éclairages traditionnels et présentent un faible risque. Elle recommande de <strong>privilégier le blanc chaud (moins de 3 000 K)</strong> pour l'éclairage de la maison, et de limiter les écrans avant le coucher, surtout pour les enfants ({{lien:Santé.fr LED lumière bleue|recommandations de l'ANSES sur Santé.fr}}). En pratique : réservez les teintes froides aux pièces de travail et gardez du blanc chaud dans les chambres et le séjour.</p>

<h2>Le culot : la vérification à faire avant d'acheter</h2>
<p>Rien de plus frustrant qu'une ampoule qui ne rentre pas. Regardez la référence du culot sur l'ancienne ampoule ou sur le luminaire. Les plus courants, d'après l'ADEME :</p>
<ul>
<li><strong>E27</strong> : grosse vis (27 mm) ; <strong>E14</strong> : vis étroite (14 mm) ;</li>
<li><strong>B22</strong> : baïonnette (22 mm) ;</li>
<li><strong>GU10</strong> : broches, pour les spots en 230 V ; <strong>GU5.3</strong> : broches, pour les spots basse tension (12 V).</li>
</ul>
<p>En rénovation, choisir des luminaires aux culots standards facilite les remplacements.</p>

<h2>Étiquette énergie et emballage : ce qu'il faut lire</h2>
<p>Les ampoules sont classées sur l'<strong>étiquette énergie de A à G</strong>, A étant la plus efficace. L'échelle a été revue par l'Union européenne pour remplacer l'ancienne, de A+++ à D : il y a donc moins de produits en A, ce qui est normal. L'étiquette indique aussi la consommation pour 1 000 heures d'utilisation. L'emballage doit mentionner le culot, la classe énergétique, les lumens, la durée de vie et la puissance en watts.</p>
<p>Deux nuances utiles. La <strong>durée de vie</strong> affichée est une moyenne dans des conditions données, pas une garantie : une ampoule peut durer moins. Et si votre luminaire est équipé d'un variateur, vérifiez que l'ampoule est indiquée comme <strong>variable</strong> (dimmable) sur l'emballage. L'ADEME rappelle aussi que les LED chauffent peu mais doivent pouvoir refroidir : un luminaire trop fermé les use plus vite. En fin de vie, une LED se rapporte en magasin ou en déchèterie pour être recyclée.</p>

<h2>Comment nous pouvons vous aider</h2>
<p>Un éclairage réussi se pense dès les plans : emplacement des points lumineux, spots, appliques, interrupteurs et variateurs, en lien avec les couleurs et les matériaux. C'est ce que nous faisons dans nos projets de <a href="/design-interieur-paris.html">design intérieur</a> et de <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>. Et si vous préparez une vente, la lumière compte aussi pour les <a href="/journal/annonce-immobiliere-mentions-obligatoires-photos.html">photos de l'annonce</a>. Pour un projet, décrivez-nous votre logement via une <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Combien de lumens faut-il pour une pièce ?",
             "<p>Cela dépend de l'usage : il faut un éclairage fort là où l'on fait des gestes précis (cuisine, bureau), moyen à fort pour le plafonnier d'une pièce de vie, plus doux pour un chevet. La couleur des murs compte aussi : des murs sombres demandent plus de lumens. Le nombre de lumens est indiqué sur l'emballage.</p>"),
            ("Quelle température de couleur choisir pour une chambre ?",
             "<p>Un blanc chaud, sous 3 000 K. L'ADEME le conseille pour les chambres et le salon, et l'ANSES recommande de privilégier ce type d'éclairage à la maison pour limiter l'exposition à la lumière riche en bleu.</p>"),
            ("Quelle est la différence entre un culot E27 et E14 ?",
             "<p>Ce sont deux culots à vis : E27 correspond à une grosse vis de 27 mm de diamètre, E14 à une vis étroite de 14 mm. Le B22 est un culot à baïonnette, et GU10 ou GU5.3 sont des culots à broches pour spots.</p>"),
            ("Pourquoi trouve-t-on peu d'ampoules classées A ?",
             "<p>Parce que l'étiquette énergie a été refondue avec une échelle de A à G plus exigeante, qui remplace l'ancienne échelle A+++ à D. Elle laisse de la marge pour les progrès techniques à venir.</p>"),
        ],
        "sources": [
            ("ADEME — 10 conseils pour bien choisir son éclairage", "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/meubler-equiper/bien-choisir-eclairage"),
            ("Santé.fr (ANSES) — LED : les recommandations pour limiter l'exposition à la lumière bleue", "https://www.sante.fr/led-les-recommandations-de-lanses-pour-limiter-lexposition-la-lumiere-bleue"),
        ],
    },
    {
        "slug": "annonce-immobiliere-mentions-obligatoires-photos",
        "title": "Annonce immobilière : mentions obligatoires et photos",
        "h1": "Annonce immobilière : les mentions obligatoires et des photos qui donnent envie de visiter",
        "description": "Annonce immobilière de vente : prix et honoraires, DPE, dépenses d'énergie, copropriété, Géorisques… les mentions obligatoires, puis comment préparer les photos.",
        "date": "2026-11-30",
        "category": "Home staging",
        "read": 6,
        "guide": "finition-peinture-mate-velours-satinee-brillante",
        "image": "/img/og/annonce-immobiliere-mentions-obligatoires-photos.jpg",
        "answer": """<p>Une <strong>annonce immobilière</strong> de vente doit notamment afficher le prix et les honoraires selon des règles précises, les classes énergie et climat du DPE, l'estimation des dépenses annuelles d'énergie, un renvoi vers Géorisques et, pour un appartement, les informations sur la copropriété. Les photos ne sont pas obligatoires, mais ce sont elles qui déclenchent la visite : elles doivent montrer le bien tel qu'il est, simplement sous son meilleur jour.</p>""",
        "body": """<p>Sur les portails, une annonce immobilière se lit en quelques secondes : les photos d'abord, puis le prix, la surface et l'étiquette énergie. Avant de soigner la mise en scène, il faut donc que le texte soit complet et conforme. Voici les mentions que liste {{lien:Service-Public annonce vente|la fiche officielle de Service-Public}}, puis notre méthode pour préparer un appartement avant la séance photo.</p>

<h2>Prix et honoraires : un affichage encadré</h2>
<p>Quand le bien est vendu par un professionnel, l'annonce doit indiquer clairement qui paie les honoraires. S'ils sont <strong>à la charge de l'acheteur</strong>, elle affiche le prix honoraires inclus, le prix hors honoraires et le montant des honoraires en pourcentage. S'ils sont <strong>à la charge du vendeur</strong>, elle affiche le prix de vente honoraires inclus et le précise. L'agence doit aussi faire figurer ses références d'immatriculation (numéro SIREN notamment). L'annonce mentionne enfin la situation géographique, la superficie et la composition du logement.</p>

<h2>DPE : classes énergie et climat, dépenses d'énergie</h2>
<p>Pour un logement soumis au DPE, l'annonce affiche la <strong>classe énergie</strong> (de A à G) et la <strong>classe climat</strong> (émissions de gaz à effet de serre), de façon lisible et en couleur, comme le rappelle l'{{lien:ANIL mentions DPE annonces|ANIL}}. Elle indique aussi l'<strong>estimation du montant annuel des dépenses d'énergie</strong> pour un usage standard, telle qu'elle figure sur le DPE, avec l'année de référence des prix de l'énergie utilisés. Pour un logement classé F ou G, la mention « <strong>logement à consommation énergétique excessive</strong> » est obligatoire.</p>
<p>Conséquence pratique : le DPE doit être réalisé <em>avant</em> la mise en ligne de l'annonce, pas au moment du compromis. Il fait partie du dossier de <a href="/journal/diagnostics-obligatoires-vente-appartement.html">diagnostics obligatoires pour vendre un appartement</a>, que vous avez intérêt à lancer dès la décision de vendre. Les règles d'affichage évoluent régulièrement : la fiche {{lien:Service-Public DPE|Service-Public sur le DPE}} fait foi.</p>

<h2>Risques et copropriété : les mentions souvent oubliées</h2>
<p>Toute annonce de vente doit indiquer que les informations sur les risques auxquels le bien est exposé sont disponibles sur le site {{lien:Géorisques}}, avec l'adresse du site. Pour un lot en copropriété, ce qui est le cas de la plupart des appartements parisiens, l'annonce précise en outre :</p>
<ul>
<li>que le bien est soumis au statut de la copropriété ;</li>
<li>le nombre de lots de la copropriété ;</li>
<li>le montant moyen annuel des charges payées par le vendeur ;</li>
<li>le cas échéant, les procédures en cours liées aux difficultés de la copropriété (plan de sauvegarde, par exemple).</li>
</ul>
<p>Ces informations se trouvent dans les documents du syndic (appels de charges, procès-verbaux d'assemblée générale). Rassemblez-les tôt : ce sont aussi celles que les acheteurs demanderont en visite.</p>

<h2>Annonce trompeuse : ce qu'il faut éviter</h2>
<p>Service-Public rappelle qu'une annonce peut constituer une <strong>pratique commerciale trompeuse</strong> si elle induit en erreur sur les caractéristiques du bien, une infraction pénale prévue par le Code de la consommation. Cela vaut pour le texte comme pour les images : une photo retouchée qui efface une fissure, ajoute une vue ou agrandit artificiellement une pièce trompe l'acheteur, et la visite le révèle de toute façon. Le home staging consiste à <strong>désencombrer, réparer et mettre en valeur</strong>, jamais à maquiller. Si un rendu de projet ou un mobilier virtuel est utilisé, il doit être présenté comme tel.</p>

<h2>Préparer l'appartement avant les photos</h2>
<p>Les photos ne figurent pas parmi les mentions obligatoires, mais elles conditionnent le nombre de visites. Notre méthode, avant chaque séance :</p>
<ul>
<li><strong>Désencombrer</strong> : retirer objets personnels, photos de famille, accumulation sur les plans de travail et dans la salle de bains. Une pièce dégagée paraît plus grande, sans aucune retouche.</li>
<li><strong>Réparer les petits défauts</strong> : trous de chevilles, joints noircis, ampoules grillées, poignées qui tiennent mal. Ce sont les détails qui inquiètent un acheteur.</li>
<li><strong>Neutraliser les murs</strong> si besoin : une teinte claire et une finition mate ou velours évitent les reflets sur les photos (voir notre guide <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">mate, velours, satinée ou brillante</a>).</li>
<li><strong>Soigner la lumière</strong> : ouvrir rideaux et volets, photographier aux heures où le logement est le mieux éclairé, allumer les lampes pour éviter les coins sombres.</li>
<li><strong>Donner une fonction à chaque pièce</strong> : une pièce vide ou un « débarras » se lit mal en photo ; un mobilier simple aide à comprendre les volumes.</li>
</ul>
<p>Les photos doivent ensuite couvrir toutes les pièces principales, dans un ordre logique, et refléter fidèlement l'état du logement.</p>

<h2>Comment nous pouvons vous aider</h2>
<p>Préparer un bien pour l'annonce mêle petits travaux, mise en scène et prise de vue. C'est précisément l'objet de notre <a href="/home-staging-paris.html">home staging à Paris</a> et de nos <a href="/photos-immobilieres-paris.html">photos immobilières</a> : nos artisans font la remise en état, puis nous mettons en scène et photographions le bien. Si des travaux plus importants sont envisagés, pensez aux règles de la <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">copropriété</a>. Pour un appartement à préparer, décrivez-nous le bien via une <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("La classe énergie doit-elle figurer dans une annonce de vente ?",
             "<p>Oui, pour les logements soumis au DPE : l'annonce affiche la classe énergie et la classe climat, ainsi que l'estimation des dépenses annuelles d'énergie avec l'année de référence des prix. Un logement classé F ou G doit porter la mention « logement à consommation énergétique excessive ».</p>"),
            ("Un particulier qui vend seul doit-il respecter ces mentions ?",
             "<p>Les obligations liées au DPE et aux risques visent les annonces de vente de logements, qu'elles soient publiées par un professionnel ou non ; les règles d'affichage des honoraires et d'immatriculation concernent les professionnels. En cas de doute sur votre situation, l'ADIL de votre département peut vous renseigner gratuitement.</p>"),
            ("Quelles informations sur la copropriété faut-il indiquer ?",
             "<p>Le fait que le bien est en copropriété, le nombre de lots, le montant moyen annuel des charges payées par le vendeur et, le cas échéant, les procédures en cours liées aux difficultés de la copropriété.</p>"),
            ("Peut-on retoucher les photos d'une annonce immobilière ?",
             "<p>Corriger l'exposition ou la balance des couleurs est courant. En revanche, une retouche qui modifie les caractéristiques du bien (masquer un défaut, ajouter une vue, agrandir une pièce) peut constituer une pratique commerciale trompeuse.</p>"),
        ],
        "sources": [
            ("Service-Public — Que doit indiquer l'annonce d'une vente immobilière ?", "https://www.service-public.gouv.fr/particuliers/vosdroits/F32061"),
            ("Service-Public — Diagnostic de performance énergétique (DPE)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F16096"),
            ("ANIL — DPE : mentions obligatoires dans les annonces et les baux", "https://www.anil.org/aj-dpe-mentions-obligatoires-annonces-baux-immobiliers/"),
            ("Géorisques", "https://www.georisques.gouv.fr/"),
        ],
    },
    {
        "slug": "assurance-decennale-artisan-que-verifier",
        "title": "Assurance décennale d'un artisan : que vérifier ?",
        "h1": "Assurance décennale d'un artisan : que vérifier avant de signer ?",
        "description": "Assurance décennale d'un artisan : ce qu'elle couvre, l'attestation à exiger avec le devis, les 5 points à contrôler et le rôle de la dommages-ouvrage.",
        "date": "2026-11-29",
        "category": "Rénovation",
        "read": 6,
        "guide": None,
        "image": "/img/og/assurance-decennale-artisan-que-verifier.jpg",
        "answer": """<p>L'<strong>assurance décennale d'un artisan</strong> couvre pendant 10 ans après la réception des travaux les dommages graves qui menacent la solidité de l'ouvrage ou le rendent impropre à son usage. Le professionnel doit vous remettre son attestation d'assurance avant l'ouverture du chantier, jointe au devis et à la facture. Vérifiez surtout le nom de l'assuré, la période de validité et les activités couvertes.</p>""",
        "body": """<p>Avant de signer un devis de rénovation, la question de l'assurance décennale de l'artisan revient toujours, et à raison : c'est elle qui permet de faire réparer un désordre grave des années après la fin du chantier, même si l'entreprise a disparu. Encore faut-il que l'attestation corresponde vraiment à vos travaux. Voici ce qu'en disent {{lien:Service-Public garantie décennale|la fiche officielle de Service-Public}} et l'Institut national de la consommation, et comment nous le lisons au quotidien.</p>

<h2>Ce que couvre la garantie décennale</h2>
<p>La garantie décennale concerne les constructions neuves, les extensions et aussi les <strong>travaux de rénovation d'un bâtiment existant</strong>. Elle vise les dommages qui compromettent la solidité de l'ouvrage ou le rendent impropre à sa destination, y compris lorsqu'ils touchent un élément d'équipement indissociable du bâti : canalisations, planchers, plafonds, chauffage central, huisseries, installation électrique encastrée. Elle court pendant <strong>10 ans à compter de la réception des travaux</strong>, c'est-à-dire du lendemain de la signature du procès-verbal de réception.</p>
<p>Elle ne couvre pas tout : un défaut esthétique, l'usure normale ou un manque d'entretien n'en relèvent pas. Et, point souvent ignoré, <strong>seuls les travaux déclarés dans le contrat d'assurance du constructeur sont couverts</strong>. Un plombier assuré pour la plomberie ne l'est pas forcément pour abattre une cloison ou refaire une toiture.</p>

<h2>L'attestation : quand et comment l'obtenir</h2>
<p>Tout constructeur professionnel lié à vous par un contrat (entreprise générale, artisan, auto-entrepreneur, architecte, maître d'œuvre…) doit être assuré avant le démarrage des travaux. Service-Public précise que l'attestation d'assurance de responsabilité civile décennale <strong>doit être jointe aux devis et à la facture</strong>. Si elle manque, demandez-la par écrit avant de signer : un professionnel sérieux l'envoie sans difficulté.</p>
<p>Les sous-traitants n'ont pas de lien direct avec vous et sont exclus du champ de la garantie décennale à votre égard : c'est l'entreprise avec laquelle vous signez qui en répond. Demandez donc l'attestation de chaque entreprise avec laquelle vous contractez directement.</p>

<h2>Les 5 points à contrôler sur l'attestation</h2>
<p>L'{{lien:INC attestation assurance|Institut national de la consommation}} recommande de vérifier :</p>
<ul>
<li><strong>le nom de l'assuré</strong> : c'est la même société que celle qui a établi le devis et réalisera les travaux ;</li>
<li><strong>la période de validité</strong> : l'attestation doit couvrir la date d'ouverture du chantier, pas seulement la date du devis ;</li>
<li><strong>les activités couvertes</strong> : chaque type de travaux prévu (maçonnerie, plomberie, électricité, menuiserie…) doit y figurer ;</li>
<li><strong>les plafonds de garantie</strong>, lorsqu'ils sont indiqués, au regard de l'ampleur du chantier ;</li>
<li><strong>l'assureur lui-même</strong> : son immatriculation peut se vérifier sur le registre de l'{{lien:ORIAS|ORIAS}}. En cas de doute sur l'authenticité du document, l'assureur dont les coordonnées figurent sur l'attestation peut vous le confirmer.</li>
</ul>
<p>Conservez l'attestation avec le devis signé, le procès-verbal de réception et les factures : ce sont les pièces qu'on vous demandera en cas de sinistre, ou lors de la vente du logement.</p>

<h2>Décennale, parfait achèvement, biennale : trois garanties différentes</h2>
<p>Selon {{lien:Service-Public garanties après réception|Service-Public}}, trois garanties se succèdent après la réception :</p>
<ul>
<li>la <strong>garantie de parfait achèvement</strong>, 1 an : l'entreprise doit réparer les réserves notées au procès-verbal et les désordres signalés pendant la première année ;</li>
<li>la <strong>garantie de bon fonctionnement</strong>, 2 ans minimum : elle porte sur les équipements dissociables, comme un ballon d'eau chaude ;</li>
<li>la <strong>garantie décennale</strong>, 10 ans : les dommages graves décrits plus haut, non décelables à la réception.</li>
</ul>
<p>Dans tous les cas, le premier réflexe est un courrier recommandé à l'entreprise décrivant les désordres et fixant un délai de réparation. Si l'entreprise a fermé, la garantie reste mobilisable auprès de son assureur.</p>

<h2>Et l'assurance dommages-ouvrage ?</h2>
<p>La décennale est l'assurance de l'artisan. La {{lien:Service-Public dommages-ouvrage|dommages-ouvrage}} est celle du maître d'ouvrage : Service-Public indique qu'elle doit être souscrite avant l'ouverture d'un chantier de construction, d'extension ou de rénovation confié à une entreprise. Son intérêt : elle finance la réparation des dommages de nature décennale sans attendre qu'on établisse qui est responsable, puis se retourne contre les entreprises et leurs assureurs. En copropriété, c'est le syndic qui la souscrit pour les travaux votés sur les parties communes. Pour savoir si votre projet est concerné, la fiche officielle et l'{{lien:ANIL|ADIL de votre département}} sont les bons interlocuteurs.</p>

<h2>Notre conseil avant de signer</h2>
<p>Lisez l'attestation avant le prix : un devis attractif d'une entreprise mal assurée pour les travaux prévus n'est pas une économie. Listez les corps de métier de votre projet et cochez-les un à un sur l'attestation. Pensez aussi aux démarches qui se préparent en parallèle, comme l'<a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">accord de la copropriété</a> ou une <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable en mairie</a>. Pour une <a href="/renovation-appartement-paris.html">rénovation d'appartement à Paris</a>, nous joignons nos attestations à chaque devis : décrivez-nous votre projet via une <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Un artisan est-il obligé de fournir son attestation décennale ?",
             "<p>Oui. Le professionnel doit remettre l'attestation d'assurance de responsabilité civile décennale avant l'ouverture du chantier, et elle doit être jointe aux devis et à la facture.</p>"),
            ("La garantie décennale s'applique-t-elle à une rénovation d'appartement ?",
             "<p>Oui, elle concerne aussi les travaux de rénovation d'un bâtiment existant, dès lors que les dommages menacent la solidité de l'ouvrage ou le rendent impropre à son usage, y compris sur des équipements indissociables comme les canalisations encastrées.</p>"),
            ("Que faire si l'artisan a fermé son entreprise ?",
             "<p>La garantie décennale reste mobilisable auprès de l'assureur dont les coordonnées figurent sur l'attestation. Si vous ne les avez pas, le mandataire liquidateur de la procédure peut vous indiquer l'identité de l'assureur.</p>"),
            ("Quand commence la garantie décennale ?",
             "<p>Le lendemain de la signature du procès-verbal de réception des travaux, pour une durée de 10 ans. D'où l'importance de faire une réception écrite en fin de chantier.</p>"),
        ],
        "sources": [
            ("Service-Public — Garantie décennale des constructeurs", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2034"),
            ("Service-Public — Garanties après la réception des travaux", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2958"),
            ("Service-Public — Assurance dommages-ouvrage", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2032"),
            ("INC — Comment déchiffrer une attestation d'assurance construction ?", "https://www.inc-conso.fr/content/comment-dechiffrer-une-attestation-dassurance-construction"),
        ],
    },
    {
        "slug": "declaration-prealable-de-travaux-quand-la-deposer",
        "title": "Déclaration préalable de travaux : quand la déposer ?",
        "h1": "Déclaration préalable de travaux : quand est-elle obligatoire ?",
        "description": "Fenêtres, volets, façade, extension : quand la déclaration préalable de travaux est obligatoire, comment la déposer à Paris et quels délais prévoir.",
        "date": "2026-11-28",
        "category": "Aides & règles",
        "read": 6,
        "guide": None,
        "image": "/img/og/declaration-prealable-de-travaux-quand-la-deposer.jpg",
        "answer": """<p>La <strong>déclaration préalable de travaux</strong> (DP) est obligatoire pour les travaux qui ne relèvent pas du permis de construire mais qui créent une petite surface, modifient l'aspect extérieur d'un bâtiment (fenêtres, volets, façade, toiture) ou changent la destination d'un local. Des travaux purement intérieurs, sans création de surface ni changement de destination, n'en demandent pas. La mairie dispose en principe d'un mois pour s'opposer au projet.</p>""",
        "body": """<p>Avant de changer des fenêtres, repeindre une façade ou transformer un local, la question de la déclaration préalable de travaux se pose presque toujours. C'est une autorisation d'urbanisme plus légère que le permis de construire, mais l'oublier peut bloquer un chantier ou compliquer une vente. Voici ce qu'en dit {{lien:Service-Public déclaration préalable|la fiche officielle de Service-Public}}, appliqué aux situations que nous rencontrons à Paris.</p>

<h2>Quels travaux sont soumis à déclaration préalable ?</h2>
<p>La DP concerne les travaux non soumis à permis de construire qui entraînent l'une de ces trois choses :</p>
<ul>
<li><strong>une création de surface de plancher ou d'emprise au sol</strong> de petite taille : agrandissement, véranda, terrasse, mezzanine, surélévation limitée. Au-delà de certains seuils, c'est un permis de construire ; la fiche officielle détaille ces seuils selon que la commune est couverte ou non par un plan local d'urbanisme ;</li>
<li><strong>une modification de l'aspect extérieur</strong> : remplacement de fenêtres ou de portes qui n'est pas à l'identique, volets, toiture, fenêtre de toit, balcon, isolation thermique par l'extérieur, ravalement qui change couleurs ou matériaux, boîtier extérieur de climatisation ou de pompe à chaleur, panneaux solaires ;</li>
<li><strong>un changement de destination</strong>, par exemple transformer un local commercial en logement, sans toucher aux structures porteuses ni à la façade.</li>
</ul>
<p>À l'inverse, refaire une cuisine, une salle de bains, abattre une cloison non porteuse ou changer un sol à l'intérieur d'un appartement ne demande pas d'autorisation d'urbanisme. En copropriété, d'autres règles s'ajoutent : voir notre article sur <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">l'autorisation de l'assemblée générale</a>.</p>

<h2>Façade et ravalement : le cas particulier</h2>
<p>Selon {{lien:Service-Public ravalement|Service-Public}}, un ravalement ou une remise en peinture <strong>à l'identique</strong> (même couleur, mêmes matériaux) est un simple entretien, dispensé d'autorisation. Dès que la couleur ou les matériaux changent, une DP est nécessaire. Elle l'est aussi dans tous les cas lorsque le bâtiment se trouve en <strong>secteur protégé</strong> (site patrimonial remarquable, abords d'un monument historique, site classé…), lorsqu'il est lui-même protégé au titre des monuments historiques, ou lorsque la commune a décidé de soumettre les ravalements à autorisation. L'isolation thermique par l'extérieur est, elle, toujours soumise à DP.</p>
<p>À Paris, une grande partie des immeubles se trouve dans des secteurs protégés : la vérification auprès du service de l'urbanisme est indispensable avant tout projet visible depuis la rue.</p>

<h2>Comment déposer la déclaration à Paris</h2>
<p>Le dossier comprend le formulaire officiel de déclaration préalable et des pièces graphiques : un plan de situation dans tous les cas, puis selon le projet un plan de masse, un plan en coupe, des plans de façades et de toitures s'ils sont modifiés, et des pièces complémentaires selon les cas.</p>
<p>Dans la plupart des communes, on peut déposer en ligne, par lettre recommandée ou en mairie contre récépissé. À Paris, Service-Public indique que le dépôt se fait <strong>uniquement par voie dématérialisée</strong>, sur le guichet électronique de la Ville. Un récépissé indique la date à partir de laquelle le délai court.</p>

<h2>Délais : combien de temps attendre ?</h2>
<p>Lorsque le dossier est complet, le délai d'instruction est de <strong>un mois</strong> à compter du dépôt. S'il manque des pièces, la mairie doit le signaler dans le premier mois ; vous avez alors trois mois pour compléter, faute de quoi la demande est rejetée, et le délai ne démarre qu'au dossier complet. Dans certains cas, notamment en secteur protégé, la mairie peut vous notifier un délai plus long : il faut alors l'intégrer au calendrier du chantier.</p>
<p>Sans réponse à la fin du délai, vous bénéficiez d'une <strong>décision tacite de non-opposition</strong>. Vous pouvez demander à la mairie un certificat qui l'atteste, utile notamment au moment d'une vente.</p>

<h2>Après l'accord : affichage, recours, validité</h2>
<ul>
<li><strong>Affichage</strong> : un panneau visible de l'extérieur doit être installé sur le terrain dès l'accord (ou dès la fin du délai d'instruction), pendant toute la durée des travaux.</li>
<li><strong>Recours des tiers</strong> : un voisin peut contester l'autorisation pendant deux mois à compter du premier jour d'affichage continu. Démarrer les travaux après ce délai limite le risque.</li>
<li><strong>Validité</strong> : l'autorisation est valable trois ans. Elle est périmée si les travaux ne commencent pas dans ce délai ou s'ils sont interrompus plus d'un an. Elle peut être prolongée deux fois d'un an, sur demande au moins deux mois avant son expiration.</li>
</ul>

<h2>Notre conseil avant de lancer le projet</h2>
<p>Listez ce qui, dans votre projet, se voit de l'extérieur ou change l'usage du lieu : c'est là que se trouve l'autorisation d'urbanisme. Pour un appartement en copropriété, comptez deux démarches distinctes, l'AG et la mairie, qui ne se remplacent pas. Pour un doute sur votre situation, le service de l'urbanisme de la mairie ou l'{{lien:ANIL|ADIL de votre département}} renseigne gratuitement. Si vous préparez une <a href="/renovation-appartement-paris.html">rénovation à Paris</a>, nous intégrons ces démarches au planning dès l'étude du projet : décrivez-le-nous via une <a href="/contact.html">demande de devis</a>.</p>""",
        "faq": [
            ("Faut-il une déclaration préalable pour changer ses fenêtres ?",
             "<p>Oui si le remplacement n'est pas à l'identique (forme, matériau, couleur ou découpage différents). Un remplacement strictement identique relève de l'entretien. En copropriété, l'accord de l'assemblée générale est aussi nécessaire, car les fenêtres touchent l'aspect extérieur de l'immeuble.</p>"),
            ("Des travaux intérieurs dans un appartement demandent-ils une déclaration préalable ?",
             "<p>Non, tant qu'ils ne créent pas de surface de plancher, ne changent pas la destination du local et ne modifient pas l'aspect extérieur. Cuisine, salle de bains, sols ou cloisons non porteuses n'en demandent pas.</p>"),
            ("Que se passe-t-il si la mairie ne répond pas ?",
             "<p>À la fin du délai d'instruction (un mois si le dossier est complet, sauf délai plus long notifié), le silence vaut décision tacite de non-opposition. Vous pouvez demander un certificat de non-opposition à la mairie.</p>"),
            ("Combien de temps une déclaration préalable est-elle valable ?",
             "<p>Trois ans. Elle peut être prolongée deux fois d'un an si les règles d'urbanisme n'ont pas changé, à condition de le demander au moins deux mois avant la fin de validité.</p>"),
        ],
        "sources": [
            ("Service-Public — Déclaration préalable (DP)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F17578"),
            ("Service-Public — Quelle autorisation d'urbanisme pour ravaler ou repeindre une façade ?", "https://www.service-public.gouv.fr/particuliers/vosdroits/F36779"),
            ("Service-Public — Autorisations d'urbanisme", "https://www.service-public.gouv.fr/particuliers/vosdroits/N319"),
        ],
    },
    {
        "slug": "diagnostics-obligatoires-vente-appartement",
        "title": "Diagnostics obligatoires pour vendre un appartement",
        "h1": "Diagnostics obligatoires pour vendre un appartement : la liste",
        "description": "DPE, amiante, plomb, électricité, gaz, état des risques, loi Carrez : les diagnostics obligatoires pour vendre un appartement, leur validité, quand les fournir.",
        "date": "2026-11-27",
        "category": "Vendre / louer",
        "read": 6,
        "guide": None,
        "image": "/img/og/diagnostics-obligatoires-vente-appartement.jpg",
        "answer": """<p>Pour vendre un appartement, les diagnostics obligatoires sont réunis dans le <strong>dossier de diagnostic technique (DDT)</strong>, à remettre à l'acheteur dès la promesse de vente. Le DPE est toujours exigé ; les autres (amiante, plomb, électricité, gaz, termites, état des risques…) dépendent de l'âge de l'immeuble, de ses installations et de sa localisation. La surface Carrez doit aussi figurer dans la promesse et dans l'acte.</p>""",
        "body": """<p>Avant de mettre un appartement en vente, la question des diagnostics obligatoires arrive très vite, souvent en même temps que celle des petits travaux et de la préparation du bien. Voici la liste telle que la présentent {{lien:Service-Public diagnostics vente|Service-Public}} et l'{{lien:ANIL diagnostics|ANIL}}, avec les durées de validité à surveiller. Les règles évoluent : vérifiez toujours votre cas avec votre notaire et votre diagnostiqueur.</p>

<h2>Le DDT : un dossier à remettre dès la promesse</h2>
<p>Les diagnostics sont regroupés dans le dossier de diagnostic technique. Le vendeur le joint à la promesse (ou au compromis) de vente, ou, à défaut de promesse, à l'acte de vente. Concrètement, il vaut mieux le commander dès la mise en vente : le DPE doit de toute façon être disponible dès ce moment, puisque ses résultats doivent apparaître dans l'annonce.</p>
<p>Les diagnostics sont réalisés par un professionnel certifié et assuré, sans lien avec le vendeur ; un {{lien:Annuaire diagnostiqueurs|annuaire officiel}} permet de vérifier la certification. Seul l'état des risques peut être établi par le vendeur lui-même, éventuellement aidé d'un professionnel.</p>

<h2>Les diagnostics selon votre appartement</h2>
<ul>
<li><strong>DPE (diagnostic de performance énergétique)</strong> : toujours obligatoire. Valable 10 ans pour un DPE réalisé depuis le 1er juillet 2021 ; ceux réalisés avant cette date ne sont plus valables et doivent être refaits.</li>
<li><strong>Amiante</strong> : si le permis de construire de l'immeuble a été délivré avant le 1er juillet 1997. Un constat d'absence d'amiante n'a pas de limite de validité. En copropriété, il porte sur les parties privatives ; la fiche récapitulative du dossier technique amiante des parties communes se demande au syndic.</li>
<li><strong>Plomb (Crep)</strong> : si l'immeuble a été construit avant le 1er janvier 1949, ce qui concerne une grande partie des immeubles anciens parisiens. Il doit dater de moins d'un an à la signature, sauf s'il ne relève pas de plomb, auquel cas il n'est pas à refaire.</li>
<li><strong>Électricité</strong> et <strong>gaz</strong> : si l'installation intérieure a plus de 15 ans. Validité de 3 ans.</li>
<li><strong>Termites</strong> : si l'immeuble est dans une zone délimitée par arrêté préfectoral. Validité de 6 mois.</li>
<li><strong>État des risques</strong> : si le bien est situé dans une zone à risques (naturels, miniers, technologiques, sismicité, radon…). Il doit dater de moins de 6 mois. Le vendeur informe aussi des sinistres indemnisés au titre d'une catastrophe naturelle ou technologique.</li>
<li><strong>Bruit</strong> : si le logement est dans une zone d'exposition au bruit d'un aérodrome.</li>
<li><strong>Mérule</strong> : une information à donner dans les zones fixées par arrêté.</li>
<li><strong>Assainissement</strong> : selon les cas (installation autonome, ou contrôle du raccordement au réseau dans certaines communes d'Île-de-France listées par décret). Votre notaire sait si votre commune est concernée.</li>
<li><strong>Carnet d'information du logement</strong> : si des travaux de rénovation ou un permis / une déclaration préalable datent de 2023 ou après.</li>
</ul>
<p>L'audit énergétique, exigé pour certaines ventes de maisons ou d'immeubles en monopropriété mal classés, ne concerne pas la vente d'un lot de copropriété selon l'ANIL.</p>

<h2>Copropriété : la surface Carrez et les documents du syndic</h2>
<p>La superficie privative du lot (loi Carrez) doit figurer dans la promesse et dans l'acte de vente. Le mesurage par un professionnel est recommandé : une erreur peut avoir des conséquences sur le prix. S'y ajoutent les documents propres à la copropriété, à remettre au plus tard à la promesse : fiche synthétique, règlement de copropriété, procès-verbaux des trois dernières assemblées générales, carnet d'entretien, conclusions du diagnostic technique global et plan pluriannuel de travaux s'ils existent. Pensez aussi à vérifier que les travaux réalisés dans l'appartement avaient bien été autorisés lorsqu'ils le devaient (voir notre article sur les <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété et l'accord de l'AG</a>).</p>

<h2>DPE : ce qui change avec le nouveau calcul</h2>
<p>Selon la {{lien:Service-Public DPE|fiche officielle sur le DPE}}, le coefficient de conversion de l'électricité est passé de 2,3 à 1,9 le 1er janvier 2026, ce qui peut améliorer l'étiquette des logements chauffés à l'électricité. Un arrêté du 19 août 2026 l'abaisse encore à 1,7 au 1er janvier 2027. Le ministère indique que les DPE réalisés jusqu'au 31 décembre 2026 restent valables et pourront être mis à jour gratuitement, sans nouvelle visite, sur l'{{lien:Observatoire DPE ADEME|Observatoire DPE-Audit de l'ADEME}} à partir du 1er janvier 2027.</p>
<p>Dans l'annonce, les classes énergie et climat doivent apparaître de façon lisible, avec l'estimation des dépenses annuelles d'énergie ; un logement classé F ou G porte la mention « logement à consommation énergétique excessive ».</p>

<h2>Que se passe-t-il si un diagnostic manque ?</h2>
<p>Si un diagnostic obligatoire n'est pas fourni à la signature de l'acte, le vendeur ne peut pas s'exonérer de la garantie des vices cachés correspondante, même avec une clause d'exonération dans l'acte. Pour l'état des risques, l'acheteur peut demander l'annulation de la vente ou une diminution du prix. Mieux vaut donc un dossier complet et à jour avant les premières visites.</p>

<h2>Préparer la vente au-delà des diagnostics</h2>
<p>Les diagnostics décrivent le bien ; ils ne le mettent pas en valeur. Un DPE ou un constat électrique peut pointer des défauts qu'un acheteur intégrera dans sa négociation. Avant la mise en vente, il est souvent utile de faire le tri : ce qui mérite d'être réparé, ce qui relève simplement d'une remise en état, et ce qui se règle par une mise en scène soignée et de bonnes photos d'annonce. C'est le cœur de notre travail en <a href="/home-staging-paris.html">home staging</a>, en <a href="/photos-immobilieres-paris.html">photos immobilières</a> et en <a href="/renovation-appartement-paris.html">rénovation</a> : si vous préparez une vente à Paris, <a href="/contact.html">demandez-nous un devis</a> et nous regarderons ensemble ce qui vaut la peine d'être fait.</p>""",
        "faq": [
            ("Qui paie les diagnostics lors d'une vente ?",
             "<p>Le vendeur : c'est à lui de fournir le dossier de diagnostic technique. Le prix des diagnostics n'est pas réglementé, il varie selon le bien et les diagnostics nécessaires : comparez plusieurs devis de diagnostiqueurs certifiés.</p>"),
            ("Combien de temps le DPE est-il valable pour vendre ?",
             "<p>Dix ans pour un DPE réalisé depuis le 1er juillet 2021. Les DPE réalisés avant cette date ne sont plus valables et doivent être refaits avant la vente.</p>"),
            ("Faut-il un audit énergétique pour vendre un appartement ?",
             "<p>Selon l'ANIL, non pour un lot de copropriété : l'audit énergétique vise la vente de maisons individuelles ou d'immeubles en monopropriété mal classés.</p>"),
            ("Peut-on signer la promesse sans tous les diagnostics ?",
             "<p>Le DDT doit être joint à la promesse. S'il est incomplet à la signature de l'acte, le vendeur reste tenu de la garantie des vices cachés correspondante. Pour l'état des risques, l'acheteur peut demander l'annulation ou une baisse du prix.</p>"),
            ("La surface Carrez est-elle un diagnostic ?",
             "<p>C'est une mention obligatoire de la promesse et de l'acte pour un lot de copropriété. Elle fait partie des éléments à fournir ; le mesurage par un professionnel est recommandé.</p>"),
        ],
        "sources": [
            ("Service-Public — Quels sont les diagnostics immobiliers à fournir en cas de vente d'un logement ?", "https://www.service-public.gouv.fr/particuliers/vosdroits/F10798"),
            ("Service-Public — Diagnostic de performance énergétique (DPE)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F16096"),
            ("ANIL — Les différents diagnostics pour devenir propriétaire", "https://www.anil.org/votre-besoin/acheter/diagnostics/quels-diagnostics/"),
            ("Service-Public — Vente d'un logement en copropriété", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2604"),
            ("Ministère de la Transition écologique — Facteur de conversion de l'électricité à 1,7 au 1er janvier 2027", "https://www.ecologie.gouv.fr/presse/dpe-audits-energetiques-publication-larrete-abaissant-facteur-conversion-lelectricite-17-1er"),
        ],
    },
    {
        "slug": "travaux-copropriete-faut-il-une-autorisation",
        "title": "Travaux en copropriété : faut-il une autorisation ?",
        "h1": "Travaux en copropriété : faut-il une autorisation de l'AG ?",
        "description": "Cuisine, cloison, fenêtres, mur porteur : quels travaux dans un appartement en copropriété exigent l'accord de l'assemblée générale, et comment le demander.",
        "date": "2026-11-26",
        "category": "Copropriété",
        "read": 6,
        "guide": "plan-de-travail-cuisine-quel-materiau-choisir",
        "answer": """<p>Dans les parties privatives de votre appartement (cloisons non porteuses, revêtements, cuisine, salle de bains), vous pouvez en principe faire des travaux <strong>sans autorisation</strong> de l'assemblée générale. Il faut en revanche son accord <strong>avant</strong> de commencer dès que les travaux touchent les parties communes (mur porteur, canalisations communes) ou l'aspect extérieur de l'immeuble (fenêtres, volets, climatisation).</p>""",
        "body": """<p>À Paris, la grande majorité des appartements sont en copropriété. Avant de lancer une rénovation, la question revient toujours : faut-il passer par l'assemblée générale (AG) ? La réponse dépend de ce que touchent les travaux. Voici la règle, telle que la présente {{lien:Service-Public copropriété|Service-Public}}, et la façon dont nous l'appliquons en préparant un chantier.</p>

<h2>Les travaux libres : vos parties privatives</h2>
<p>Les parties privatives sont celles réservées à votre usage exclusif, telles que les définit le règlement de copropriété. On y trouve généralement les cloisons non porteuses, les portes intérieures, les revêtements de sol et de mur, les installations électriques et de plomberie intérieures, les aménagements comme la cuisine ou la salle de bains.</p>
<p>Pour ces travaux, aucune autorisation de l'AG n'est nécessaire en principe. Deux limites s'appliquent toutefois :</p>
<ul>
<li><strong>la destination de l'immeuble et le règlement de copropriété</strong> : transformer un logement en local commercial, par exemple, sort du cadre ;</li>
<li><strong>les droits des autres copropriétaires</strong> : des travaux qui dégradent l'isolation phonique (remplacer une moquette par un parquet moins isolant, par exemple) ou qui causent un dommage chez un voisin peuvent poser problème.</li>
</ul>
<p>Dans ces deux cas, la loi exige l'accord de l'AG à l'unanimité. En pratique, pour un changement de sol, vérifiez les clauses acoustiques du règlement avant de choisir le revêtement.</p>

<h2>Les travaux qui touchent les parties communes</h2>
<p>Le gros œuvre (murs porteurs, planchers, structure), les canalisations communes et les équipements partagés sont des parties communes, même lorsqu'ils traversent votre appartement. Ouvrir un mur porteur pour créer une cuisine ouverte, déplacer une évacuation raccordée à une colonne commune : ces travaux nécessitent l'<strong>autorisation de l'assemblée générale avant le début du chantier</strong>.</p>
<p>Le vote se fait en général à la majorité absolue (article 25 de la loi de 1965). Si les travaux conduisent à s'approprier ou à détruire une partie commune, c'est la double majorité de l'article 26 qui s'applique. Point important : ni le syndic ni le conseil syndical ne peuvent donner cette autorisation à la place de l'AG.</p>
<p>Pour un mur porteur, l'AG demandera presque toujours une étude d'un bureau d'études structure. Prévoyez-la dans votre calendrier.</p>

<h2>Les travaux qui modifient l'aspect extérieur</h2>
<p>Fenêtres, volets, garde-corps, grilles, sortie de hotte en façade, unité extérieure de climatisation : tout ce qui se voit de l'extérieur relève aussi de l'AG, à la majorité absolue. Le règlement peut en plus contenir une clause d'harmonie (couleur des volets, modèle de menuiseries) qu'il faut respecter.</p>
<p>Certains de ces travaux demandent également une autorisation d'urbanisme auprès de la mairie, par exemple un changement de fenêtres qui n'est pas un remplacement à l'identique, une nouvelle ouverture ou un changement de couleur des volets. À Paris, les règles locales et les secteurs protégés rendent cette vérification indispensable.</p>

<h2>Comment demander l'autorisation à l'AG</h2>
<ol>
<li><strong>Relisez le règlement de copropriété</strong> : il ne doit pas interdire les travaux envisagés.</li>
<li><strong>Écrivez au syndic par lettre recommandée avec accusé de réception</strong> pour demander l'inscription de votre projet à l'ordre du jour de la prochaine AG. Vous pouvez aussi demander une AG spécifique, mais ses frais sont alors entièrement à votre charge.</li>
<li><strong>Joignez un dossier complet</strong> : descriptif des travaux, plans, devis, et pour un mur porteur l'étude structure. Un dossier clair facilite le vote.</li>
<li><strong>Attendez le vote avant de commencer</strong>. En cas de refus, vous disposez de deux mois après réception du procès-verbal pour le contester devant le tribunal judiciaire (avocat obligatoire).</li>
</ol>
<p>Comptez donc avec le calendrier des assemblées générales : si l'AG annuelle vient de passer, l'attente peut être longue. C'est l'une des premières choses que nous vérifions avec nos clients.</p>

<h2>Et si l'on fait les travaux sans autorisation ?</h2>
<p>Les travaux sont alors irréguliers. Le syndicat des copropriétaires peut exiger l'arrêt du chantier et la remise en état, au besoin par une action en justice, ce qui peut aller jusqu'à la démolition. Une régularisation après coup par l'AG reste possible, mais rien ne la garantit. Au moment de la vente, des travaux non autorisés peuvent aussi inquiéter l'acheteur et son notaire.</p>

<h2>Notre conseil avant une rénovation en copropriété</h2>
<p>Classez chaque poste de votre projet : privatif, partie commune ou aspect extérieur. Une <a href="/renovation-appartement-paris.html">rénovation de cuisine ou de salle de bains</a> sans toucher aux colonnes ni aux murs porteurs se lance en général rapidement ; dès qu'un mur porteur ou une façade entre en jeu, le calendrier se construit autour de l'AG. Pour choisir les finitions de la cuisine en attendant, voyez notre <a href="/guides/plan-de-travail-cuisine-quel-materiau-choisir.html">comparatif des plans de travail</a>. Pour un cas particulier, l'{{lien:ANIL|ADIL de votre département}} renseigne gratuitement.</p>""",
        "faq": [
            ("Faut-il prévenir le syndic pour refaire sa cuisine ?",
             "<p>Pas d'autorisation à demander si les travaux restent dans vos parties privatives. Prévenir le syndic et les voisins du calendrier du chantier reste une bonne pratique, et le règlement peut fixer des horaires pour les travaux bruyants. Si vous touchez une évacuation commune, l'accord de l'AG est nécessaire.</p>"),
            ("Peut-on abattre une cloison sans autorisation ?",
             "<p>Oui s'il s'agit d'une cloison non porteuse située dans vos parties privatives. Faites vérifier qu'elle n'est pas porteuse avant de démolir : en cas de doute, un professionnel ou un bureau d'études tranche.</p>"),
            ("Quelle majorité pour ouvrir un mur porteur ?",
             "<p>En général la majorité absolue de l'article 25 de la loi de 1965. Si les travaux entraînent l'appropriation ou la destruction de parties communes, c'est la double majorité de l'article 26.</p>"),
            ("Changer ses fenêtres en copropriété : qui décide ?",
             "<p>L'assemblée générale, à la majorité absolue, car les fenêtres touchent l'aspect extérieur. Une autorisation d'urbanisme peut aussi être nécessaire si le remplacement n'est pas à l'identique.</p>"),
        ],
        "sources": [
            ("Service-Public — Copropriété : travaux dans l'appartement du propriétaire occupant", "https://www.service-public.gouv.fr/particuliers/vosdroits/F31513"),
            ("ANIL — Travaux en copropriété, de la prise de décision à la réalisation", "https://www.anil.org/votre-projet/vous-etes-proprietaire/copropriete/travaux-de-la-prise-de-decision-a-la-realisation/"),
        ],
    },
]
