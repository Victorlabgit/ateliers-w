"""Guides comparatifs d'Ateliers W.

Chaque guide : slug, title (<60 car.), h1, description (140-160 car.), date (ISO),
updated (ISO, optionnel), read (minutes), image (optionnel, chemin /img/...),
intro (HTML), verdict (HTML), options (liste : id, name, best_for, watch, body, pros, cons),
how_to_choose (HTML), faq [(question, réponse HTML)], sources [(titre, url)], cta (optionnel).

Liens sortants : {{lien:Clé}} ou {{lien:Clé|texte}} avec Clé dans LINKS (build.py).
Règles : jamais de prix, chiffres, avis ou tests inventés ; sources officielles ; aucun nom de personne.
Insérer les nouveaux guides EN HAUT de la liste.
"""

GUIDES = [
    {
        "slug": "cuisine-ouverte-ou-fermee-que-choisir",
        "title": "Cuisine ouverte ou fermée : que choisir ?",
        "h1": "Cuisine ouverte ou fermée : laquelle choisir en appartement ?",
        "description": "Cuisine ouverte ou fermée ? Avantages, limites et solutions semi-ouvertes (verrière, demi-cloison, porte coulissante), mur porteur et copropriété à Paris.",
        "date": "2027-01-01",
        "read": 7,
        "image": "/img/og/cuisine-ouverte-ou-fermee-que-choisir.jpg",
        "intro": """<p>Abattre la cloison pour ouvrir la cuisine sur le séjour, ou la garder fermée pour cuisiner au calme ? Dans un appartement parisien, choisir entre <strong>cuisine ouverte ou fermée</strong> dépend de votre façon de cuisiner et de recevoir, de la surface, mais aussi des murs (porteurs ou non), des arrivées d'eau, du gaz et de la ventilation. Entre les deux, les solutions semi-ouvertes se sont multipliées : verrière, demi-cloison, bar, porte coulissante.</p>
<p>Nous comparons cinq configurations d'après quatre pages de La Maison Saint-Gobain, {{lien:Saint-Gobain cuisine ouverte|« La cuisine ouverte est-elle faite pour vous ? »}} (mise à jour le 6 mai 2025), {{lien:Saint-Gobain cuisine fermée|« Aménager une cuisine fermée »}} (20 mars 2025), {{lien:Saint-Gobain cuisine semi-ouverte|« Pourquoi installer une cuisine semi-ouverte ? »}} (11 juillet 2022) et {{lien:Saint-Gobain verrière cuisine|« Une verrière dans ma cuisine »}} (7 mai 2025), la fiche Service-Public sur les {{lien:Service-Public copropriété|travaux dans un appartement en copropriété}} (vérifiée le 18 février 2026) et les conseils de l'ADEME pour {{lien:ADEME air sain chez soi|respirer un air sain chez soi}} (20 novembre 2025), consultés le 1er janvier 2027. Nous ne donnons pas de prix : ils dépendent des murs, des réseaux à déplacer et des finitions.</p>""",
        "verdict": """<ul>
<li><strong>Vous cuisinez beaucoup et voulez contenir odeurs et bruits :</strong> la cuisine fermée, bien ventilée et bien éclairée.</li>
<li><strong>Vous recevez souvent et voulez de l'espace :</strong> la cuisine ouverte, avec une hotte performante et peu bruyante, si les murs et les réseaux le permettent.</li>
<li><strong>Vous voulez la lumière sans les odeurs :</strong> la verrière, compromis efficace selon La Maison Saint-Gobain.</li>
<li><strong>Vous devez structurer une petite pièce à vivre :</strong> une demi-cloison, un bar ou un meuble séparateur.</li>
<li><strong>Vous hésitez encore :</strong> une porte coulissante, qui ouvre ou ferme la cuisine à la demande.</li>
</ul>""",
        "options": [
            {
                "id": "fermee",
                "name": "Cuisine fermée",
                "best_for": "Cuisiner au calme et contenir odeurs et bruits",
                "watch": "Lumière et ventilation à soigner",
                "body": """<p>Longtemps jugée démodée, la cuisine fermée revient, note La Maison Saint-Gobain. Ses murs contiennent les odeurs de cuisson dans un seul volume et atténuent les bruits de préparation et d'électroménager. Elle offre de l'intimité : on cuisine en paix, et le désordre reste à l'abri des regards. Sa décoration, enfin, n'a pas à s'accorder avec celle du séjour.</p>
<p>Ses limites tiennent à la lumière et à l'air. Même bien percée, elle est moins lumineuse qu'une cuisine ouverte : soignez l'éclairage, ou ajoutez une verrière. Sa ventilation naturelle est moins efficace, et une pièce close mal ventilée accumule humidité et dépôts de graisse. L'ADEME rappelle de ne jamais éteindre la VMC, de ne boucher ni les entrées d'air ni les bouches d'extraction, et de laisser environ 2 cm sous les portes intérieures (voir notre guide de la <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC</a>). Elle est aussi moins conviviale, sauf à y aménager un coin repas.</p>""",
                "pros": ["Odeurs et bruits contenus dans la pièce", "Désordre à l'abri des regards", "Décoration indépendante du séjour"],
                "cons": ["Moins lumineuse, même bien percée", "Ventilation à surveiller : humidité et graisses", "Moins conviviale, sauf coin repas"],
            },
            {
                "id": "ouverte",
                "name": "Cuisine ouverte sur le séjour",
                "best_for": "Agrandir l'espace et cuisiner en recevant",
                "watch": "Odeurs, bruit et travaux d'ouverture",
                "body": """<p>Avec une cuisine ouverte, dite aussi américaine, séjour et cuisine ne forment plus qu'une pièce, que l'on peut délimiter par un îlot ou un bar. La Maison Saint-Gobain lui reconnaît des volumes mis en valeur, une impression d'espace et plus de luminosité, de la convivialité et un côté pratique : le bar sert de table, l'îlot ajoute un plan de travail et des rangements, et l'on apporte les plats sans porte à ouvrir.</p>
<p>En contrepartie, les bruits d'électroménager et les odeurs gagnent la pièce à vivre : il faut une hotte performante, mais pas trop bruyante. L'ADEME conseille aussi de couvrir les casseroles et d'activer la hotte pendant la cuisson. La cuisine reste visible, vaisselle comprise. Il faut de la place pour circuler : autour d'un îlot, Saint-Gobain prévoit au moins 90 cm pour ouvrir un tiroir et 1,20 m pour se croiser à deux, et réserve l'îlot central aux cuisines de plus de 20 m². Le sol doit s'accorder avec le séjour tout en résistant aux contraintes de la cuisine (voir notre <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">comparatif des revêtements de sol</a>). Avec de jeunes enfants, le fabricant suggère un four à porte froide et des {{lien:Amazon bloque-tiroirs|bloque-tiroirs}}.</p>
<p>Surtout, l'ouverture peut imposer de gros travaux : démolir une cloison, déplacer des points d'eau ou des radiateurs. Faites vérifier que le mur n'est pas porteur : la structure porteuse relève en principe des parties communes, et Service-Public rappelle qu'y toucher exige l'autorisation de l'assemblée générale avant les travaux (voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a>). Si la hotte et une chaudière à gaz se retrouvent dans le même espace, les conduits d'évacuation des gaz brûlés obéissent à des normes strictes : faites-vous conseiller par un professionnel.</p>""",
                "pros": ["Impression d'espace et lumière partagée", "On cuisine sans quitter ses invités", "Îlot ou bar : plan de travail et rangements en plus"],
                "cons": ["Odeurs et bruits dans la pièce à vivre", "Cuisine toujours visible", "Travaux parfois lourds : cloison, réseaux, mur porteur"],
            },
            {
                "id": "verriere",
                "name": "Semi-ouverte avec verrière",
                "best_for": "Garder la lumière en contenant les odeurs",
                "watch": "Bruit atténué mais pas arrêté",
                "body": """<p>La Maison Saint-Gobain y voit un compromis efficace entre cuisine ouverte et cuisine fermée. La verrière garde le contact avec le séjour, atténue les bruits, canalise les odeurs et fait profiter la cuisine des fenêtres du salon, ce qui agrandit visuellement l'espace. Elle se pose de plain-pied ou sur une demi-cloison, peut intégrer une porte coulissante, et son armature existe en aluminium comme en bois, en noir ou en couleur.</p>
<p>Elle sert aussi à recloisonner une cuisine ouverte qui gêne plus qu'elle n'aide, ou à délimiter la cuisine d'un studio. Pour un locataire, le fabricant signale des modèles amovibles, fixés au sol et au plafond, qui se retirent au départ. Sa limite : une paroi vitrée légère isole peu du bruit. Notre guide des <a href="/guides/cloison-interieure-plaque-de-platre-carreau-brique-ou-verriere.html">cloisons intérieures</a> détaille ce point et les types de verre.</p>""",
                "pros": ["Lumière naturelle partagée entre les pièces", "Bruits atténués et odeurs canalisées", "De plain-pied ou sur demi-cloison, avec ou sans porte"],
                "cons": ["Atténue le bruit sans l'arrêter", "Fabrication sur mesure", "Vitrages à entretenir"],
            },
            {
                "id": "demi-cloison",
                "name": "Semi-ouverte : demi-cloison, bar ou meuble",
                "best_for": "Structurer une petite pièce à vivre",
                "watch": "Odeurs et bruits en partie seulement contenus",
                "body": """<p>Autre façon d'ouvrir à moitié : garder une partie de la cloison, poser un bar à l'ouverture, ou se servir d'un meuble, une large bibliothèque par exemple, comme séparation. Selon La Maison Saint-Gobain, la cuisine semi-ouverte structure l'espace : elle sépare visuellement la cuisine du salon sans la cloisonner, laisse circuler la lumière et permet d'ajouter des rangements ; le fabricant la juge idéale pour les petites pièces. La demi-cloison cache une partie de la cuisine et permet de garder une implantation en U ; le bar garde les invités près de vous.</p>
<p>Comme la pièce reste en partie ouverte, odeurs et bruits ne sont contenus qu'en partie : la hotte garde toute son importance, et la cuisine doit s'accorder avec la décoration du séjour. Avant de démolir, vérifiez, comme pour une ouverture complète, que la cloison n'est pas porteuse.</p>""",
                "pros": ["Sépare visuellement sans cloisonner", "Rangements en plus (demi-cloison, meuble)", "Bar : un coin repas sans table"],
                "cons": ["Odeurs et bruits en partie seulement contenus", "Décoration à accorder avec le séjour", "Cloison à vérifier avant de démolir"],
            },
            {
                "id": "porte-coulissante",
                "name": "Ouverte ou fermée à la demande : porte coulissante",
                "best_for": "Ouvrir pour recevoir, fermer pour cuisiner",
                "watch": "Galandage ou rail, passage d'air",
                "body": """<p>La cuisine reste une pièce à part, mais une large porte coulissante, pleine ou vitrée, l'ouvre sur le séjour quand vous le voulez : La Maison Saint-Gobain la cite parmi les séparations d'une cuisine semi-ouverte, et elle peut s'intégrer à une verrière. Deux techniques : la porte à galandage, qui disparaît dans la cloison mais impose de la créer ou de la refaire en plaques de plâtre, et la porte en applique, qui glisse sur un rail apparent le long d'une cloison existante mais ferme moins bien aux odeurs et au bruit (voir notre guide des <a href="/guides/porte-interieure-battante-coulissante-ou-galandage.html">portes intérieures</a>).</p>
<p>Fermée, la cuisine doit rester ventilée : gardez un passage d'air sous la porte, environ 2 cm selon l'ADEME, pour que l'air du logement rejoigne la bouche d'extraction de la cuisine.</p>""",
                "pros": ["Ouverte pour recevoir, fermée pour cuisiner", "Vitrée, elle laisse passer la lumière", "S'associe à une verrière"],
                "cons": ["Galandage : cloison à créer ou à refaire", "Applique : rail visible, pan de mur à laisser libre", "Passage d'air à préserver sous la porte"],
            },
        ],
        "how_to_choose": """<p>Quatre questions, dans l'ordre :</p>
<ol>
<li><strong>Comment cuisinez-vous ?</strong> Cuisine quotidienne, plats qui sentent fort : fermée, verrière ou porte coulissante. Cuisine d'appoint et réceptions fréquentes : ouverte.</li>
<li><strong>Le mur est-il porteur ?</strong> Faites-le vérifier par un professionnel avant tout projet. S'il l'est, prévoyez l'accord de l'assemblée générale de copropriété : à la majorité absolue, et à la double majorité si les travaux détruisent des parties communes ou se les approprient, selon Service-Public.</li>
<li><strong>Où passent l'eau, les évacuations, le gaz et la ventilation ?</strong> Déplacer un évier ou un radiateur alourdit le chantier ; une chaudière à gaz dans l'espace ouvert demande l'avis d'un professionnel ; la bouche d'extraction de la cuisine reste indispensable.</li>
<li><strong>Quelle place avez-vous ?</strong> Une cuisine ouverte demande de quoi circuler, un îlot une grande surface. Dans un petit séjour, une demi-cloison ou une verrière structurent mieux l'espace.</li>
</ol>
<p>Vous vendez bientôt ? Ouvrir une cuisine est un chantier lourd : lisez d'abord <a href="/journal/faut-il-refaire-la-cuisine-avant-de-vendre.html">faut-il refaire la cuisine avant de vendre ?</a> Pour les matériaux, voir aussi nos guides du <a href="/guides/plan-de-travail-cuisine-quel-materiau-choisir.html">plan de travail</a> et de la <a href="/guides/credence-cuisine-carrelage-verre-inox-ou-stratifie.html">crédence</a>.</p>""",
        "faq": [
            ("Faut-il une autorisation pour ouvrir sa cuisine en copropriété ?",
             "<p>Pas pour une cloison non porteuse située dans vos parties privatives : Service-Public rappelle que chaque copropriétaire les aménage librement, sous réserve du règlement de copropriété, de la destination de l'immeuble et des droits des autres copropriétaires. Un mur porteur relève en principe des parties communes : l'ouvrir exige l'autorisation de l'assemblée générale avant les travaux.</p>"),
            ("Une cuisine ouverte nuit-elle à la qualité de l'air ?",
             "<p>La cuisson fait partie des sources de pollution intérieure citées par l'ADEME, que la cuisine soit ouverte ou fermée. Elle conseille de couvrir les casseroles, d'activer la hotte, d'aérer pendant et après la cuisson, de ne jamais éteindre la VMC et de ne boucher ni les entrées d'air ni les bouches d'extraction.</p>"),
            ("Cuisine ouverte et chaudière à gaz : quelles précautions ?",
             "<p>Selon La Maison Saint-Gobain, quand la hotte et une chaudière à gaz cohabitent dans le même espace, les conduits d'évacuation des gaz brûlés obéissent à des normes strictes : il ne faut pas improviser, et la solution peut être technique. Faites étudier le projet par un professionnel avant de démolir.</p>"),
            ("Peut-on installer une verrière dans un logement loué ?",
             "<p>La Maison Saint-Gobain signale des verrières amovibles, fixées au sol et au plafond, qui se retirent lors d'un déménagement ou pour revenir à la configuration d'origine. Pour tout autre aménagement, parlez-en d'abord au propriétaire.</p>"),
            ("Quel sol choisir pour une cuisine ouverte sur le séjour ?",
             "<p>La Maison Saint-Gobain conseille un revêtement qui ne crée pas de rupture avec le reste de la pièce tout en s'adaptant aux contraintes de la cuisine, résistance et entretien. Notre <a href=\"/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html\">comparatif parquet, stratifié, vinyle et carrelage</a> détaille les options.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — La cuisine ouverte est-elle faite pour vous ? (mis à jour le 6 mai 2025)", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/la-cuisine-ouverte-est-elle-faite-pour-vous"),
            ("La Maison Saint-Gobain — Aménager une cuisine fermée (mis à jour le 20 mars 2025)", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/amenager-une-cuisine-fermee"),
            ("La Maison Saint-Gobain — Pourquoi installer une cuisine semi-ouverte ? (mis à jour le 11 juillet 2022)", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/pourquoi-installer-une-cuisine-semi-ouverte"),
            ("La Maison Saint-Gobain — Une verrière dans ma cuisine (mis à jour le 7 mai 2025)", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/concevoir-sa-cuisine/une-verriere-dans-ma-cuisine"),
            ("Service-Public — Copropriété : travaux dans l'appartement du propriétaire occupant (vérifié le 18 février 2026)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F31513"),
            ("ADEME — Respirer un air sain chez soi (publié le 20 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/eviter-polluants/respirer-air-sain-chez-soi"),
        ],
        "cta": "Ouvrir, fermer ou vitrer la cuisine de votre appartement à Paris ? Nous dessinons le plan avec vous, vérifions les contraintes sur place et réalisons les travaux, dans un devis détaillé.",
    },
    {
        "slug": "revetement-mural-salle-de-bain-que-choisir",
        "title": "Revêtement mural de salle de bain : que choisir ?",
        "h1": "Revêtement mural de salle de bain : carrelage, panneaux, peinture ou enduit ?",
        "description": "Revêtement mural de salle de bain : carrelage, panneaux, peinture pièces humides, béton ciré ou tadelakt ? Où poser chacun, ses limites et comment choisir.",
        "date": "2026-12-30",
        "read": 7,
        "image": "/img/og/revetement-mural-salle-de-bain-que-choisir.jpg",
        "intro": """<p>Douche à refaire, carrelage d'un autre temps à moderniser, petite salle d'eau à rafraîchir : dans un appartement parisien, le <strong>revêtement mural de salle de bain</strong> doit résister à la vapeur, aux projections et au nettoyage, en plus de plaire. La Maison Saint-Gobain pose la règle de départ : le matériau se choisit selon les zones exposées à l'eau, l'usage de la pièce et la facilité d'entretien ; dans la douche ou autour de la baignoire, le mur doit en outre être protégé par une étanchéité adaptée avant la pose.</p>
<p>Nous comparons ci-dessous cinq solutions, d'après quatre pages de La Maison Saint-Gobain, {{lien:Saint-Gobain revêtement mural salle de bain|« Quel revêtement mural choisir pour votre salle de bain ? »}} (mise à jour le 9 mars 2026), {{lien:Saint-Gobain panneaux salle de bain|« Les panneaux d'habillage pour rénover la salle de bain »}} (5 septembre 2025), {{lien:Saint-Gobain peinture salle de bain|« Quelle peinture utiliser pour la salle de bain ? »}} (30 avril 2024) et ses {{lien:Saint-Gobain béton ciré salle de bain|questions sur le béton ciré dans la salle de bain}}, ainsi que la page de Santé.fr {{lien:Santé.fr polluants travaux|« Comment réduire l'exposition aux polluants pendant les travaux ? »}} (publiée le 24 juillet 2025), consultées le 30 décembre 2026. Nous ne donnons pas de prix : ils dépendent de la surface, de l'état des murs et de la pose.</p>""",
        "verdict": """<ul>
<li><strong>Dans la douche et autour de la baignoire :</strong> le carrelage en grès cérame, posé sur une étanchéité adaptée, reste la valeur sûre ; les panneaux d'habillage étanches sont l'alternative sans joints.</li>
<li><strong>Pour rénover vite sans tout casser :</strong> des panneaux posés sur l'ancien carrelage, s'il est sain et bien plan.</li>
<li><strong>Pour les murs éloignés de l'eau et le plafond :</strong> une peinture « spéciale pièces humides », satinée ou brillante, classée A+ si possible.</li>
<li><strong>Pour un mur continu au rendu minéral :</strong> le béton ciré ou le tadelakt, à condition d'une application experte et d'une protection soignée.</li>
</ul>""",
        "options": [
            {
                "id": "carrelage",
                "name": "Carrelage : grès cérame ou faïence",
                "best_for": "La douche, le tour de baignoire et les murs très exposés",
                "watch": "Pose délicate et joints à surveiller",
                "body": """<p>C'est la référence. Saint-Gobain décrit le grès cérame comme l'un des matériaux les plus utilisés en carrelage mural : sa structure compacte lui donne une bonne résistance à l'humidité, aux chocs et aux variations de température, et il convient aussi aux zones fortement exposées à l'eau. Il imite le bois, le marbre ou l'ardoise, ne craint pas les projections et s'entretient assez facilement. La faïence, belle mais fragile, se réserve plutôt aux touches décoratives ; la mosaïque, en pâte de verre, grès cérame ou pierre, habille une douche entière ou un pan de mur.</p>
<p>Ses points faibles sont connus : les joints, souvent les premiers à se dégrader, sont à surveiller, car un joint abîmé ou encrassé peut favoriser les infiltrations ; la pose est assez délicate, à confier à un carreleur. Dans la douche, le mur est protégé par une étanchéité adaptée avant la pose (voir notre guide <a href="/guides/douche-italienne-ou-receveur-extra-plat.html">douche à l'italienne ou receveur extra-plat</a>). Enfin, déposer un ancien carrelage alourdit le chantier : dans un immeuble construit avant 1997, un repérage amiante est exigé si vous confiez les travaux à une entreprise (voir notre article sur le <a href="/journal/reperage-amiante-avant-travaux-obligatoire.html">repérage amiante avant travaux</a>).</p>""",
                "pros": ["L'une des solutions les plus fiables dans le temps, selon Saint-Gobain", "Ne craint pas les projections d'eau", "Grand choix d'aspects : bois, marbre, pierre, mosaïque"],
                "cons": ["Pose délicate, à confier à un carreleur", "Joints à surveiller pour éviter les infiltrations", "Dépose d'un ancien carrelage : chantier plus lourd"],
            },
            {
                "id": "panneaux",
                "name": "Panneaux muraux d'habillage",
                "best_for": "Remplacer une baignoire par une douche sans recarreler",
                "watch": "Jonctions et raccords autour de la robinetterie",
                "body": """<p>Selon Saint-Gobain, ces panneaux sont parfaitement étanches à l'eau et résistent à l'humidité, aux rayures et aux taches. Ils existent en bois composite haute densité, PVC, polyuréthane, verre, inox, résine ou stratifié, et imitent le marbre, le bois, le ciment ou le carrelage. Sans joints, ils s'entretiennent facilement, et la plupart se découpent au format.</p>
<p>Leur grand atout en rénovation : ils se posent directement sur l'ancien carrelage, à condition qu'il soit sain et bien plan, ce qui évite de recarreler une douche qui remplace une baignoire. Ils ne sont pas forcément moins chers à l'achat, précise Saint-Gobain, mais demandent moins de main-d'œuvre. La pose est plus délicate qu'il n'y paraît dans une pièce aux formes compliquées : la connexion entre les panneaux et avec la robinetterie ne souffre aucun défaut, et une mauvaise pose peut entraîner de nombreux désagréments.</p>""",
                "pros": ["Sans joints, simples à entretenir", "Se posent sur un ancien carrelage sain et plan", "Moins de main-d'œuvre que le carrelage"],
                "cons": ["Pas forcément moins chers à l'achat", "Raccords délicats dans une pièce complexe", "Une pose approximative ouvre la voie aux infiltrations"],
            },
            {
                "id": "peinture",
                "name": "Peinture « spéciale pièces humides »",
                "best_for": "Les murs éloignés de l'eau et le plafond",
                "watch": "Jamais dans la douche ni au-dessus de la baignoire",
                "body": """<p>La plus simple et la plus libre en couleurs. Saint-Gobain insiste : la peinture doit porter la mention « spéciale pièces humides », sans quoi elle vieillit mal et laisse vite apparaître des moisissures. Elle résiste très bien à l'humidité ambiante, mais pas à un jet d'eau quotidien : on ne l'applique ni dans la douche ni au-dessus de la baignoire. Les finitions satinée et brillante résistent aux projections et se lessivent ; la mate, qui résiste mal à la chaleur et à la condensation, est déconseillée (voir notre guide des <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">finitions de peinture</a>).</p>
<p>Le résultat dépend du support : mur lisse, propre, sec et sans traces de gras, sous-couche indispensable, de préférence en deux couches. Sur un ancien carrelage en bon état, une peinture adaptée peut s'appliquer après un nettoyage soigné et une sous-couche spécifique, surtout sur les murs peu exposés à l'eau. Côté air intérieur, Santé.fr conseille une peinture acrylique ou minérale, qui contient peu ou pas de solvants organiques. Si des taches noires sont déjà là, traitez-en d'abord la cause (voir <a href="/journal/moisissures-sur-un-mur-que-faire-avant-de-repeindre.html">moisissures sur un mur : que faire avant de repeindre ?</a>).</p>""",
                "pros": ["Très large choix de couleurs", "Facile à appliquer et à entretenir", "Possible sur un ancien carrelage en bon état, avec une sous-couche spécifique"],
                "cons": ["Ne résiste pas à un jet d'eau quotidien", "Exige un support lisse et sain", "Finition mate déconseillée en salle de bains"],
            },
            {
                "id": "beton-cire",
                "name": "Béton ciré",
                "best_for": "Un mur sans joints au rendu minéral",
                "watch": "Fissures si le support bouge, produits acides",
                "body": """<p>Le béton ciré s'emploie sur les murs comme sur les sols, en finition mate, satinée ou brillante. Saint-Gobain le juge facile d'entretien et bien adapté à la rénovation, avec un point faible : la fissuration, le plus souvent liée à l'application ou à un support qui a bougé, plaque de plâtre ou mur. La pose se confie à un artisan spécialisé dans ce matériau ou à un maçon.</p>
<p>Le matériau est naturellement poreux et tache facilement s'il n'est pas protégé : il reçoit un bouche-pores, puis une protection de surface comme une résine ou un vernis, sans quoi des taches blanches apparaissent après chaque douche. L'entretien se fait à l'eau savonneuse et au chiffon doux, avec des produits au pH neutre : les produits acides, citron ou anticalcaires puissants, attaquent la protection. Ne laissez donc pas le tartre s'installer : une {{lien:Amazon raclette douche|raclette de douche}} aide à essuyer les parois après usage.</p>""",
                "pros": ["Aucun joint, surface continue", "Adapté à la rénovation, selon Saint-Gobain", "Finitions mate, satinée ou brillante"],
                "cons": ["Risque de fissures si le support bouge ou si l'application est mal faite", "Poreux : bouche-pores et protection indispensables", "Craint les produits acides et anticalcaires"],
            },
            {
                "id": "tadelakt",
                "name": "Tadelakt (enduit à la chaux)",
                "best_for": "Une douche ou une salle d'eau au rendu artisanal",
                "watch": "Une application experte et exigeante",
                "body": """<p>Enduit d'origine marocaine, à base de chaux et de poudre de marbre, le tadelakt est prisé pour habiller les murs de douche et de salle d'eau. Saint-Gobain le dit aussi résistant à l'humidité que le carrelage, mais il demande, comme lui, une application experte, par un peintre en bâtiment qui maîtrise la technique.</p>
<p>Comme le béton ciré, il fait partie des enduits décoratifs dont la mise en œuvre spécifique peut représenter un budget plus élevé, selon Saint-Gobain, et qui durent longtemps s'ils sont correctement protégés et entretenus. À réserver à un projet où le rendu compte autant que la fonction.</p>""",
                "pros": ["Enduit naturel, sans joints", "Aussi résistant à l'humidité que le carrelage, selon Saint-Gobain", "Nuances chaudes, rendu artisanal"],
                "cons": ["Application experte indispensable", "Mise en œuvre spécifique, budget souvent plus élevé", "Protection et entretien réguliers"],
            },
        ],
        "how_to_choose": """<p>Quatre questions avant de choisir.</p>
<ol>
<li><strong>Quelle zone ?</strong> Saint-Gobain distingue les murs de la douche et du tour de baignoire, les plus sollicités, les abords de la vasque, exposés à des éclaboussures ponctuelles, et les murs éloignés des points d'eau, qui laissent plus de liberté. Rien n'empêche de combiner : carrelage ou panneaux dans la douche, peinture ailleurs.</li>
<li><strong>Dans quel état sont les murs ?</strong> Le support doit être propre, sec et régulier ; les anciens revêtements mal collés et les traces de moisissures se traitent avant la pose. Un ancien carrelage sain et plan peut recevoir des panneaux ou, loin de l'eau, une peinture sur sous-couche spécifique.</li>
<li><strong>Dans quel immeuble ?</strong> Avant de poncer d'anciennes peintures dans un immeuble d'avant 1949, consultez le constat de risque d'exposition au plomb (voir <a href="/journal/peinture-au-plomb-que-faire-avant-de-repeindre.html">peinture au plomb : que faire avant de repeindre ?</a>) ; avant de déposer un ancien carrelage dans un immeuble d'avant 1997, pensez au repérage amiante. Et si la salle de bains est entièrement refaite, c'est le moment de vérifier les canalisations (voir <a href="/journal/canalisations-en-plomb-faut-il-les-remplacer.html">canalisations en plomb : faut-il les remplacer ?</a>).</li>
<li><strong>Quel entretien acceptez-vous ?</strong> Joints du carrelage à surveiller, béton ciré qui craint les produits acides, peinture à lessiver avec le côté doux de l'éponge : chaque solution a ses contraintes.</li>
</ol>
<p>La ventilation compte autant que le revêtement : selon Saint-Gobain, une bonne ventilation limite l'accumulation d'humidité dans la pièce (voir notre guide de la <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC</a>). Côté air intérieur, Santé.fr rappelle que, depuis 2013, peintures, vernis et colles portent une étiquette d'émissions de polluants volatils, de A+ (le moins polluant) à C : choisissez autant que possible des produits classés A+, et aérez en grand pendant les travaux et plusieurs jours après. Pour la pose, Saint-Gobain oriente vers un carreleur pour le carrelage, un artisan spécialisé ou un maçon pour le béton ciré, un peintre pour le tadelakt et la peinture, et vers une entreprise générale du bâtiment quand toute la salle de bains est à refaire ; dans tous les cas, demandez l'attestation d'<a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale</a>.</p>""",
        "faq": [
            ("Peut-on peindre les murs d'une douche ?",
             "<p>Non. Selon La Maison Saint-Gobain, les peintures « spéciales pièces humides » résistent très bien à l'humidité ambiante, mais pas à un jet d'eau quotidien : elles ne s'appliquent pas dans un espace directement en contact avec l'eau, comme la douche, ni au-dessus de la baignoire. Préférez-y un carrelage, des panneaux d'habillage étanches ou un enduit adapté.</p>"),
            ("Peut-on poser des panneaux muraux sur un ancien carrelage ?",
             "<p>Oui, c'est une solution courante en rénovation, à condition que le carrelage existant soit sain et bien plan, selon Saint-Gobain. Les raccords entre panneaux et autour de la robinetterie doivent être parfaits : une pose par un professionnel évite les infiltrations.</p>"),
            ("Peut-on peindre un carrelage de salle de bain ?",
             "<p>Oui, s'il est en bon état : il faut le nettoyer soigneusement, appliquer une sous-couche spécifique pour l'adhérence, puis une peinture adaptée aux pièces humides. Saint-Gobain réserve cette solution aux murs peu exposés à l'eau.</p>"),
            ("Quel revêtement mural dure le plus longtemps dans une salle de bain ?",
             "<p>Pour Saint-Gobain, la durabilité dépend surtout de la résistance du matériau à l'humidité et de la qualité de la pose. Le carrelage mural reste l'une des solutions les plus fiables dans le temps ; le béton ciré et le tadelakt peuvent aussi durer longtemps s'ils sont bien protégés et entretenus.</p>"),
            ("Comment entretenir un mur en béton ciré ?",
             "<p>À l'eau savonneuse et au chiffon doux, avec des produits au pH neutre, recommande Saint-Gobain. Évitez les éponges abrasives et les produits acides, comme le citron ou les anticalcaires puissants, et ne laissez pas le tartre s'accumuler : la protection de surface n'y résisterait pas longtemps.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Quel revêtement mural choisir pour votre salle de bain ? (mis à jour le 9 mars 2026)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/revetement-mural-salle-de-bain-quel-choix"),
            ("La Maison Saint-Gobain — Les panneaux d'habillage pour rénover la salle de bain (mis à jour le 5 septembre 2025)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/panneaux-habillage-renover-salle-de-bain"),
            ("La Maison Saint-Gobain — Quelle peinture utiliser pour la salle de bain ? (mis à jour le 30 avril 2024)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/decoration-de-la-salle-de-bain/quelle-peinture-utiliser-pour-la-salle-de-bain"),
            ("La Maison Saint-Gobain — Les 5 questions les plus souvent posées sur le béton ciré dans la salle de bain", "https://www.lamaisonsaintgobain.fr/blog/question-de-gout/les-5-questions-les-plus-souvent-posees-sur-le-beton-cire-dans-la-salle-de-bain"),
            ("Santé.fr — Comment réduire l'exposition aux polluants pendant les travaux ? (publié le 24 juillet 2025)", "https://www.sante.fr/comment-reduire-lexposition-aux-polluants-pendant-les-travaux"),
        ],
        "cta": "Vous refaites la salle de bains de votre appartement à Paris ? Nous venons voir les murs et la douche, puis vous proposons le revêtement adapté à chaque zone, dans un devis détaillé.",
    },
    {
        "slug": "isolation-phonique-appartement-quelle-solution",
        "title": "Isolation phonique d'un appartement : quelle solution ?",
        "h1": "Isolation phonique d'un appartement : fenêtres, murs, plafond ou sol, que choisir ?",
        "description": "Isolation phonique d'un appartement à Paris : fenêtres, contre-cloison, faux plafond, sol, porte palière ou correction ? La solution selon le bruit à traiter.",
        "date": "2026-12-27",
        "read": 8,
        "image": "/img/og/isolation-phonique-appartement-quelle-solution.jpg",
        "intro": """<p>Bruit de la rue, voix du voisin, pas à l'étage du dessus : dans un immeuble parisien, l'<strong>isolation phonique d'un appartement</strong> commence par une question simple, d'où vient le bruit ? L'ADEME distingue les bruits aériens (voix, radio, télévision, circulation), que les cloisons, les portes et les fenêtres atténuent, et les bruits d'impact (pas, chutes d'objets), qui se propagent dans toute la structure du bâtiment. Chaque cas a sa solution, et aucune ne règle tout.</p>
<p>Nous comparons ci-dessous six solutions, d'après le guide de l'ADEME {{lien:ADEME guide isoler du bruit|« Isoler son logement du bruit »}} (édition de décembre 2019), sa page {{lien:ADEME bruit|« Isolation phonique : comment réduire les nuisances sonores ? »}} (publiée le 20 novembre 2025) et le guide {{lien:Saint-Gobain isolation phonique|« Isolation phonique du logement »}} de La Maison Saint-Gobain (mis à jour le 28 mai 2026), consultés le 27 décembre 2026. Les gains en décibels cités sont ceux de ces sources, pour les solutions qu'elles décrivent : ils ne s'additionnent pas et ne remplacent pas un diagnostic. Nous ne donnons pas de prix : ils dépendent du logement et des solutions retenues.</p>""",
        "verdict": """<ul>
<li><strong>Contre le bruit de la rue :</strong> les fenêtres d'abord (double vitrage asymétrique, nouvelle fenêtre ou seconde fenêtre), puis les entrées d'air acoustiques et les coffres de volets.</li>
<li><strong>Contre les voix du voisin d'à côté :</strong> un doublage ou une contre-cloison sur ossature avec laine minérale, bien étanche.</li>
<li><strong>Contre les bruits venant du dessus :</strong> un faux plafond désolidarisé pour les bruits aériens ; pour les pas, le traitement le plus efficace se fait au sol du voisin.</li>
<li><strong>Pour ne pas gêner le voisin du dessous :</strong> un revêtement souple ou une sous-couche acoustique sous le nouveau sol.</li>
<li><strong>Contre les bruits du palier :</strong> des joints et une barre de seuil sur la porte, ou un bloc-porte acoustique labellisé.</li>
<li><strong>Pour une pièce qui résonne :</strong> tapis, rideaux épais et panneaux absorbants corrigent l'acoustique de la pièce, sans isoler des voisins.</li>
</ul>""",
        "options": [
            {
                "id": "fenetres",
                "name": "Fenêtres acoustiques ou seconde fenêtre",
                "best_for": "Le bruit de la rue et de la circulation",
                "watch": "Aspect de la façade : copropriété et mairie",
                "body": """<p>Pour les bruits extérieurs, l'ADEME place les fenêtres en priorité, puis les entrées d'air de la ventilation. Pour une façade performante, autour de 35 dB d'isolement, elle conseille un double vitrage asymétrique (par exemple 10-6-4 : une vitre de 10 mm, une lame d'air de 6 mm, une vitre de 4 mm) sur une menuiserie assez épaisse et munie de joints, ou une nouvelle fenêtre posée sur le dormant existant, la solution la plus courante et, selon elle, celle au meilleur rapport entre amélioration acoustique et prix. Pour une façade très performante, vers 40 dB, elle recommande un acousticien et deux solutions : une fenêtre neuve à double vitrage feuilleté acoustique, ou une seconde fenêtre posée à au moins 12 cm de la première, la technique la plus sûre. La Maison Saint-Gobain annonce pour les vitrages à haute isolation phonique, asymétriques ou feuilletés acoustiques, un gain de l'ordre de 30 à 40 dB.</p>
<p>Trois pièges, selon l'ADEME : le survitrage posé sur le châssis d'une fenêtre à simple vitrage est mal adapté à l'acoustique ; le triple vitrage, meilleur en thermique, n'apporte pas de protection acoustique supplémentaire ; les joints en mousse durent deux ans ou moins. Choisissez des entrées d'air « acoustiques », sans jamais supprimer la ventilation, et soignez les coffres de volets roulants. Enfin, une nouvelle fenêtre ou une seconde fenêtre posée à l'extérieur peut modifier l'aspect de la façade : vérifiez vos droits auprès de la copropriété et de la mairie (voir notre article sur la <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable</a> et notre guide des <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois ou alu</a>).</p>""",
                "pros": ["La solution la plus efficace contre le bruit de la rue", "Amélioration thermique en même temps", "Seconde fenêtre intérieure : la façade ne change pas"],
                "cons": ["Survitrage mal adapté, triple vitrage sans gain acoustique supplémentaire", "Copropriété et autorisation d'urbanisme à vérifier", "Sans effet sur les bruits des voisins"],
            },
            {
                "id": "doublage",
                "name": "Doublage ou contre-cloison acoustique",
                "best_for": "Les voix et la télévision du voisin d'à côté",
                "watch": "Épaisseur perdue, transmissions par les parois voisines",
                "body": """<p>Pour les bruits transmis entre logements, l'ADEME décrit trois techniques fondées sur le principe « masse-ressort-masse », deux parois séparées par un isolant souple : un complexe de doublage à coller (un panneau isolant de 40 à 100 mm sur une plaque de plâtre), réservé aux murs verticaux, plans et en bon état ; un doublage sur ossature métallique, avec laine minérale et plaques de plâtre, d'au moins 10 cm d'épaisseur pour un bon résultat, en soignant l'étanchéité entre les plaques et en périphérie ; une contre-cloison maçonnée désolidarisée par une bande élastomère, de 5 à 12 cm au total. Pour un mur mitoyen, La Maison Saint-Gobain juge ces doublages, sur ossature ou collés, avec un isolant phonique épais comme la laine de verre, les plus efficaces, avec un gain d'environ 20 dB.</p>
<p>Deux mises en garde de l'ADEME : les isolants thermiques rigides (polystyrène expansé ou extrudé classiques, polyuréthane rigide) sont inefficaces, voire nuisibles en acoustique, car ils augmentent les transmissions latérales, seul le polystyrène expansé élastifié faisant exception ; et un isolant souple tassé à la pose perd son efficacité. Le bruit passe aussi par les parois appuyées sur la cloison séparative : il faut parfois les traiter elles aussi.</p>""",
                "pros": ["Efficace sur les bruits aériens entre logements", "Isolation thermique possible en même temps avec une laine minérale", "Se pose de votre côté du mur"],
                "cons": ["De 5 à plus de 10 cm d'épaisseur selon la technique", "Isolants rigides à proscrire : ils aggravent les transmissions latérales", "Sans effet sur les bruits de pas"],
            },
            {
                "id": "plafond",
                "name": "Faux plafond acoustique désolidarisé",
                "best_for": "Les voix et la musique de l'étage du dessus",
                "watch": "Hauteur sous plafond, moulures, transmissions latérales",
                "body": """<p>Contre les bruits venant de l'étage supérieur, La Maison Saint-Gobain propose un faux plafond intégrant un isolant minéral, des plaques de plâtre sur ossature métallique et des fixations anti-vibratiles, avec un gain annoncé jusqu'à 25 dB. L'ADEME décrit le même principe : une ossature métallique de mur à mur sans connexion avec le plafond ou, à défaut, suspendue par des suspentes antivibratiles, des plaques de plâtre et un matelas de laine minérale.</p>
<p>Ses limites sont nettes. Le faux plafond réduit la hauteur sous plafond de 5 à 25 cm ; il ne fonctionne que si les transmissions latérales sont maîtrisées, sans quoi il faut aussi doubler les murs ; et un doublage de plafond n'assure qu'une protection partielle contre les bruits de chocs du plancher du dessus. Dans un appartement ancien, il masque aussi les moulures : à peser avant de décider.</p>""",
                "pros": ["Réduit les bruits aériens venant du dessus", "Travaux chez vous, sans intervenir chez le voisin", "Plaques de plafond à effet décoratif possibles, selon Saint-Gobain"],
                "cons": ["De 5 à 25 cm de hauteur perdus", "Protection seulement partielle contre les bruits de pas", "Masque les moulures d'un plafond ancien"],
            },
            {
                "id": "sol",
                "name": "Sol : revêtement souple, sous-couche ou chape flottante",
                "best_for": "Les bruits de pas transmis au voisin du dessous",
                "watch": "Seuils et portes à reprendre, règlement de copropriété",
                "body": """<p>Pour l'ADEME, isoler le plancher est la meilleure solution contre les bruits de chocs, claquements de talons ou chutes d'objets, qui se transmettent dans toute la structure. Trois techniques : un revêtement souple (moquette épaisse, dalle souple), qui n'atténue que les bruits d'impact, de 15 à 30 dB selon les produits ; un carrelage ou un parquet posé sur une sous-couche acoustique mince, entre le support et le nouveau revêtement ; une chape flottante, très efficace mais plus onéreuse et complexe, dont la réalisation doit être irréprochable, car « un seul point dur diminue très fortement le résultat ». Le repère est l'indice ΔLw, à choisir entre 15 et 22 selon l'ADEME ; l'épaisseur de l'isolant peut imposer de reprendre les seuils et de détalonner les portes pour maintenir la ventilation.</p>
<p>C'est donc surtout une solution pour ne pas gêner le voisin du dessous, et inversement : contre les pas de l'étage supérieur, La Maison Saint-Gobain évoque aussi une sous-couche résiliente mince posée sous le revêtement du voisin. En copropriété, le règlement peut imposer des exigences acoustiques quand on change de revêtement : voir notre article sur les <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété</a> et notre guide des <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">revêtements de sol</a>.</p>""",
                "pros": ["Le traitement le plus efficace des bruits de chocs", "Revêtement souple : solution simple", "Protège le voisin du dessous lors d'un changement de sol"],
                "cons": ["Ne protège pas des bruits venant du dessus", "Chape flottante lourde et délicate en rénovation", "Seuils et portes à reprendre selon l'épaisseur"],
            },
            {
                "id": "porte-paliere",
                "name": "Porte palière : joints, seuil ou bloc-porte acoustique",
                "best_for": "Les bruits de la cage d'escalier et du palier",
                "watch": "Aspect du palier souvent encadré dans l'immeuble",
                "body": """<p>Pour améliorer une porte palière, l'ADEME indique deux pistes : augmenter l'épaisseur du vantail, si les charnières supportent la surcharge, et poser des joints d'étanchéité en périphérie ainsi qu'une barre de seuil. Elle prévient que ces interventions sont délicates, plus encore sur les portes anciennes d'immeubles collectifs, souvent soumises à des exigences d'homogénéité d'aspect sur un même palier. En cas de remplacement, elle conseille de se fier au label Acotherm, qui garantit la performance acoustique. La Maison Saint-Gobain cite les portes blindées et les portes en aluminium avec un isolant dans l'âme comme les plus performantes contre la transmission du bruit.</p>
<p>Le principe vaut pour tout le logement : selon l'ADEME, une bonne isolation acoustique suppose une bonne étanchéité à l'air. Un jour sous une porte laisse passer l'air, donc le bruit, comme le rappelle aussi notre guide des <a href="/guides/porte-interieure-battante-coulissante-ou-galandage.html">portes intérieures</a>.</p>""",
                "pros": ["Joints et barre de seuil : intervention légère", "Label Acotherm pour choisir un bloc-porte neuf", "Améliore aussi l'étanchéité à l'air"],
                "cons": ["Aspect du palier à respecter", "Charnières à vérifier avant d'alourdir le vantail", "Sans effet sur les murs et les planchers"],
            },
            {
                "id": "correction",
                "name": "Tapis, rideaux, panneaux absorbants (correction acoustique)",
                "best_for": "Une pièce qui résonne, ou un logement loué",
                "watch": "Corrige la pièce, n'isole pas des voisins",
                "body": """<p>La Maison Saint-Gobain distingue la correction acoustique, qui améliore la façon dont les sons se propagent dans une pièce, et l'isolation phonique, qui bloque leur transmission grâce à un isolant performant posé dans les parois. Tapis, rideaux lourds et panneaux absorbants relèvent de la correction : utiles dans une pièce qui résonne, vide ou carrelée, ils ne coupent pas les voix du voisin.</p>
<p>Un locataire doit obtenir l'autorisation de son propriétaire avant des travaux d'isolation ; à défaut, l'ADEME cite des équipements amovibles « qui n'auront qu'une faible efficacité » : tapis, rideaux épais, panneaux d'isolation acoustique mobiles. À ne pas confondre avec un revêtement de sol souple, comme une moquette épaisse, qui atténue réellement les bruits d'impact transmis au voisin du dessous selon son guide (voir l'option sol ci-dessus).</p>""",
                "pros": ["Simple, sans travaux", "Possible pour un locataire", "Pièce plus agréable à vivre"],
                "cons": ["N'isole pas des bruits des voisins", "Faible efficacité selon l'ADEME", "Ne traite pas le chemin du bruit"],
            },
        ],
        "how_to_choose": """<p>Quatre questions avant de choisir.</p>
<ol>
<li><strong>Quel bruit ?</strong> Voix, musique, télévision et circulation sont des bruits aériens : on les traite par les parois, les portes et les fenêtres. Pas et chutes d'objets sont des bruits d'impact : seuls les planchers et leurs revêtements les traitent efficacement, rappelle l'ADEME. Coups de bélier ou souffle de la ventilation sont des bruits d'équipements, à traiter à la source : réducteur de pression ou antibélier sur les canalisations, silencieux sur les gaines de la VMC (voir notre guide de la <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC</a>).</li>
<li><strong>Par où passe-t-il ?</strong> Le bruit emprunte aussi les parois voisines : un faux plafond ou une cloison isolés déçoivent si ces transmissions latérales ne sont pas traitées.</li>
<li><strong>Quelle place pouvez-vous perdre ?</strong> De quelques centimètres pour un doublage mince à 25 cm de hauteur pour un plafond suspendu : dans un petit appartement, chaque centimètre compte.</li>
<li><strong>Qui doit donner son accord ?</strong> Fenêtres et porte palière touchent à l'aspect de l'immeuble, un changement de sol peut être encadré par le règlement de copropriété, et un locataire a besoin de l'accord de son propriétaire.</li>
</ol>
<p>Pour un projet important, l'ADEME conseille un diagnostic avant de commencer et, pour une façade très performante ou des travaux complexes, un acousticien ; ses pages renvoient aussi vers les conseillers France Rénov', qui donnent des conseils gratuits et personnalisés. Gardez en tête que l'échelle des décibels n'est pas linéaire : selon l'ADEME, une hausse de seulement 3 dB équivaut au doublement de l'intensité sonore.</p>""",
        "faq": [
            ("Comment s'isoler des bruits de pas du voisin du dessus ?",
             "<p>C'est le cas le plus difficile. Selon l'ADEME, les bruits de chocs se traitent efficacement par les planchers et leurs revêtements, donc chez le voisin : revêtement souple ou sous-couche acoustique sous son sol. De votre côté, un faux plafond désolidarisé n'assure qu'une protection partielle contre ces bruits et réduit la hauteur de 5 à 25 cm. En copropriété, parlez-en au voisin et au syndic, et relisez les clauses acoustiques du règlement.</p>"),
            ("Le survitrage suffit-il contre le bruit de la rue ?",
             "<p>Non : l'ADEME juge le survitrage posé sur une fenêtre à simple vitrage mal adapté à l'isolation acoustique. Elle conseille plutôt un double vitrage asymétrique, une nouvelle fenêtre posée sur le dormant existant ou, solution la plus sûre, une seconde fenêtre à au moins 12 cm de la première. Des joints d'étanchéité posés sur des menuiseries planes et en bon état réduisent déjà le bruit perçu d'environ 5 dB.</p>"),
            ("Le triple vitrage isole-t-il mieux du bruit ?",
             "<p>Pas selon l'ADEME : plus performant en thermique, il n'apporte pas de protection acoustique supplémentaire. Pour le bruit, c'est la différence d'épaisseur ou de nature entre les vitres qui compte, d'où le double vitrage asymétrique ou feuilleté acoustique ; l'épaisseur de la lame d'air joue surtout sur la performance thermique.</p>"),
            ("Une isolation thermique isole-t-elle aussi du bruit ?",
             "<p>Pas toujours. L'ADEME prévient que les isolants thermiques rigides (polystyrène expansé ou extrudé classiques, polyuréthane rigide) sont inefficaces, voire nuisibles en acoustique, et que les isolants minces n'ont aucun effet acoustique. Les systèmes associant un parement rigide et un isolant souple, comme une laine minérale, traitent le bruit et le froid : voir aussi notre guide de l'<a href=\"/guides/isolation-murs-par-l-interieur-quelle-technique.html\">isolation des murs par l'intérieur</a>.</p>"),
            ("Comment isoler une pièce pour jouer d'un instrument ?",
             "<p>Avec un spécialiste, conseille l'ADEME. Pour les instruments posés au sol, elle cite un plancher sur sous-couche souple en fibre résiliente, ou une « boîte dans la boîte » : murs, sol, plafond, porte et ventilation de la pièce entièrement isolés, avec une perte de 15 cm sur toutes les dimensions.</p>"),
        ],
        "sources": [
            ("ADEME — Isoler son logement du bruit, guide pratique (édition de décembre 2019)", "https://librairie.ademe.fr/ged/1955/guide-pratique-isoler-son-logement-du-bruit.pdf"),
            ("ADEME — Isolation phonique : comment réduire les nuisances sonores ? (publié le 20 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/proteger-bruit/isolation-phonique-reduire-nuisances-sonores"),
            ("La Maison Saint-Gobain — Isolation phonique du logement et isolant phonique (mis à jour le 28 mai 2026)", "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-l-isolation-du-logement/isolation-phonique-du-logement"),
        ],
        "cta": "Votre appartement à Paris est bruyant ? Nous venons voir le logement et vous proposons les travaux adaptés, fenêtres, doublage, faux plafond ou sol, dans un devis détaillé.",
    },
    {
        "slug": "finition-parquet-vitrificateur-huile-ou-cire",
        "title": "Finition parquet : vitrificateur, huile ou cire ?",
        "h1": "Finition du parquet : vitrificateur, huile, huile-cire ou cire, que choisir ?",
        "description": "Vitrificateur, huile, huile-cire ou cire : quelle finition de parquet choisir pour un appartement à Paris ? Aspect, entretien et réparations comparés.",
        "date": "2026-12-25",
        "read": 6,
        "image": "/img/og/finition-parquet-vitrificateur-huile-ou-cire.jpg",
        "intro": """<p>Un parquet ancien remis à nu, un parquet neuf livré brut, un sol fatigué que l'on veut rafraîchir avant de vendre ou de louer : à chaque fois, il faut choisir une <strong>finition de parquet</strong>. Vitrificateur, huile, huile-cire ou cire ne donnent ni le même aspect, ni le même entretien, et ne se réparent pas de la même façon. Mieux vaut trancher avant le chantier : pour passer ensuite à un vitrificateur, il faut poncer à nouveau tout le parquet.</p>
<p>Nous comparons ci-dessous quatre finitions, d'après deux guides de La Maison Saint-Gobain, {{lien:Saint-Gobain vitrifier parquet|« Vitrifier un parquet bois »}} (mis à jour le 11 janvier 2022) et {{lien:Saint-Gobain rénover parquet|« Rénover un parquet »}} (mis à jour le 17 septembre 2025), le {{lien:Blanchon guide entretien parquet|guide d'entretien}} et la {{lien:Blanchon fiche huile-cire|fiche technique de l'huile-cire}} du fabricant Blanchon (septembre 2019 et août 2025), et les pages de Bona sur la {{lien:Bona rénovation parquets|rénovation des parquets}} et la {{lien:Bona mise en huile parquet|mise en huile}}, consultés le 25 décembre 2026. Nous ne donnons pas de prix : ils dépendent de l'état du parquet, de la surface et du produit.</p>""",
        "verdict": """<ul>
<li><strong>Pour une pièce très passante et un entretien minimal :</strong> le vitrificateur, en mat ou ultra-mat si vous voulez garder l'aspect du bois.</li>
<li><strong>Pour garder le toucher du bois et pouvoir réparer par zone :</strong> l'huile, à condition de la nourrir régulièrement.</li>
<li><strong>Pour un compromis entre résistance et aspect naturel :</strong> l'huile-cire, plus résistante qu'une huile classique selon Bona, et qui se retouche aussi localement.</li>
<li><strong>Pour une chambre ou une pièce peu fréquentée, au style traditionnel :</strong> la cire, chaleureuse mais la moins résistante au quotidien.</li>
</ul>""",
        "options": [
            {
                "id": "vitrificateur",
                "name": "Vitrificateur (vernis)",
                "best_for": "Les pièces de passage, pour un entretien simple",
                "watch": "Ponçage complet à la pose, aération indispensable",
                "body": """<p>Vitrifier, c'est vernir le parquet pour le protéger : la finition forme un film à la surface du bois. La Maison Saint-Gobain lui reconnaît une bonne protection contre les rayures et les taches, une meilleure résistance dans les zones de fort passage et un entretien simple : dépoussiérage, puis serpillière bien essorée avec un savon doux, sans jamais laver à grande eau. Le fabricant annonce une protection de 10 à 15 ans selon les produits. L'aspect va du brillant, effet miroir, au mat, proche de l'huilé, avec la même performance ; Bona propose aussi des vitrificateurs ultra-mats qui donnent l'aspect du bois brut, et note que plus la brillance est élevée, plus la couleur du parquet ressort.</p>
<p>Les contreparties sont connues. La pose demande un parquet entièrement poncé, au moins deux couches et une excellente aération : Saint-Gobain rappelle que les vitrificateurs restent « plus chimiques » que les huiles et les cires, et déconseille la vitrification dans une pièce d'eau. Le délai avant de remarcher ou de remeubler dépend du produit : 48 heures après la seconde couche selon Saint-Gobain, de 3 à 7 jours selon la gamme chez Bona avant de poser un tapis ou des meubles lourds, et Blanchon conseille de laisser la finition durcir « à cœur » pendant 10 jours. Pour rénover un parquet vitrifié, Blanchon décrit un décapage suivi d'un produit rénovateur, et Bona un ponçage complet pour un parquet fortement usé.</p>""",
                "pros": ["Bonne résistance aux rayures et aux taches", "Entretien courant simple", "Du brillant à l'ultra-mat, aspect bois brut possible", "Protection annoncée de 10 à 15 ans selon les produits"],
                "cons": ["Ponçage complet obligatoire avant la pose", "Produit « plus chimique » : aération indispensable", "Déconseillé en pièce d'eau", "Pas de retouche localisée dans les guides consultés"],
            },
            {
                "id": "huile",
                "name": "Huile (imprégnation)",
                "best_for": "Un parquet ancien dont on veut garder le toucher",
                "watch": "Entretien périodique, chiffons imbibés inflammables",
                "body": """<p>L'huile pénètre dans le bois au lieu de former un film : Bona explique que le parquet est alors protégé « par saturation », et que l'huile préserve le toucher naturel du bois. La Maison Saint-Gobain la présente comme une finition d'aspect traditionnel, facile d'entretien et résistante aux rayures, même en passage intensif. Des huiles teintées permettent aussi de changer la couleur du sol.</p>
<p>Son grand atout est la réparation : Blanchon indique qu'une zone abîmée se reprend par un ponçage local à l'abrasif fin, puis une nouvelle imprégnation avec l'huile d'origine, pour éviter une différence de teinte. En contrepartie, le parquet doit être « nourri dans le temps » : une huile d'entretien s'applique périodiquement, dès que la surface perd son lustre selon Blanchon. À la pose, Bona compte au moins 16 heures de séchage entre les couches et avant utilisation, puis une semaine avant de laver le sol ou de remettre les tapis. Attention aux chiffons imbibés d'huile, inflammables : le fabricant conseille de les mouiller et de les enfermer dans un sac bien fermé.</p>""",
                "pros": ["Toucher naturel du bois conservé", "Réparation localisée possible", "Huiles teintées pour changer la couleur", "Entretien courant simple"],
                "cons": ["Huile d'entretien à remettre régulièrement", "Sensibilité à l'usure signalée par Bona", "Une semaine avant de laver le sol (Bona)", "Chiffons imbibés à neutraliser après usage"],
            },
            {
                "id": "huile-cire",
                "name": "Huile-cire (huile dure)",
                "best_for": "Un compromis entre résistance et aspect naturel",
                "watch": "Entretien régulier, produit inflammable à la pose",
                "body": """<p>L'huile-cire, aussi appelée huile dure, imprègne le bois comme une huile. Bona présente son huile-cire comme plus résistante qu'une huile classique et plus simple à retoucher localement. Selon la fiche technique de Blanchon, elle pénètre profondément dans les parquets en bois massif, en contreplaqué ou en liège, sans surépaisseur à la surface, avec un aspect soyeux, en incolore ou en teintes.</p>
<p>La même fiche détaille les contraintes : support poncé et sec, pas d'application en dessous de 12 °C, deux couches très fines, dureté définitive après 8 à 10 jours et occupation des pièces 2 à 4 jours après la dernière couche. L'entretien passe par un savon pour parquets huilés et, selon l'aspect, une huile d'entretien une à deux fois par mois. Une brûlure ou un choc se reprend en ponçant la zone avant de la réimprégner. Le produit est inflammable : on l'applique dans une pièce bien ventilée, et les chiffons et pads se nettoient aussitôt ou se conservent dans l'eau.</p>""",
                "pros": ["Plus résistante qu'une huile classique, selon Bona", "Retouches localisées possibles", "Aspect naturel et soyeux, incolore ou teinté"],
                "cons": ["Huile d'entretien régulière", "Plusieurs jours avant de réoccuper la pièce", "Produit inflammable, pose en pièce bien ventilée"],
            },
            {
                "id": "cire",
                "name": "Cire (encaustique)",
                "best_for": "Une chambre ou une pièce peu passante, au style traditionnel",
                "watch": "Résistance au quotidien, entretien à la cire et lustrage",
                "body": """<p>C'est la finition traditionnelle du parquet, que Blanchon qualifie de chaleureuse. La Maison Saint-Gobain lui prête un aspect naturel et une odeur agréable, et indique que le parquet ciré est le plus demandé pour le style traditionnel. La cire s'applique à la brosse souple ou au chiffon, en deux à trois couches.</p>
<p>Elle est en revanche moins résistante aux épreuves du quotidien : Saint-Gobain la conseille pour une pièce moins fréquentée, avec des {{lien:Amazon patins feutre|patins en feutre}} sous les meubles. L'entretien est particulier : Blanchon recommande un nettoyage à sec (aspirateur ou balai), puis une encaustique ou une cire liquide en deux couches, lustrée une fois sèche au chiffon de laine ou à la cireuse. Et pour passer plus tard à un vitrificateur, il faudra poncer méthodiquement le parquet, rappelle Saint-Gobain.</p>""",
                "pros": ["Aspect naturel et chaleureux", "Odeur agréable", "Finition traditionnelle, la plus demandée pour ce style selon Saint-Gobain"],
                "cons": ["Moins résistante au quotidien", "Nettoyage à sec, cire et lustrage à refaire", "Ponçage complet pour passer ensuite à un vitrificateur"],
            },
        ],
        "how_to_choose": """<p>Trois questions permettent de trancher.</p>
<ol>
<li><strong>Quelle pièce, quel passage ?</strong> Entrée, séjour ou couloir : le vitrificateur, ou une huile ou une huile-cire bien entretenue. Chambre ou bureau peu fréquentés : l'huile ou la cire conviennent. Salle de bains : Saint-Gobain déconseille la vitrification en pièce d'eau, et notre guide <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">revêtement de sol</a> rappelle que le parquet craint l'eau stagnante.</li>
<li><strong>Combien de temps pour l'entretien ?</strong> Un parquet vitrifié se contente d'un dépoussiérage et d'une serpillière bien essorée. Un parquet huilé ou à l'huile-cire demande une huile d'entretien régulière, un parquet ciré une cire et un lustrage.</li>
<li><strong>Le parquet peut-il encore être poncé ?</strong> Ces finitions se posent sur un bois poncé, et Saint-Gobain rappelle que les ponçages successifs affaiblissent la couche d'usure : sur un contrecollé, vérifiez son épaisseur. Pour un contrecollé déjà vitrifié, à couche d'usure fine, Bona propose une survitrification, plus rapide qu'une rénovation complète.</li>
</ol>
<p>Saint-Gobain conseille de commencer par un diagnostic du sol (rayures, taches, petits trous, planéité) avant de décider. Pour tous les produits, comparez l'{{lien:Écologie étiquetage COV|étiquette d'émissions dans l'air intérieur}}, obligatoire depuis le 1er septembre 2013 sur les vernis, les peintures et les revêtements de sol, de A+ (très faibles émissions) à C (fortes émissions), et aérez largement pendant et après la pose. Si le parquet est trop abîmé pour être rénové, notre <a href="/estimateurs/?t=parquet">simulateur de prix</a> donne des fourchettes sourcées pour en poser un neuf.</p>""",
        "faq": [
            ("Quelle est la finition de parquet la plus résistante ?",
             "<p>Pour les pièces de passage, le vitrificateur : selon La Maison Saint-Gobain, il protège bien des rayures et des taches, pour 10 à 15 ans selon les produits. Le même fabricant juge l'huile résistante aux rayures, même en passage intensif, si elle est entretenue, et Bona présente l'huile-cire comme plus résistante qu'une huile classique. La cire est la moins résistante au quotidien.</p>"),
            ("Peut-on vitrifier un parquet ciré ou huilé ?",
             "<p>Oui, mais après un ponçage complet : La Maison Saint-Gobain précise qu'on ne peut appliquer le vitrificateur qu'après avoir poncé méthodiquement le parquet. Sur un parquet contrecollé, vérifiez d'abord que la couche d'usure permet ce ponçage.</p>"),
            ("Un parquet vitrifié mat ressemble-t-il à un parquet huilé ?",
             "<p>C'est l'idée : La Maison Saint-Gobain décrit le mat comme un rendu proche de l'huilé, avec la même performance que le satiné ou le brillant, et Bona propose des vitrificateurs ultra-mats qui donnent l'aspect et le toucher du bois brut. La protection reste celle d'un vernis, qui forme un film en surface.</p>"),
            ("Combien de temps attendre avant de remettre les meubles ?",
             "<p>Cela dépend du produit. Pour un vitrificateur, La Maison Saint-Gobain indique 48 heures après la seconde couche, et Bona de 3 à 7 jours selon la gamme avant de poser des tapis ou des meubles lourds. Pour l'huile-cire de Blanchon, les pièces se réoccupent 2 à 4 jours après la dernière couche. Suivez toujours la fiche technique du produit utilisé.</p>"),
            ("Comment entretenir un parquet huilé ?",
             "<p>Avec un savon pour parquets huilés et une serpillière bien essorée, jamais à grande eau, puis une huile d'entretien dès que la surface perd son lustre, selon Blanchon. Une zone abîmée se reprend par un ponçage local, suivi d'une nouvelle couche de la même huile.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Vitrifier un parquet bois : bonne ou mauvaise idée ? (mis à jour le 11 janvier 2022)", "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/vitrifier-parquet-bois"),
            ("La Maison Saint-Gobain — Rénover un parquet : conseils et bonnes pratiques (mis à jour le 17 septembre 2025)", "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/comment-renover-un-parquet"),
            ("Blanchon — Guide d'entretien « Préserver la beauté de votre parquet » (septembre 2019)", "https://www.blanchon.com/media/docs-pdf/GuideEntretien-10-19.pdf"),
            ("Blanchon — Fiche technique Huile-Cire (août 2025)", "https://www.blanchon.com/media/docs-pdf/blanchon-ft-huile-cire-2025.pdf"),
            ("Bona — Rénovation des parquets (consulté le 25 décembre 2026)", "https://www.bona.com/fr/consommateurs/renovation-des-parquets2"),
            ("Bona — Mise en huile d'un parquet (consulté le 25 décembre 2026)", "https://www.bona.com/fr/consommateurs/diy/mise-en-huile-d-un-parquet"),
            ("Ministère de la Transition écologique — Étiquetage des produits de construction et de décoration (mis à jour le 28 septembre 2020)", "https://www.ecologie.gouv.fr/politiques-publiques/etiquetage-produits-construction"),
        ],
        "cta": "Vous voulez rénover un parquet ancien à Paris ? Nous venons voir l'état des lames et du support, puis vous proposons la finition adaptée à chaque pièce dans un devis détaillé.",
    },
    {
        "slug": "wc-suspendu-a-poser-ou-broyeur",
        "title": "WC suspendu, à poser ou broyeur : que choisir ?",
        "h1": "WC suspendu, WC à poser, broyeur ou lavant : lequel choisir pour votre appartement ?",
        "description": "WC suspendu, WC à poser, WC broyeur ou lavant : entretien, travaux, règles parisiennes du broyeur. Notre comparatif pour choisir vos toilettes à Paris.",
        "date": "2026-12-23",
        "read": 6,
        "image": "/img/og/wc-suspendu-a-poser-ou-broyeur.jpg",
        "intro": """<p>On change rarement de toilettes, et presque toujours à l'occasion d'une rénovation : salle de bain refaite, WC séparé créé, appartement entièrement repris. Le choix entre un <strong>WC suspendu</strong>, un WC à poser, un broyeur ou un WC lavant se joue moins sur l'allure que sur ce qu'il y a derrière : la place pour un bâti-support, la position de l'évacuation, une prise électrique, et, à Paris, des règles précises pour le broyeur.</p>
<p>Nous comparons ci-dessous quatre solutions, d'après deux guides de La Maison Saint-Gobain, {{lien:Saint-Gobain choisir ses WC|« Comment choisir son WC ? »}} et {{lien:Saint-Gobain WC suspendu|« Bien choisir son WC suspendu »}} (tous deux mis à jour le 19 février 2026), et la page de la Ville de Paris {{lien:Paris WC broyeur|« Ce qu'il faut savoir pour installer un WC broyeur »}} (mise à jour le 20 avril 2026), consultés le 23 décembre 2026. Nous ne donnons pas de prix : ils dépendent du modèle et surtout des travaux autour.</p>""",
        "verdict": """<ul>
<li><strong>Pour une rénovation complète de salle de bain ou de WC :</strong> le WC suspendu, plus facile à entretenir et plus discret, si l'on peut loger le bâti-support et son coffrage.</li>
<li><strong>Pour remplacer des toilettes sans toucher aux murs :</strong> le WC à poser, simple et fiable, sur l'évacuation existante.</li>
<li><strong>Pour créer des toilettes loin de la colonne d'évacuation :</strong> le broyeur, seulement si un WC classique est techniquement impossible et avec l'accord de la copropriété à Paris.</li>
<li><strong>Pour le confort et l'hygiène :</strong> le WC lavant, ou un abattant lavant sur une cuvette existante, à condition de prévoir l'alimentation électrique.</li>
</ul>""",
        "options": [
            {
                "id": "suspendu",
                "name": "WC suspendu sur bâti-support",
                "best_for": "Une salle de bain ou des toilettes entièrement refaites",
                "watch": "Place pour le bâti et le coffrage, trappe de visite",
                "body": """<p>La cuvette est fixée au mur à quelques centimètres du sol ; le réservoir, les raccordements d'eau et l'évacuation sont cachés dans un bâti-support, lui-même masqué par un coffrage. Seules la cuvette et la plaque de commande restent visibles. La Maison Saint-Gobain cite ses atouts : un sol dégagé qui se nettoie facilement, une chasse intégrée au coffrage donc plus silencieuse, et une hauteur réglable à la pose (de l'ordre de 40 à 50 cm selon le fabricant), utile pour les personnes âgées, mais définitive une fois l'installation terminée.</p>
<p>La contrepartie est le chantier. Le bâti se fixe au mur, au sol, ou aux deux : le fabricant prévoit une fixation murale sur brique, béton ou parpaing, et une fixation au sol quand le mur n'est pas assez solide, le bois étant déconseillé. Dans un immeuble ancien, c'est un point à vérifier avant de choisir. Il faut aussi prévoir une trappe de visite pour garder l'accès aux canalisations et au mécanisme, et choisir un coffrage adapté (plaque de plâtre carrelée, panneau peint, verre).</p>""",
                "pros": ["Sol libre sous la cuvette, entretien facilité", "Réservoir caché, chasse plus silencieuse", "Hauteur réglable à la pose", "Aspect épuré, coffrage qui peut servir d'étagère"],
                "cons": ["Travaux plus lourds : bâti, coffrage, finitions", "Prend un peu de profondeur dans la pièce", "Mécanisme accessible seulement par la plaque ou une trappe", "Hauteur non modifiable ensuite"],
            },
            {
                "id": "a-poser",
                "name": "WC à poser (au sol)",
                "best_for": "Remplacer des toilettes existantes sans travaux de murs",
                "watch": "Entretien autour du pied, position de l'évacuation",
                "body": """<p>C'est la solution traditionnelle : la cuvette repose au sol, fixée par des vis, et le réservoir se raccorde simplement à l'arrivée d'eau. La Maison Saint-Gobain la présente comme fiable, avec un très large choix de modèles, des plus contemporains aux styles anciens qui conviennent bien aux appartements haussmanniens.</p>
<p>Son défaut principal est l'entretien : le pied de la cuvette et l'arrière du réservoir sont moins faciles à nettoyer. Elle suppose aussi une évacuation déjà en place au bon endroit. Pour les petits WC parisiens, le fabricant signale des cuvettes « gain de place », moins profondes, et des modèles d'angle dont le réservoir s'adapte au mur. Les cuvettes sans bride, plus simples à nettoyer, existent aussi en version à poser.</p>""",
                "pros": ["Pose simple, sans bâti ni coffrage", "Raccordement direct sur l'évacuation existante", "Très grand choix, y compris modèles anciens", "Modèles gain de place et d'angle pour les petits WC"],
                "cons": ["Nettoyage moins facile autour du pied", "Réservoir et tuyaux apparents", "Moins de liberté pour déplacer les toilettes"],
            },
            {
                "id": "broyeur",
                "name": "WC broyeur",
                "best_for": "Créer des toilettes là où un raccordement classique est impossible",
                "watch": "Règles strictes à Paris, électricité, bruit",
                "body": """<p>Le broyeur réduit les matières et les refoule dans une canalisation de faible diamètre, ce qui permet d'installer des toilettes loin de la colonne d'évacuation. La Maison Saint-Gobain le décrit en version « WC complet » ou en broyeur seul, posé derrière un WC à sortie horizontale, et note que les modèles sont de plus en plus silencieux. Il lui faut en revanche une alimentation électrique, et il ne fonctionne pas pendant une coupure de courant.</p>
<p>À Paris, la Ville est claire : l'installation est <strong>interdite dans un logement qui dispose déjà de toilettes</strong>, et quand la pose d'un WC classique est techniquement possible. Il faut d'abord l'accord de la copropriété, voté en assemblée générale ; la Ville conseille de remettre au syndic une description de l'installation, un plan du logement et un plan de l'étage montrant le chemin de la canalisation jusqu'à la colonne d'eaux-vannes. L'autorisation de la Ville n'est plus demandée, mais l'installation reste encadrée par le code de la santé publique et un arrêté du 10 juillet 2024 : raccordement direct et exclusif sur une canalisation d'eaux-vannes ventilée, pas de remontée sur le conduit, isolation phonique renforcée, électricité conforme. En cas de désordres, des sanctions sont possibles.</p>""",
                "pros": ["Permet des toilettes loin de l'évacuation", "Canalisation de petit diamètre, facile à faire passer", "Existe en WC complet ou en broyeur seul"],
                "cons": ["Interdit à Paris si le logement a déjà des toilettes ou si un WC classique est possible", "Accord de l'assemblée générale nécessaire", "Électricité obligatoire, hors service en cas de coupure", "Bruit à traiter, entretien du mécanisme"],
            },
            {
                "id": "lavant",
                "name": "WC lavant (ou abattant lavant)",
                "best_for": "Le confort et l'hygiène, notamment pour les personnes âgées",
                "watch": "Prise électrique à prévoir près de la cuvette",
                "body": """<p>Le WC lavant, parfois appelé WC japonais, réunit toilettes et bidet : jet d'eau tempéré, séchage à air chaud sur les modèles haut de gamme, filtration des odeurs, autonettoyage. La Maison Saint-Gobain souligne qu'il reste peu répandu en France et que son prix est élevé.</p>
<p>Il existe en version suspendue ou à poser, et sous forme d'abattant lavant qui s'adapte à une cuvette existante. Dans tous les cas, il faut une alimentation électrique à proximité : un point à prévoir avec l'électricien dès la conception, en respectant les règles des pièces d'eau. Si le budget est serré, l'abattant lavant permet d'essayer le principe sans changer toute l'installation.</p>""",
                "pros": ["Hygiène et confort d'usage", "Version abattant pour équiper une cuvette existante", "Fonctions d'autonettoyage et de filtration des odeurs"],
                "cons": ["Prix élevé selon le fabricant", "Alimentation électrique obligatoire", "Plus d'éléments techniques à entretenir"],
            },
        ],
        "how_to_choose": """<p>Trois questions suffisent le plus souvent à trancher.</p>
<ol>
<li><strong>Refaites-vous les murs de la pièce ?</strong> Si la salle de bain ou les toilettes sont entièrement reprises, le WC suspendu s'intègre au chantier : le bâti et le coffrage se posent avant les finitions, comme une <a href="/guides/douche-italienne-ou-receveur-extra-plat.html">douche à l'italienne</a>. Si vous changez seulement la cuvette, le WC à poser reste la solution la plus simple.</li>
<li><strong>Où est l'évacuation ?</strong> Déplacer des toilettes suppose de rejoindre la colonne d'eaux-vannes avec une pente suffisante. Si c'est impossible, le broyeur est la seule option, et à Paris seulement dans les conditions fixées par la Ville, après accord de l'assemblée générale (voir aussi <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a>).</li>
<li><strong>Quel mur reçoit le bâti ?</strong> Pour un WC suspendu, vérifiez la nature du mur et du sol : le fabricant prévoit une fixation au sol quand le mur n'est pas assez solide. Sur une cloison légère ou un plancher bois ancien, c'est à étudier avant de commander.</li>
</ol>
<p>Pensez enfin aux détails qui changent l'usage : abattant à frein de chute, cuvette sans bride plus facile à nettoyer, plaque de commande de bonne qualité (le fabricant note que l'entrée de gamme s'use plus vite), barres de maintien si besoin. Pour situer le budget global d'une salle de bain, notre <a href="/estimateurs/?t=salle-de-bain">simulateur de prix</a> donne des fourchettes issues de sources datées.</p>""",
        "faq": [
            ("WC suspendu ou WC à poser : lequel est le plus facile à entretenir ?",
             "<p>Le WC suspendu. La cuvette ne touche pas le sol et le réservoir est caché dans le coffrage, ce qui facilite le nettoyage, selon La Maison Saint-Gobain. Le WC à poser est moins pratique à nettoyer autour du pied et derrière le réservoir.</p>"),
            ("Peut-on installer un WC suspendu dans un appartement ancien ?",
             "<p>Oui, dans la plupart des cas, mais il faut vérifier le support. Le bâti-support se fixe au mur (brique, béton, parpaing), au sol si le mur n'est pas assez solide, ou aux deux ; le bois est déconseillé. Il faut aussi la place pour le coffrage et une trappe de visite.</p>"),
            ("A-t-on le droit d'installer un WC broyeur à Paris ?",
             "<p>Seulement sous conditions. Selon la Ville de Paris, c'est interdit dans un logement qui a déjà des toilettes et quand un WC classique est techniquement possible. Il faut l'accord de l'assemblée générale de copropriété, et l'installation doit respecter l'arrêté du 10 juillet 2024 (raccordement sur les eaux-vannes, isolation phonique, électricité conforme).</p>"),
            ("Un WC broyeur fonctionne-t-il pendant une coupure de courant ?",
             "<p>Non. La Maison Saint-Gobain rappelle que le broyeur a besoin d'une alimentation électrique et ne fonctionne pas en cas de coupure.</p>"),
            ("Peut-on transformer ses toilettes en WC lavant sans tout changer ?",
             "<p>Oui, avec un abattant lavant qui s'adapte à une cuvette existante. Il faut cependant une alimentation électrique à proximité, comme pour un WC lavant complet.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Comment choisir son WC ? (mis à jour le 19 février 2026)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/equipement-de-la-salle-de-bain/comment-bien-choisir-ses-wc"),
            ("La Maison Saint-Gobain — Bien choisir son WC suspendu (mis à jour le 19 février 2026)", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/equipement-de-la-salle-de-bain/choisir-wc-suspendu"),
            ("Ville de Paris — Ce qu'il faut savoir pour installer un WC broyeur dans votre logement (mis à jour le 20 avril 2026)", "https://www.paris.fr/pages/installer-un-wc-broyeur-dans-votre-logement-27225"),
        ],
        "cta": "Vous refaites une salle de bain ou des toilettes à Paris ? Nous vérifions l'évacuation, les murs et le passage des réseaux, puis vous proposons la solution adaptée dans un devis détaillé.",
    },
    {
        "slug": "porte-interieure-battante-coulissante-ou-galandage",
        "title": "Porte intérieure : battante, coulissante ou à galandage ?",
        "h1": "Porte intérieure : battante, coulissante en applique, à galandage, pliante ou pivotante ?",
        "description": "Porte intérieure battante, coulissante en applique, à galandage, pliante ou pivotante : place gagnée, bruit, travaux à prévoir dans un appartement parisien.",
        "date": "2026-12-20",
        "read": 7,
        "image": "/img/og/porte-interieure-battante-coulissante-ou-galandage.jpg",
        "intro": """<p>Dans un appartement parisien, une porte qui s'ouvre, c'est un coin de pièce qu'on ne peut pas meubler. Le choix d'une <strong>porte intérieure</strong> se joue donc autant sur son mode d'ouverture que sur son allure : la place qu'elle prend, le bruit qu'elle arrête, et les travaux qu'elle impose à la cloison.</p>
<p>Nous comparons ci-dessous cinq types d'ouverture, d'après deux guides de La Maison Saint-Gobain, {{lien:Saint-Gobain porte intérieure|« Porte intérieure : comment faire le bon choix ? »}} (mis à jour le 12 novembre 2026) et {{lien:Saint-Gobain porte de chambre|« Bien choisir sa porte intérieure »}} (mis à jour le 22 juillet 2026), et deux pages de l'ADEME, {{lien:ADEME bruit|« Isolation phonique : comment réduire les nuisances sonores ? »}} (publiée le 20 novembre 2025) et {{lien:ADEME choisir ventilation|« Quel système de ventilation choisir pour assainir l'air ? »}} (publiée le 3 novembre 2025), consultés le 20 décembre 2026. La Maison Saint-Gobain appartient à un groupe de fabricants et de distributeurs de matériaux, qui met en avant ses produits : nous n'en retenons que les caractéristiques générales. Aucun prix ici : le coût dépend de la porte, du système et surtout des travaux de cloison. Pour un ordre de grandeur de vos travaux, voir notre <a href="/estimateurs/">simulateur de prix</a>.</p>""",
        "verdict": """<ul>
<li><strong>Pour une chambre ou un bureau où le calme compte :</strong> la porte battante, pleine et bien posée, quand on a la place de son débattement.</li>
<li><strong>Pour gagner de la place quand on refait la cloison :</strong> la porte à galandage, la moins encombrante, à prévoir dès le début du chantier.</li>
<li><strong>Pour gagner de la place sans gros travaux :</strong> la coulissante en applique, posée sur une cloison existante, si un pan de mur peut rester libre.</li>
<li><strong>Quand rien d'autre ne passe :</strong> la porte pliante, économique et simple à poser, moins bonne contre le bruit.</li>
<li><strong>Pour un grand volume et un effet d'architecture :</strong> la porte pivotante, qui demande de l'espace.</li>
</ul>""",
        "options": [
            {
                "id": "battante",
                "name": "Porte battante",
                "best_for": "Les chambres et les bureaux, quand la pièce laisse la place d'ouvrir",
                "watch": "Débattement : la surface balayée par la porte reste inutilisable",
                "body": """<p>C'est l'ouverture la plus courante : la porte tourne sur ses paumelles et se rabat contre le mur. La Maison Saint-Gobain la décrit comme la plus répandue, mais aussi la plus encombrante en raison de son débattement ; il faut vérifier qu'elle ne butera pas sur un meuble et ne masquera pas un interrupteur une fois ouverte.</p>
<p>Son avantage est acoustique : un vantail rigide qui vient s'appuyer sur un cadre ferme mieux qu'un panneau qui glisse. Le fabricant recommande, pour une bonne isolation phonique, une porte pleine en bois massif, posée avec soin pour éviter les ponts phoniques, et note que les portes thermoformées, très courantes, restent limitées sur ce point. L'âme de la porte fait la différence : pleine, elle est plus lourde, plus résistante et plus isolante ; creuse, elle est alvéolaire (la moins chère, fragile aux chocs) ou tubulaire, plus résistante et meilleure contre le bruit.</p>
<p>En rénovation, c'est aussi la solution la plus simple : selon le même guide, un bloc-porte « rénovation » se pose sur l'ancienne huisserie, ce qui évite des travaux lourds et poussiéreux. Dans un immeuble ancien, on peut ainsi garder les bâtis d'origine. Le sens d'ouverture (poignée à gauche ou à droite) se choisit en fonction de l'aménagement.</p>""",
                "pros": ["Meilleure fermeture contre le bruit, surtout en porte pleine", "Pose simple, y compris sur une huisserie existante", "Le plus grand choix de modèles et de finitions", "Aucune intervention sur la cloison"],
                "cons": ["Débattement qui condamne une partie de la pièce", "Peut gêner un meuble, un radiateur ou un interrupteur", "Peu adaptée aux très petites pièces et aux couloirs étroits"],
            },
            {
                "id": "galandage",
                "name": "Porte coulissante à galandage",
                "best_for": "Une petite pièce ou une salle d'eau, quand la cloison est créée ou refaite",
                "watch": "Travaux de cloison, réseaux à déplacer",
                "body": """<p>La porte à galandage coulisse à l'intérieur de la cloison et disparaît quand elle est ouverte. Sans débattement, elle est la moins encombrante de toutes : La Maison Saint-Gobain évoque de l'ordre d'un mètre carré libéré par porte, que l'on récupère pour le mobilier, et note qu'elle tend à remplacer la porte battante dans la construction neuve.</p>
<p>La contrainte est dans le mur. Selon le fabricant, elle ne se pose que dans une cloison en plaques de plâtre sur ossature métallique ; en rénovation, il faut donc remplacer ou modifier une partie de la cloison, et disposer d'une largeur de mur suffisante pour loger le vantail. La partie de cloison qui reçoit le châssis n'accueille en général plus de gaines : prises, interrupteurs et canalisations sont à prévoir ailleurs. C'est une décision de début de chantier, à prendre en même temps que le choix de la <a href="/guides/cloison-interieure-plaque-de-platre-carreau-brique-ou-verriere.html">cloison</a>.</p>
<p>Certains systèmes sont livrés complets, d'autres acceptent presque n'importe quelle porte jusqu'à 40 mm d'épaisseur, y compris vitrée. Côté bruit, le fabricant indique qu'elle isole comme une porte classique, sauf en version verre, à condition d'éviter les jours importants en partie basse. La cloison doit être parfaitement verticale, sans quoi les frottements rayent la porte.</p>""",
                "pros": ["Aucun débattement : la place gagnée est maximale", "Les deux côtés du mur restent utilisables", "Invisible une fois ouverte", "Isolation au bruit comparable à une porte classique selon le fabricant (hors verre)"],
                "cons": ["Cloison à créer ou à refaire en partie", "Uniquement dans une cloison en plaques de plâtre sur ossature", "Pas de prise, d'interrupteur ni de tuyau dans la zone du châssis", "Mécanisme peu accessible une fois la cloison fermée"],
            },
            {
                "id": "applique",
                "name": "Porte coulissante en applique",
                "best_for": "Gagner de la place sur une cloison existante, sans la démolir",
                "watch": "Pan de mur à laisser libre, fermeture moins étanche",
                "body": """<p>Ici, la porte glisse le long du mur, suspendue à un rail fixé sur la cloison ou au plafond. La Maison Saint-Gobain la présente comme plus simple et moins coûteuse à installer qu'un galandage, en particulier sur une cloison déjà en place : on ne touche pas à l'épaisseur du mur. Le rail reste apparent, même si les fabricants en proposent de plus en plus discrets.</p>
<p>Elle supprime le débattement, mais pas l'encombrement : ouverte, elle occupe un pan de mur, où l'on ne peut placer ni meuble, ni prise, ni interrupteur. Des modèles à roulettes au sol existent pour les portes lourdes ; le fabricant prévient qu'ils usent les parquets, les stratifiés et les sols souples.</p>
<p>Reste le bruit. La porte passe devant l'ouverture sans s'y encastrer : il subsiste un jeu entre le vantail et le mur. Or l'ADEME rappelle qu'une bonne isolation acoustique suppose une bonne étanchéité à l'air. Nous la réservons donc aux pièces où le calme n'est pas la priorité : cuisine, dressing, buanderie, séparation entre une entrée et un séjour.</p>""",
                "pros": ["Pas de débattement", "Se pose sur une cloison existante, sans gros travaux", "Rail apparent qui peut devenir un élément de décor", "Compatible avec beaucoup de portes, y compris vitrées"],
                "cons": ["Mur condamné sur la largeur de la porte ouverte", "Fermeture moins étanche au bruit et aux odeurs", "Rail visible", "Roulettes au sol à éviter sur parquet et sols souples"],
            },
            {
                "id": "pliante",
                "name": "Porte pliante (accordéon)",
                "best_for": "Un placard, un cellier ou un recoin où aucune autre porte ne passe",
                "watch": "Bruit et tenue dans le temps",
                "body": """<p>La porte pliante est faite de panneaux articulés suspendus à un rail haut, qui se replient sur le côté de l'ouverture. La Maison Saint-Gobain la décrit comme économique, simple à poser et efficace pour gagner de la place : elle remplace souvent une ancienne porte battante, sans intervention sur la cloison, et son mécanisme demande peu de réglages. Elle est en plastique (souvent en PVC) ou en bois, et se ferme par un loquet ou un aimant.</p>
<p>Le même guide est clair sur ses limites : ses qualités acoustiques et esthétiques sont inférieures à celles des portes rigides, et on y recourt souvent quand aucune autre solution ne convient. Repliée, elle garde par ailleurs une certaine épaisseur dans le passage. Nous la conseillons pour fermer un rangement ou une pièce de service, rarement pour une chambre.</p>""",
                "pros": ["Très faible encombrement", "Pose simple à la place d'une porte battante", "Solution économique selon le fabricant", "Convient aussi pour fermer un placard"],
                "cons": ["Isolation au bruit faible", "Aspect moins soigné qu'une porte rigide", "Réduit un peu le passage une fois repliée"],
            },
            {
                "id": "pivotante",
                "name": "Porte pivotante",
                "best_for": "Un grand séjour ou une suite, pour l'effet d'architecture",
                "watch": "Espace nécessaire des deux côtés, sécurité des enfants",
                "body": """<p>La porte pivotante tourne autour d'un axe vertical, placé au centre ou décalé vers un bord, au lieu de paumelles fixées sur le côté. C'est un choix esthétique : La Maison Saint-Gobain souligne qu'elle demande un grand débattement et convient aux grands espaces. Une partie du vantail passe de chaque côté de l'ouverture, ce qui réduit le passage utile.</p>
<p>Le fabricant recommande fortement une version automatisée ou anti-pince-doigts quand il y a des enfants. Dans un appartement parisien, elle a sa place entre une entrée et un grand séjour, ou en grande hauteur sous des plafonds anciens ; pour une chambre ou une petite pièce, les autres solutions sont plus rationnelles.</p>""",
                "pros": ["Effet architectural fort", "Permet de grands vantaux", "Pas de rail apparent"],
                "cons": ["Grand débattement, des deux côtés", "Passage utile réduit par l'axe", "Risque de pincement : dispositif de sécurité conseillé avec des enfants", "Fermeture en général moins étanche qu'une porte battante sur cadre"],
            },
        ],
        "how_to_choose": """<p>Quatre questions permettent de trancher, pièce par pièce.</p>
<ol>
<li><strong>Refaites-vous la cloison ?</strong> Si oui, le galandage devient possible et mérite d'être étudié pour chaque petite pièce. Si la cloison reste en place, le choix se fait entre la porte battante, la coulissante en applique et la pliante.</li>
<li><strong>Quelle pièce ferme-t-elle ?</strong> Pour une chambre ou un bureau, la priorité est le bruit : porte battante à âme pleine, ou galandage soigné. Pour une salle d'eau ou des toilettes, l'intimité compte autant : évitez la coulissante en applique. Pour une cuisine, un dressing ou un cellier, toutes les solutions sont ouvertes. Pour une pièce sans fenêtre, La Maison Saint-Gobain suggère une porte vitrée, en verre dépoli si l'on veut préserver l'intimité.</li>
<li><strong>Quelle largeur de passage ?</strong> Le fabricant donne comme repères une hauteur standard de 2,04 m et des largeurs de 63 à 93 cm : 63 cm pour des toilettes, 73 cm pour une pièce de vie, 80 cm au minimum pour faire passer du mobilier encombrant ou un fauteuil roulant. Dans un immeuble ancien, les ouvertures sont rarement standard : les portes dites de rénovation peuvent être recoupées, et le sur-mesure reste fréquent.</li>
<li><strong>Que se passe-t-il autour ?</strong> Repérez les interrupteurs, les prises, les radiateurs et les meubles avant de choisir le sens d'ouverture ou le côté de coulissement. Une simple {{lien:Amazon butée de porte|butée de porte}} protège le mur ou le meuble voisin d'une porte battante.</li>
</ol>
<p>Dernier point, souvent oublié : la ventilation. Pour que l'air circule dans tout le logement, l'ADEME rappelle qu'il faut laisser un espace sous les portes intérieures, de 1 cm en général et jusqu'à 2 cm sous celles des pièces à fort débit comme la cuisine. Ce jour ne doit pas être supprimé au nom du bruit ou des courants d'air : voir notre <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">guide des VMC</a>. Et une porte neuve se peint ou se vernit comme une boiserie : voir notre <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">guide des finitions de peinture</a>.</p>""",
        "faq": [
            ("Quelle porte intérieure choisir pour gagner de la place ?",
             "<p>La porte à galandage est la moins encombrante : elle disparaît dans la cloison et libère les deux côtés du mur. Elle impose de créer ou de refaire une partie de la cloison. Sans travaux, la coulissante en applique supprime le débattement, mais occupe un pan de mur quand elle est ouverte ; la porte pliante dépanne dans les recoins.</p>"),
            ("Peut-on poser une porte à galandage dans une cloison existante ?",
             "<p>Pas telle quelle. Selon La Maison Saint-Gobain, la porte à galandage ne se pose que dans une cloison en plaques de plâtre sur ossature métallique : en rénovation, il faut remplacer ou modifier une partie de la cloison et disposer d'une largeur suffisante pour le vantail. Les prises et les tuyaux présents dans cette zone doivent être déplacés.</p>"),
            ("Une porte coulissante isole-t-elle du bruit ?",
             "<p>Cela dépend du système. Le fabricant indique qu'une porte à galandage isole comme une porte classique, sauf en verre. Une coulissante en applique laisse un jeu entre le vantail et le mur ; or l'ADEME rappelle qu'une bonne isolation acoustique suppose une bonne étanchéité à l'air. Pour une chambre, préférez une porte battante à âme pleine.</p>"),
            ("Faut-il laisser un jour sous les portes intérieures ?",
             "<p>Oui. L'ADEME indique qu'il faut laisser un espace sous les portes intérieures, de 1 cm en général et jusqu'à 2 cm pour les pièces à fort débit comme la cuisine, afin que l'air circule entre les pièces et que la ventilation fonctionne. Ne le bouchez pas après la pose d'un nouveau sol : faites recouper la porte si nécessaire.</p>"),
            ("Peut-on changer une porte sans changer le cadre ?",
             "<p>Souvent oui. La Maison Saint-Gobain cite les blocs-portes « rénovation », qui se posent sur l'ancienne huisserie et évitent des travaux lourds, ainsi que les portes de rénovation, qui peuvent être recoupées pour des dimensions hors standard. Dans un immeuble ancien, cela permet de conserver les bâtis d'origine.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Porte intérieure : comment faire le bon choix ? (mis à jour le 12 novembre 2026)", "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/porte-interieure-comment-faire-le-bon-choix"),
            ("La Maison Saint-Gobain — Bien choisir sa porte intérieure (mis à jour le 22 juillet 2026)", "https://www.lamaisonsaintgobain.fr/chambres/conseils/amenagement-de-la-chambre-coucher/bien-choisir-sa-porte-interieure"),
            ("ADEME — Isolation phonique : comment réduire les nuisances sonores ? (20 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/proteger-bruit/isolation-phonique-reduire-nuisances-sonores"),
            ("ADEME — Quel système de ventilation choisir pour assainir l'air ? (3 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/maison/travaux/systeme-ventilation-choisir"),
        ],
        "cta": "Vous refaites les cloisons ou les portes d'un appartement à Paris ? Nous regardons les passages, les réseaux et le mobilier prévu, puis vous proposons pour chaque pièce l'ouverture adaptée dans un devis détaillé.",
    },
    {
        "slug": "cloison-interieure-plaque-de-platre-carreau-brique-ou-verriere",
        "title": "Cloison : plaque de plâtre, carreau, brique ou verrière ?",
        "h1": "Cloison intérieure : plaque de plâtre, carreau de plâtre, béton cellulaire, brique ou verrière ?",
        "description": "Cloison intérieure en plaque de plâtre, carreau de plâtre, béton cellulaire, brique ou verrière : atouts, limites et bon usage dans un appartement parisien.",
        "date": "2026-12-18",
        "read": 7,
        "image": "/img/og/cloison-interieure-plaque-de-platre-carreau-brique-ou-verriere.jpg",
        "intro": """<p>Créer une chambre dans un grand séjour, fermer une cuisine, isoler un bureau, dessiner une salle d'eau : presque toute rénovation d'appartement passe par une <strong>cloison intérieure</strong>. Elle ne porte pas l'immeuble, mais elle engage le confort pour longtemps : le bruit entre les pièces, la lumière, ce qu'on pourra y accrocher, et le poids qu'elle ajoute sur un plancher ancien.</p>
<p>Nous comparons ci-dessous cinq solutions, d'après le guide {{lien:Saint-Gobain cloisons intérieures|« Cloisons intérieures de distribution : comment faire le bon choix »}} de La Maison Saint-Gobain (mis à jour le 7 mai 2025) et la page de l'ADEME {{lien:ADEME bruit|« Isolation phonique : réduire les nuisances sonores »}} (publiée le 20 novembre 2025), consultés le 18 décembre 2026. La Maison Saint-Gobain est un fabricant, qui met en avant ses propres produits : nous n'en retenons que les caractéristiques générales des matériaux. Aucun prix ici : le coût dépend de la surface, de la hauteur, des portes et des réseaux à passer. Pour un ordre de grandeur de vos travaux, voir notre <a href="/estimateurs/">simulateur de prix</a>.</p>""",
        "verdict": """<ul>
<li><strong>Le choix le plus polyvalent en appartement :</strong> la cloison en plaques de plâtre sur ossature métallique, légère, rapide à poser et déclinable (hydrofuge, acoustique, haute dureté).</li>
<li><strong>Pour une cloison massive et résistante, si le plancher le permet :</strong> le carreau de plâtre, à éviter en version pleine sur un plancher bois d'étage.</li>
<li><strong>Pour une pièce humide, quand on trouve l'artisan :</strong> le béton cellulaire, léger et naturellement hydrofuge.</li>
<li><strong>Pour la robustesse avant tout :</strong> la brique de terre cuite, lourde et peu isolante au bruit.</li>
<li><strong>Pour séparer sans perdre la lumière :</strong> la verrière, à réserver aux pièces où le calme n'est pas la priorité.</li>
</ul>""",
        "options": [
            {
                "id": "plaque-de-platre",
                "name": "Plaques de plâtre sur ossature métallique",
                "best_for": "La plupart des cloisons d'un appartement, y compris sur plancher ancien",
                "watch": "Qualité de la pose et fixation des charges lourdes",
                "body": """<p>C'est la cloison dite « sèche » : une ossature métallique, sur laquelle on visse des plaques de plâtre, avec une laine minérale entre les deux parements. La Maison Saint-Gobain la décrit comme plus simple et plus rapide à mettre en place qu'une cloison maçonnée, et moins salissante pour le chantier ; la plaque de plâtre est le matériau le plus utilisé pour ce type de cloison.</p>
<p>Son atout est de s'adapter au besoin par le choix de la plaque : hydrofuge pour une salle d'eau (parement vert), acoustique, haute dureté contre les chocs, résistante au feu. Côté bruit, le fabricant parle d'une isolation acoustique correcte « à condition que la pose soit parfaite » et conseille un sandwich plaque rigide, isolant souple, plaque rigide, idéalement avec deux plaques d'épaisseurs différentes. C'est le principe masse-ressort-masse que décrit l'ADEME pour les parois doubles : deux parements séparés par un isolant souple (laine minérale, laine de bois, laine de chanvre).</p>
<p>Sa légèreté en fait la solution naturelle sur les planchers bois des immeubles anciens. En contrepartie, une plaque standard ne porte pas n'importe quoi : meubles hauts de cuisine, écran ou bibliothèque demandent des plaques très haute dureté, que le fabricant présente comme la solution la plus performante pour les charges lourdes, ou des renforts prévus dans l'ossature avant la fermeture de la cloison.</p>""",
                "pros": ["Légère, adaptée aux planchers anciens", "Pose rapide et chantier propre", "Plaques spécialisées : hydrofuge, acoustique, haute dureté", "Passage facile des gaines dans l'ossature"],
                "cons": ["Performance acoustique très dépendante de la pose", "Charges lourdes à anticiper (plaque adaptée ou renforts)", "Sonne creux si elle est montée sans isolant"],
            },
            {
                "id": "carreau-de-platre",
                "name": "Carreaux de plâtre",
                "best_for": "Une cloison massive et résistante aux chocs, sur un support solide",
                "watch": "Poids, surtout en carreau plein",
                "body": """<p>Matériau traditionnel des cloisons maçonnées, le carreau de plâtre se monte à la colle. La Maison Saint-Gobain lui reconnaît une pose facile, une bonne résistance au feu et aux chocs, et la possibilité de monter des cloisons de grande hauteur : un atout sous les plafonds hauts des immeubles anciens, où une cloison en plaques demande une ossature et des parements renforcés au-delà de trois mètres. Il existe en trois épaisseurs (5, 7 et 10 cm), en version hydrofuge et haute dureté.</p>
<p>Deux familles : le carreau <strong>plein</strong>, le plus résistant et le plus isolant au bruit, mais le plus lourd, que le fabricant déconseille sur un plancher bois d'étage ; le carreau <strong>alvéolaire</strong>, plus léger, moins résistant mécaniquement. Les performances acoustiques restent « moyennes » selon le même guide, qui considère les cloisons maçonnées comme une base correcte à partir de 7 cm d'épaisseur. Dans un immeuble parisien à planchers bois, la question du poids doit être tranchée avant tout le reste.</p>""",
                "pros": ["Résistant aux chocs et au feu", "Permet les grandes hauteurs", "Supporte les charges lourdes, surtout en carreau plein", "Existe en hydrofuge"],
                "cons": ["Lourd : sol suffisamment solide indispensable", "Carreau plein déconseillé sur plancher bois d'étage", "Acoustique moyenne", "Chantier plus long et plus salissant qu'une cloison sèche"],
            },
            {
                "id": "beton-cellulaire",
                "name": "Carreaux de béton cellulaire",
                "best_for": "Une salle d'eau ou une cuisine, quand un artisan maîtrise le matériau",
                "watch": "Peu d'artisans le posent",
                "body": """<p>Le carreau de béton cellulaire est décrit par La Maison Saint-Gobain comme léger et solide, naturellement hydrofuge, ininflammable et performant sur le plan acoustique. Il existe en 7 et 10 cm d'épaisseur pour les cloisons et convient aux pièces sèches comme aux pièces humides.</p>
<p>Sur le papier, c'est un excellent compromis entre la légèreté d'une cloison sèche et la solidité d'une cloison maçonnée. Sa limite est pratique : le même guide note que le matériau reste peu répandu en France, avec peu d'artisans pour le mettre en œuvre, et que son prix freine encore son usage. Comme toute cloison maçonnée, sa pose est plus longue que celle d'une cloison en plaques.</p>""",
                "pros": ["Léger pour une cloison maçonnée", "Naturellement hydrofuge et ininflammable", "Bon comportement acoustique selon le fabricant"],
                "cons": ["Matériau peu répandu, peu d'artisans formés", "Pose plus longue qu'une cloison sèche", "Prix cité comme un frein par le même guide"],
            },
            {
                "id": "brique-terre-cuite",
                "name": "Briques de terre cuite",
                "best_for": "Une cloison robuste, dans une pièce humide, sur un plancher qui supporte le poids",
                "watch": "Poids et faible isolation au bruit",
                "body": """<p>La cloison en briques creuses de terre cuite est la plus traditionnelle : on en trouve dans beaucoup d'immeubles anciens. La Maison Saint-Gobain la décrit comme assez lourde, difficile à installer, ce qui pèse sur la main-d'œuvre, et peu performante en isolation phonique. Son principal avantage est la robustesse.</p>
<p>Le guide lui reconnaît aussi deux qualités : elle régule l'humidité ambiante et elle est naturellement hydrofuge, ce qui la rend adaptée aux pièces humides. Épaisseurs de 5 à 10 cm. En rénovation d'appartement, elle se justifie surtout pour prolonger ou réparer une cloison existante du même type ; pour une cloison neuve, une solution plus légère offre en général un meilleur confort acoustique.</p>""",
                "pros": ["Très robuste", "Naturellement hydrofuge, régule l'humidité", "Cohérente avec les cloisons d'origine d'un immeuble ancien"],
                "cons": ["Lourde", "Pose difficile et longue", "Peu performante contre le bruit"],
            },
            {
                "id": "verriere",
                "name": "Verrière et cloisons en verre",
                "best_for": "Séparer une cuisine, une entrée ou un bureau sans assombrir",
                "watch": "Bruit, intimité, entretien",
                "body": """<p>Une structure en acier ou en aluminium, des panneaux de verre : la verrière sépare deux espaces sans arrêter la lumière. La Maison Saint-Gobain la situe surtout dans les pièces à vivre, par exemple entre un salon et une cuisine. Fermée par une porte, elle retient aussi une partie des odeurs de cuisson. Dans un appartement traversant ou une pièce en second jour, elle évite ce que le guide appelle le risque d'une cloison mal placée : assombrir le logement et casser le volume.</p>
<p>Elle se pose souvent sur une allège, un muret bas réalisé avec l'un des matériaux précédents. Le verre peut être transparent, dépoli, texturé ou teinté selon l'intimité voulue. Le guide cite aussi le pavé de verre, hydrofuge, utilisable en salle de bains, et le claustra en bois, ajouré, qui laisse passer la lumière sans fermer la pièce.</p>
<p>Ses limites : l'ADEME rappelle que l'isolation d'une paroi simple dépend de sa masse et de son étanchéité à l'air ; une verrière légère, avec une porte ou un ouvrant, n'est donc pas la solution pour isoler une chambre du bruit du séjour.</p>""",
                "pros": ["Laisse passer la lumière", "Agrandit visuellement l'espace", "Limite les odeurs de cuisson quand elle est fermée"],
                "cons": ["Faible protection contre le bruit", "Intimité réduite (sauf verre dépoli ou texturé)", "Fabrication sur mesure, vitrages à entretenir"],
            },
        ],
        "how_to_choose": """<p>Trois questions, dans cet ordre, permettent de trancher.</p>
<ol>
<li><strong>Que supporte le plancher ?</strong> Dans un immeuble ancien à planchers bois, les solutions lourdes (carreau de plâtre plein, brique) sont à écarter ou à faire valider ; la cloison en plaques de plâtre est le choix prudent. Vérifiez aussi que le mur à déplacer ou à ouvrir n'est pas porteur : la cloison ne fait pas partie de la structure, un mur porteur si, et y toucher demande une étude et l'accord de la copropriété (voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">Travaux en copropriété : faut-il une autorisation ?</a>).</li>
<li><strong>Quelles pièces sépare-t-elle ?</strong> Entre une chambre et un séjour, la priorité est le bruit : cloison en plaques avec isolant, plaques acoustiques, et une porte à la hauteur, car l'ADEME rappelle que l'étanchéité à l'air d'une paroi compte autant que sa masse. Pour une salle d'eau, des matériaux hydrofuges. Entre une cuisine et un séjour, la lumière et les odeurs : la verrière.</li>
<li><strong>Qu'allez-vous y fixer ?</strong> Meubles hauts, lavabo suspendu, écran : dites-le avant la pose, pour choisir une plaque haute dureté, une cloison maçonnée ou des renforts. Après coup, il reste les {{lien:Amazon chevilles plaque de plâtre|chevilles métalliques à expansion pour plaque de plâtre}}, adaptées aux charges courantes.</li>
</ol>
<p>Pensez enfin aux réseaux (électricité, eau, ventilation) qui passent dans la cloison, et à la finition : une cloison neuve se peint ou se carrelle comme un mur, voir notre <a href="/guides/finition-peinture-mate-velours-satinee-brillante.html">guide des finitions de peinture</a>. Si la nouvelle pièce n'a pas de fenêtre, la ventilation doit être revue : voir notre <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">guide des VMC</a>.</p>""",
        "faq": [
            ("Quelle cloison choisir pour bien isoler du bruit entre deux pièces ?",
             "<p>Une cloison double sur le principe masse-ressort-masse décrit par l'ADEME : deux parements séparés par un isolant souple. En pratique, des plaques de plâtre sur ossature avec une laine minérale, idéalement des plaques acoustiques ou d'épaisseurs différentes selon La Maison Saint-Gobain. La porte et les jonctions comptent autant que la cloison.</p>"),
            ("Peut-on monter une cloison en carreaux de plâtre sur un plancher bois ?",
             "<p>Le carreau de plâtre est lourd et demande un sol suffisamment solide. La Maison Saint-Gobain déconseille le carreau plein sur un plancher bois d'étage. Dans un immeuble ancien, une cloison légère en plaques de plâtre sur ossature est le choix le plus sûr ; en cas de doute, faites vérifier le plancher.</p>"),
            ("Quelle cloison pour une salle de bains ?",
             "<p>Des matériaux hydrofuges : plaque de plâtre hydrofuge (parement vert), carreau de plâtre hydrofuge, ou matériaux naturellement résistants à l'eau comme le béton cellulaire et la terre cuite, plus longs à mettre en œuvre selon La Maison Saint-Gobain. Voir aussi notre <a href='/guides/douche-italienne-ou-receveur-extra-plat.html'>guide douche à l'italienne ou receveur</a>.</p>"),
            ("Faut-il une autorisation pour créer ou supprimer une cloison ?",
             "<p>Une cloison ne fait pas partie de la structure de l'immeuble : la déplacer relève en principe de vos parties privatives. Il en va autrement si le mur est porteur ou si les travaux touchent aux parties communes (canalisations, conduits, planchers) : l'accord de la copropriété est alors nécessaire. Vérifiez le règlement de copropriété avant de commencer.</p>"),
            ("Une verrière isole-t-elle du bruit et des odeurs ?",
             "<p>Fermée par une porte, elle limite les odeurs de cuisson. Contre le bruit, sa protection reste faible : l'isolation d'une paroi simple dépend de sa masse et de son étanchéité à l'air, rappelle l'ADEME. Pour une chambre ou un bureau où le calme compte, préférez une cloison pleine avec isolant.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Cloisons intérieures de distribution : comment faire le bon choix (mis à jour le 7 mai 2025)", "https://www.lamaisonsaintgobain.fr/guides-travaux/amenagement-interieur/cloisons-interieures-de-distribution-comment-faire-le-bon-choix"),
            ("ADEME — Isolation phonique : réduire les nuisances sonores (20 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/proteger-bruit/isolation-phonique-reduire-nuisances-sonores"),
        ],
        "cta": "Vous voulez créer une pièce, ouvrir ou fermer une cuisine dans un appartement à Paris ? Nous regardons le plancher, les réseaux et la lumière, puis vous proposons la cloison adaptée dans un devis détaillé.",
    },
    {
        "slug": "chauffe-eau-electrique-instantane-ou-thermodynamique",
        "title": "Chauffe-eau : électrique, instantané ou thermodynamique ?",
        "h1": "Chauffe-eau électrique, instantané ou thermodynamique : lequel choisir pour un appartement ?",
        "description": "Cumulus vertical ou horizontal, chauffe-eau instantané, thermodynamique sur air ambiant ou sur VMC : atouts et limites de chaque option en appartement.",
        "date": "2026-12-16",
        "read": 7,
        "image": "/img/og/chauffe-eau-electrique-instantane-ou-thermodynamique.jpg",
        "intro": """<p>Dans un appartement parisien sans gaz, l'eau chaude vient le plus souvent d'un ballon électrique caché dans un placard, une cuisine ou une salle de bains. Quand il fuit, s'entartre ou qu'on refait la pièce, la question se pose : le remplacer à l'identique, passer à un modèle instantané ou à un <strong>chauffe-eau thermodynamique</strong> ? Le bon choix dépend surtout de la place disponible, du nombre d'occupants et de la façon dont on utilise l'eau chaude.</p>
<p>Nous comparons ci-dessous cinq solutions, d'après la page de l'ADEME {{lien:ADEME eau chaude renouvelable|« Produire de l'eau chaude avec des énergies renouvelables »}} (publiée le 12 décembre 2025), son infographie {{lien:ADEME infographie chauffe-eau|« Chauffe-eau : éviter les surconsommations »}} (juillet 2022) et le guide {{lien:Saint-Gobain chauffe-eau électrique|« Comment choisir son chauffe-eau électrique »}} de La Maison Saint-Gobain (mis à jour le 20 mai 2026), consultés le 16 décembre 2026. Aucun prix ici : le coût dépend de l'appareil, de l'accès et des raccordements.</p>""",
        "verdict": """<ul>
<li><strong>Le choix le plus courant pour un appartement familial :</strong> le chauffe-eau électrique à accumulation vertical, bien dimensionné et programmé en heures creuses.</li>
<li><strong>Si la place manque (sous-pente, faible hauteur) :</strong> le modèle horizontal, en sachant qu'il est moins performant qu'un vertical.</li>
<li><strong>Pour un studio, une kitchenette ou un point d'eau isolé :</strong> le chauffe-eau électrique instantané, compact et sans stockage.</li>
<li><strong>Pour consommer le moins d'énergie, si un local d'au moins 20 m² est disponible :</strong> le chauffe-eau thermodynamique sur air ambiant, qui consomme environ trois fois moins d'énergie qu'un modèle classique selon l'ADEME.</li>
<li><strong>Si le logement a une VMC adaptée :</strong> le thermodynamique sur air extrait, efficace mais plus encombrant.</li>
</ul>""",
        "options": [
            {
                "id": "accumulation-vertical",
                "name": "Chauffe-eau électrique à accumulation vertical (cumulus)",
                "best_for": "Un appartement familial, en remplacement d'un ballon existant",
                "watch": "Dimensionnement et heures creuses",
                "body": """<p>Une cuve isolée, chauffée par une résistance, garde l'eau chaude en réserve. La Maison Saint-Gobain cite des capacités de 50 à 500 litres et rappelle qu'il faut compter environ 8 heures pour que l'eau atteigne une bonne température : le volume doit donc couvrir les besoins de la journée. Il peut chauffer uniquement en heures creuses.</p>
<p>Deux points comptent : la résistance (une résistance stéatite, protégée dans un fourreau, résiste mieux au calcaire que celle plongée dans l'eau) et la taille. L'ADEME signale qu'environ 30 % des chauffe-eau sont surdimensionnés, ce qui fait consommer de l'énergie pour garder chaude une eau qu'on n'utilise pas. Le même guide note que les cumulus classiques sont interdits dans les constructions neuves depuis la RT2012 : en rénovation, il s'agit d'un remplacement.</p>""",
                "pros": ["Grande quantité d'eau chaude disponible", "Fonctionne en heures creuses", "Pose simple en remplacement"],
                "cons": ["Encombrant", "Consommation élevée s'il n'est pas programmé", "Résistance sensible au calcaire (sauf stéatite)"],
            },
            {
                "id": "accumulation-horizontal",
                "name": "Chauffe-eau électrique à accumulation horizontal",
                "best_for": "Un placard bas, une sous-pente ou un faux plafond",
                "watch": "Moins performant qu'un vertical",
                "body": """<p>Même principe que le cumulus vertical, mais la cuve se pose couchée, au mur ou au plafond. C'est souvent la seule option quand la hauteur manque, situation fréquente dans les petites surfaces parisiennes.</p>
<p>La Maison Saint-Gobain précise qu'un modèle horizontal est moins performant qu'un vertical. À réserver aux cas où la place l'impose, en vérifiant que le support (mur ou plafond) supporte le poids de la cuve pleine.</p>""",
                "pros": ["Se loge là où un vertical n'entre pas", "Peut aussi chauffer en heures creuses"],
                "cons": ["Moins performant qu'un modèle vertical", "Fixation à prévoir pour le poids de la cuve pleine"],
            },
            {
                "id": "instantane",
                "name": "Chauffe-eau électrique instantané",
                "best_for": "Un studio, une kitchenette, un lavabo éloigné",
                "watch": "Puissance électrique et distance au robinet",
                "body": """<p>Sans ballon, il chauffe l'eau au moment où elle passe. La Maison Saint-Gobain le décrit comme souvent mural et compact, avec une production d'eau chaude présentée comme illimitée ; il existe des mini modèles pour un lavabo ou une kitchenette, des modèles monophasés et des modèles triphasés semi-instantanés.</p>
<p>Ses limites : une température parfois moins homogène, et l'intérêt de le placer près du point de puisage. Un appareil qui chauffe à la demande appelle aussi beaucoup de puissance au moment où l'on ouvre le robinet : faites vérifier par un électricien que l'installation et l'abonnement le permettent, surtout pour une douche.</p>""",
                "pros": ["Très compact", "Pas d'eau stockée inutilement", "Eau chaude sans attente de chauffe"],
                "cons": ["Appel de puissance élevé, installation à vérifier", "Température parfois moins stable", "Peu adapté à plusieurs usages simultanés"],
            },
            {
                "id": "thermodynamique-air-ambiant",
                "name": "Chauffe-eau thermodynamique sur air ambiant",
                "best_for": "Un logement avec un local technique ou une pièce d'au moins 20 m²",
                "watch": "Place, bruit du ventilateur, pièce qui se refroidit",
                "body": """<p>Une petite pompe à chaleur, posée sur le ballon (150 à 300 litres selon l'ADEME), puise les calories de l'air de la pièce pour chauffer l'eau, avec en général un appoint électrique. L'ADEME indique jusqu'à 70 % d'économies d'énergie et une consommation environ trois fois inférieure à celle d'un modèle classique ; elle conseille un réglage autour de 55 °C.</p>
<p>En appartement, les contraintes sont réelles : l'ADEME demande une pièce d'au moins 20 m², hors local exposé à l'extérieur ; l'appareil refroidit la pièce où il est placé, ce qui peut augmenter le chauffage ; certains ventilateurs sont bruyants ; et les performances baissent quand il fait froid. La version sur air extérieur ajoute une unité dehors, parfois bruyante pour le voisinage, qui touche à la façade : en copropriété, elle demande un accord (voir <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété</a>).</p>""",
                "pros": ["Environ trois fois moins d'énergie qu'un modèle classique (ADEME)", "Énergie renouvelable puisée dans l'air", "Peut relever de la TVA à 5,5 % et d'aides, sous conditions"],
                "cons": ["Pièce d'au moins 20 m² nécessaire", "Refroidit la pièce, ventilateur parfois bruyant", "Ballon souvent surdimensionné par les installateurs"],
            },
            {
                "id": "thermodynamique-air-extrait",
                "name": "Chauffe-eau thermodynamique sur air extrait (VMC)",
                "best_for": "Un logement rénové équipé d'une VMC compatible",
                "watch": "Encombrement et réglage de la ventilation",
                "body": """<p>Raccordé à la VMC, il récupère la chaleur de l'air vicié extrait du logement, un air qui, selon l'ADEME, reste à au moins 20 °C toute l'année. L'ADEME le juge efficace, mais il nécessite une VMC et prend plus de place ; elle met aussi en garde contre la tentation de surventiler le logement pour alimenter l'appareil.</p>
<p>Dans un appartement ancien sans réseau de gaines, cette option suppose de repenser la ventilation : notre guide <a href="/guides/vmc-simple-flux-hygroreglable-ou-double-flux.html">VMC simple flux, hygroréglable ou double flux</a> détaille les systèmes. Dans un immeuble à VMC collective, on ne se raccorde pas au réseau commun sans l'accord de la copropriété.</p>""",
                "pros": ["Source de chaleur stable toute l'année", "Pas de pièce refroidie ni d'unité extérieure", "Combine ventilation et eau chaude"],
                "cons": ["Exige une VMC adaptée", "Plus encombrant", "Ne pas surventiler le logement"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Dimensionnez au plus juste.</strong> L'ADEME rappelle qu'un ballon trop grand consomme pour rien ; selon son infographie, passer de 200 à 50 litres peut économiser 300 à 400 kWh par an quand les besoins sont faibles. Partez du nombre d'occupants et des usages (douches, bains, lave-vaisselle).</li>
<li><strong>Regardez la place et l'emplacement.</strong> Hauteur disponible, poids du ballon plein, distance aux points d'eau, pièce non exposée au froid : ces contraintes éliminent souvent des options avant même la question du budget.</li>
<li><strong>Vérifiez l'électricité.</strong> Un instantané demande une puissance importante ; un ballon à accumulation tire parti des heures creuses. Un électricien qualifié valide le tableau et l'abonnement.</li>
<li><strong>Réglez et entretenez.</strong> L'ADEME conseille un thermostat autour de 50 à 55 °C, de couper l'appareil en cas d'absence de plus de 2 ou 3 jours, de détartrer tous les 2 à 3 ans et de vérifier la soupape ou le groupe de sécurité. Elle recommande de remplacer un appareil de plus de 20 ans par un thermodynamique ou un solaire, et de viser une étiquette énergie A ou B.</li>
<li><strong>Renseignez-vous sur les aides avant de signer.</strong> L'ADEME renvoie vers le simulateur et les conseillers France Rénov' et vers un professionnel RGE ; les chauffe-eau thermodynamiques font partie des équipements pouvant relever de la <a href="/journal/tva-reduite-travaux-10-ou-5-5.html">TVA à 5,5 %</a>, sous conditions. Demandez un devis détaillé (voir <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">ce qu'il faut vérifier sur un devis</a>).</li>
</ol>""",
        "faq": [
            ("Peut-on installer un chauffe-eau thermodynamique en appartement ?",
             "<p>C'est possible si vous disposez d'une pièce d'au moins 20 m² non exposée à l'extérieur pour un modèle sur air ambiant, ou d'une VMC compatible pour un modèle sur air extrait, selon l'ADEME. Un modèle sur air extérieur ajoute une unité dehors, qui demande en copropriété l'accord de l'assemblée générale.</p>"),
            ("Chauffe-eau instantané ou cumulus : que choisir ?",
             "<p>L'instantané convient aux petits besoins (studio, lavabo, kitchenette) : compact, sans stockage, mais il appelle beaucoup de puissance. Le cumulus à accumulation convient mieux à une famille : il stocke une grande quantité d'eau chaude et peut chauffer en heures creuses.</p>"),
            ("Quelle taille de ballon d'eau chaude choisir ?",
             "<p>Celle qui correspond à vos besoins réels, pas plus. L'ADEME estime qu'environ 30 % des chauffe-eau sont surdimensionnés et alerte sur les ballons de chauffe-eau thermodynamiques proposés trop grands. Faites estimer les besoins par l'installateur selon le nombre d'occupants et les usages.</p>"),
            ("À quelle température régler son chauffe-eau ?",
             "<p>L'ADEME recommande environ 50 à 55 °C, et 55 °C pour un chauffe-eau thermodynamique. Elle conseille aussi de couper l'appareil en cas d'absence de plus de 2 ou 3 jours.</p>"),
            ("Un chauffe-eau solaire est-il possible dans un appartement parisien ?",
             "<p>Rarement pour un logement seul : il faut des capteurs bien orientés (idéalement plein sud, inclinés de 30 à 45° selon l'ADEME) et un ballon proche, ce qui suppose un toit ou une façade et l'accord de la copropriété. L'ADEME précise toutefois que le nord de la France est suffisamment ensoleillé.</p>"),
        ],
        "sources": [
            ("ADEME — Produire de l'eau chaude avec des énergies renouvelables (publié le 12 décembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/amenager-maison/chauffer/production-eau-chaude-avec-energies-renouvelables"),
            ("ADEME — Infographie « Chauffe-eau : éviter les surconsommations » (juillet 2022)", "https://librairie.ademe.fr/cadic/7227/infographie-chauffe-eau-eviter-surconsommations.pdf"),
            ("La Maison Saint-Gobain — Comment choisir son chauffe-eau électrique (mis à jour le 20 mai 2026)", "https://www.lamaisonsaintgobain.fr/guides-travaux/plomberie-sanitaire/choix-chauffe-eau-electrique"),
        ],
        "cta": "Vous remplacez un ballon d'eau chaude ou refaites une salle de bains à Paris ? Nous regardons la place, l'installation électrique et vos besoins, puis vous proposons la solution adaptée dans un devis détaillé.",
    },
    {
        "slug": "vmc-simple-flux-hygroreglable-ou-double-flux",
        "title": "VMC : simple flux, hygroréglable ou double flux ?",
        "h1": "VMC simple flux, hygroréglable, double flux ou ventilation répartie : que choisir en rénovation ?",
        "description": "VMC simple flux, hygroréglable, double flux, ventilation répartie ou insufflation : atouts et limites de chaque système pour un appartement parisien.",
        "date": "2026-12-13",
        "read": 7,
        "image": "/img/og/vmc-simple-flux-hygroreglable-ou-double-flux.jpg",
        "intro": """<p>Condensation sur les vitres, moisissures dans la salle de bains, odeurs de cuisine qui s'attardent : dans un appartement parisien que l'on rénove, et surtout que l'on isole, la ventilation devient vite un sujet. L'ADEME le rappelle dans sa page {{lien:ADEME choisir ventilation|« Quel système de ventilation choisir pour assainir l'air ? »}} (3 novembre 2025) : la ventilation mécanique contrôlée (VMC) est apparue au milieu des années 1970 dans les logements neufs mieux isolés et s'est généralisée après les exigences de 1982. Beaucoup d'immeubles anciens n'en ont donc pas, ou seulement des grilles et des conduits d'origine.</p>
<p>Nous comparons ci-dessous cinq systèmes de <strong>VMC</strong> et de ventilation, d'après cette page de l'ADEME, sa page {{lien:ADEME air sain chez soi|« Comment respirer un air sain chez soi ? »}} (20 novembre 2025) et la fiche de la Fédération française du bâtiment sur les {{lien:FFB VMC hygroréglable|bonnes pratiques de la VMC hygroréglable}} (10 mars 2025). Aucun prix ici : le coût dépend surtout de l'existant (conduits, gaines, place disponible) et des règles de l'immeuble.</p>""",
        "verdict": """<ul>
<li><strong>Le meilleur choix pour la plupart des appartements déjà équipés de conduits :</strong> la VMC simple flux hygroréglable, qui évacue vite l'air humide et limite les pertes de chaleur.</li>
<li><strong>Dans un immeuble ancien sans réseau de gaines :</strong> la ventilation mécanique répartie (VMR), que l'ADEME présente comme une bonne alternative en rénovation, notamment pour les bâtiments antérieurs à 1982.</li>
<li><strong>Pour une rénovation lourde, avec de la place pour deux réseaux :</strong> la VMC double flux, la plus performante sur le plan énergétique, mais la plus chère et la plus exigeante en entretien.</li>
<li><strong>Si le budget est serré et l'existant simple :</strong> la VMC autoréglable fait le travail, sans s'adapter à l'humidité.</li>
<li><strong>Rarement le bon choix en appartement :</strong> la ventilation par insufflation, aux limites réglementaires et techniques signalées par l'ADEME.</li>
</ul>""",
        "options": [
            {
                "id": "simple-flux-autoreglable",
                "name": "VMC simple flux autoréglable",
                "best_for": "Un remplacement simple, à budget serré",
                "watch": "Débit constant, sans tenir compte de l'humidité",
                "body": """<p>Un caisson extrait l'air vicié par des bouches placées dans les pièces humides (cuisine, salle de bains, WC) ; l'air neuf entre par des entrées d'air dans les pièces principales. Selon l'ADEME, la VMC autoréglable « assure des débits d'air constants, quelles que soient les conditions extérieures (vent, pluie) ». Une grande vitesse, commandée en cuisine, permet d'augmenter la ventilation pendant la cuisson.</p>
<p>Sa limite : elle ne tient compte ni de l'humidité ni de l'occupation, donc elle extrait autant d'air chauffé dans un logement vide que pendant une douche. L'ADEME conseille des entrées d'air acoustiques pour limiter le bruit extérieur, un vrai sujet sur rue à Paris.</p>""",
                "pros": ["Système simple et éprouvé", "Débits constants quelle que soit la météo", "Grande vitesse en cuisine"],
                "cons": ["Ne s'adapte pas à l'humidité", "Pertes de chaleur plus élevées qu'une hygroréglable", "Entrées d'air en façade à prévoir"],
            },
            {
                "id": "simple-flux-hygroreglable",
                "name": "VMC simple flux hygroréglable (A ou B)",
                "best_for": "La plupart des appartements rénovés, avec conduits existants",
                "watch": "Un peu plus chère que l'autoréglable",
                "body": """<p>Le principe est le même, mais les bouches s'ouvrent plus ou moins selon l'humidité intérieure. L'ADEME résume : elle « permet d'évacuer rapidement l'air humide et limite les pertes de chaleur », pour un coût un peu supérieur à l'autoréglable.</p>
<p>La FFB distingue deux types : en <strong>hygro A</strong>, seules les bouches d'extraction s'ajustent à l'hygrométrie ; en <strong>hygro B</strong>, les entrées d'air modulent aussi leur débit, pour un gain thermique plus important. La fiche rappelle quelques règles de pose : bouches hors de la zone d'influence des radiateurs et appareils de cuisson, à distance des angles, conduits isolés s'ils traversent un volume non chauffé, débits réglés par l'installateur selon le nombre de pièces.</p>""",
                "pros": ["Évacue vite l'humidité (douche, cuisson)", "Limite les pertes de chaleur", "Se pose sur le même principe qu'une simple flux classique"],
                "cons": ["Un peu plus chère que l'autoréglable", "Entrées d'air en façade, comme toute simple flux", "Parties hygroréglables à ne pas mouiller au nettoyage"],
            },
            {
                "id": "double-flux",
                "name": "VMC double flux avec récupération de chaleur",
                "best_for": "Une rénovation complète, avec faux plafonds pour les gaines",
                "watch": "Deux réseaux de gaines, coût et entretien élevés",
                "body": """<p>Elle extrait l'air vicié et insuffle de l'air neuf, en faisant passer les deux flux dans un échangeur : elle « récupère la chaleur ou la fraîcheur de l'air vicié extrait », selon l'ADEME. Atouts : moins de besoins de chauffage et de climatisation, un air neuf filtré (pollens, particules) et, sans entrées d'air en façade, moins de bruit extérieur.</p>
<p>Les contreparties sont lourdes, surtout en appartement : deux réseaux de gaines demandent de la place, ce qui la rend difficile à installer en rénovation ; c'est le système le plus cher à l'achat, et ses filtres se changent une à deux fois par an. L'ADEME signale aussi que des bouches de soufflage mal conçues peuvent être bruyantes. Les prises et rejets d'air extérieurs touchent la façade ou la toiture : en copropriété, renseignez-vous avant tout projet.</p>""",
                "pros": ["Récupère la chaleur de l'air extrait", "Air neuf filtré", "Pas d'entrées d'air en façade : moins de bruit"],
                "cons": ["Deux réseaux de gaines, peu compatibles avec les moulures", "Système le plus cher à l'achat", "Filtres à changer une à deux fois par an"],
            },
            {
                "id": "vmr",
                "name": "Ventilation mécanique répartie (VMR)",
                "best_for": "Un immeuble ancien sans réseau de ventilation",
                "watch": "Un extracteur visible dans chaque pièce humide",
                "body": """<p>Au lieu d'un caisson central et de gaines, chaque pièce humide reçoit son propre extracteur. L'ADEME la présente comme « une bonne alternative en rénovation (des bâtiments antérieurs à 1982 notamment) », quand installer une VMC est trop compliqué. Pas de réseau de conduits à entretenir, et des éléments faciles d'accès à nettoyer.</p>
<p>En contrepartie, les appareils sont posés dans chaque pièce, ce qui peut être encombrant et peser sur l'esthétique ; certains ventilateurs sont bruyants, d'où le conseil de l'ADEME de choisir des modèles silencieux. Chaque extracteur rejette l'air vers l'extérieur : l'emplacement des sorties est à valider avec la copropriété.</p>""",
                "pros": ["Adaptée aux bâtiments anciens sans gaines (ADEME)", "Pas de réseau de conduits à entretenir", "Pose pièce par pièce"],
                "cons": ["Appareils visibles dans chaque pièce", "Certains modèles bruyants", "Rejets extérieurs à faire valider"],
            },
            {
                "id": "insufflation",
                "name": "Ventilation par insufflation (VI)",
                "best_for": "Des cas particuliers, sur avis d'un professionnel",
                "watch": "Peut ne pas respecter la réglementation selon l'année de construction",
                "body": """<p>Le principe est inversé : l'air neuf est filtré, éventuellement préchauffé, puis insufflé dans le logement, qui se met en légère surpression. L'ADEME cite comme atouts la filtration, la baisse des besoins de chauffage et l'intérêt de la surpression dans les zones exposées au radon.</p>
<p>Elle liste aussi des limites nettes : selon l'année de construction, le système peut ne pas respecter la réglementation ; il existe un risque de condensation si l'enveloppe n'est pas étanche à l'air ; la répartition de l'air est incertaine ; les filtres se changent une à deux fois par an. Dans un appartement ancien, ces réserves en font rarement la première option.</p>""",
                "pros": ["Air neuf filtré", "Air préchauffable", "Surpression utile en zone radon"],
                "cons": ["Conformité réglementaire à vérifier", "Risque de condensation si le bâti n'est pas étanche", "Répartition de l'air incertaine"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Partez de l'existant et de l'immeuble.</strong> Conduits d'origine, VMC collective, aucune ventilation ? Dans un immeuble, la ventilation peut être commune à plusieurs logements : renseignez-vous auprès du syndic avant de toucher aux bouches ou aux conduits, et voyez notre article <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></li>
<li><strong>Pensez ventilation dès que vous isolez.</strong> Un logement plus étanche à l'air doit être mieux ventilé. Notre guide <a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">isolation des murs par l'intérieur</a> et le guide <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois, alu ou mixte</a> sont à lire en parallèle : des fenêtres neuves sans entrées d'air peuvent aggraver la condensation.</li>
<li><strong>Préparez le logement.</strong> L'ADEME conseille de supprimer les fuites d'air parasites (sous la porte d'entrée, par exemple), de prévoir pour la hotte un conduit propre et de laisser un espace d'environ 2 cm sous les portes intérieures pour que l'air circule.</li>
<li><strong>Prévoyez l'entretien.</strong> L'ADEME recommande de ne jamais éteindre la VMC, de ne jamais boucher une entrée d'air ou une bouche, et de nettoyer les bouches une fois par trimestre. Un test simple : une feuille de papier toilette doit être attirée par la bouche d'extraction.</li>
<li><strong>Faites appel à un professionnel qualifié</strong> et demandez un devis détaillé (voir <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">ce qu'il faut vérifier sur un devis</a>). Les équipements de ventilation figurent parmi les travaux pouvant relever de la TVA à 5,5 % sous conditions : voir <a href="/journal/tva-reduite-travaux-10-ou-5-5.html">TVA réduite sur les travaux</a>.</li>
</ol>""",
        "faq": [
            ("Quelle VMC choisir pour un appartement ?",
             "<p>Si le logement dispose déjà de conduits, la VMC simple flux hygroréglable est souvent le meilleur compromis : elle évacue vite l'humidité et limite les pertes de chaleur selon l'ADEME. Sans réseau de gaines, dans un immeuble ancien, la ventilation mécanique répartie est une bonne alternative.</p>"),
            ("Quelle différence entre VMC hygro A et hygro B ?",
             "<p>En hygro A, seules les bouches d'extraction ajustent leur débit selon l'humidité intérieure. En hygro B, les entrées d'air modulent aussi leur débit, ce qui donne un gain thermique plus important, selon la Fédération française du bâtiment.</p>"),
            ("Peut-on installer une VMC double flux en rénovation ?",
             "<p>C'est possible mais difficile : l'ADEME rappelle qu'il faut de la place pour deux réseaux de gaines, que c'est le système le plus cher à l'achat et que ses filtres se changent une à deux fois par an. Elle a du sens lors d'une rénovation complète, avec faux plafonds.</p>"),
            ("Faut-il couper la VMC en hiver ?",
             "<p>Non. L'ADEME recommande de ne jamais éteindre la VMC et de ne jamais boucher une entrée d'air ou une bouche d'extraction. Aérer aussi 5 à 10 minutes matin et soir reste conseillé.</p>"),
            ("Comment entretenir une VMC ?",
             "<p>L'ADEME conseille de nettoyer les bouches d'extraction une fois par trimestre, en déclipsant la partie amovible, sans mouiller les parties fixes des entrées d'air hygroréglables. Les filtres d'une double flux ou d'une insufflation se changent une à deux fois par an.</p>"),
        ],
        "sources": [
            ("ADEME — Quel système de ventilation choisir pour assainir l'air ? (3 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/maison/travaux/systeme-ventilation-choisir"),
            ("ADEME — Comment respirer un air sain chez soi ? (20 novembre 2025)", "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/eviter-polluants/respirer-air-sain-chez-soi"),
            ("Fédération française du bâtiment — VMC hygroréglable, quelles sont les bonnes pratiques ? (10 mars 2025)", "https://www.ffbatiment.fr/actualites-batiment/actualite-bam/vmc-hygroreglable-bonnes-pratiques"),
        ],
        "cta": "Vous rénovez ou isolez un appartement à Paris et la ventilation vous pose question ? Nous regardons l'existant et les contraintes de l'immeuble, puis vous proposons la solution adaptée dans un devis détaillé.",
    },
    {
        "slug": "radiateur-electrique-convecteur-rayonnant-ou-inertie",
        "title": "Radiateur électrique : convecteur, rayonnant ou inertie ?",
        "h1": "Radiateur électrique : convecteur, panneau rayonnant, inertie ou pompe à chaleur air/air ?",
        "description": "Radiateur électrique : convecteur, panneau rayonnant, inertie, plafond rayonnant ou PAC air/air. Confort, limites et conseils pour un appartement parisien.",
        "date": "2026-12-11",
        "read": 7,
        "image": "/img/og/radiateur-electrique-convecteur-rayonnant-ou-inertie.jpg",
        "intro": """<p>Beaucoup d'appartements parisiens sont chauffés à l'électricité, souvent avec de vieux convecteurs installés il y a des décennies. Au moment de rénover, la question revient : quel <strong>radiateur électrique</strong> choisir, ou faut-il passer à autre chose ? L'ADEME, dans son guide {{lien:ADEME guide changer de chauffage|« Comment changer de chauffage ? »}} (décembre 2025), résume le point clé : le confort d'un chauffage électrique « dépend beaucoup des émetteurs de chaleur ». Elle rappelle aussi qu'il est coûteux à l'usage et ne doit être envisagé que dans un logement bien isolé, avec des émetteurs programmables.</p>
<p>Deux modes de chauffe se combinent : la <strong>convection</strong> chauffe l'air de la pièce, le <strong>rayonnement</strong> chauffe directement les parois, les objets et les personnes, avec une sensation de confort rapide. Selon l'ADEME, les émetteurs qui associent les deux procurent le meilleur confort. Nous comparons ci-dessous cinq solutions, d'après ce guide, le {{lien:Saint-Gobain radiateur électrique|guide de La Maison Saint-Gobain}} (mis à jour le 7 septembre 2022) et la page {{lien:France Rénov' émetteurs électriques appartement|France Rénov' sur les émetteurs électriques en appartement}}. Aucun prix ici : ils dépendent du nombre de pièces, de l'état de l'installation électrique et des finitions.</p>""",
        "verdict": """<ul>
<li><strong>Le meilleur compromis pour la plupart des pièces :</strong> le radiateur à inertie (« chaleur douce »), plus confortable qu'un convecteur, à condition d'accepter son volume et sa montée en température lente.</li>
<li><strong>Pour un budget serré ou une pièce peu occupée :</strong> le panneau rayonnant, plus performant qu'un convecteur et facile à poser.</li>
<li><strong>À remplacer en priorité :</strong> les vieux convecteurs, que l'ADEME juge peu confortables et coûteux à l'usage.</li>
<li><strong>Si vous refaites les plafonds :</strong> le plafond rayonnant, invisible et confortable, mais qui réduit la hauteur sous plafond.</li>
<li><strong>Pour sortir du « tout électrique » direct :</strong> la pompe à chaleur air/air, que l'ADEME juge adaptée pour remplacer un chauffage électrique, sous réserve de l'accord de la copropriété pour l'unité extérieure.</li>
</ul>""",
        "options": [
            {
                "id": "convecteur",
                "name": "Convecteur électrique",
                "best_for": "Une pièce rarement chauffée, en attendant mieux",
                "watch": "Confort médiocre et coût de fonctionnement élevé selon l'ADEME",
                "body": """<p>Le convecteur chauffe l'air qui le traverse ; cet air chaud monte et circule dans la pièce. C'est l'émetteur le moins cher à l'achat. Le tableau des émetteurs de l'ADEME est sévère : « confort médiocre, dessèche l'air ambiant », « rendement mauvais et coût de fonctionnement élevé ». La Maison Saint-Gobain ajoute qu'il chauffe mal le bas de la pièce.</p>
<p>L'ADEME nuance pour les modèles récents : grâce à leurs fonctions de régulation et de programmation, les convecteurs « dernière génération » procurent un meilleur confort que les vieux radiateurs électriques. Mais à rénovation égale, d'autres émetteurs font mieux.</p>""",
                "pros": ["Le moins cher à l'achat", "Pose simple", "Chauffe l'air rapidement"],
                "cons": ["Confort médiocre, air desséché", "Coût d'usage élevé", "Chaleur concentrée en haut de la pièce"],
            },
            {
                "id": "panneau-rayonnant",
                "name": "Panneau rayonnant (radiant)",
                "best_for": "Un budget limité, une chambre ou une pièce secondaire",
                "watch": "Confort moyen et air encore asséché",
                "body": """<p>Une grande plaque chauffée diffuse la chaleur par rayonnement, complété par de la convection. L'ADEME le juge « plus performant que les convecteurs, facile à installer et assez peu coûteux », avec un « confort moyen » et un air ambiant qui reste asséché.</p>
<p>C'est souvent le remplacement le plus simple d'un vieux convecteur : même emplacement, même alimentation. Choisissez un modèle avec régulation électronique et programmation, sans quoi l'intérêt du changement se réduit.</p>""",
                "pros": ["Plus performant qu'un convecteur", "Facile à installer", "Sensation de chaleur rapide"],
                "cons": ["Confort moyen", "Dessèche l'air", "Coût d'usage élevé, comme tout chauffage électrique direct (ADEME)"],
            },
            {
                "id": "radiateur-inertie",
                "name": "Radiateur à inertie (« chaleur douce »)",
                "best_for": "Les pièces de vie occupées longtemps : séjour, chambre, bureau",
                "watch": "Encombrant et lent à monter en température",
                "body": """<p>Son cœur de chauffe en aluminium, fonte, pierre de lave ou céramique accumule la chaleur et, selon l'ADEME, « la restitue sans à-coups ». La Maison Saint-Gobain distingue les modèles à fluide caloporteur et ceux à double corps de chauffe, et décrit des radiateurs « chaleur douce » qui rayonnent à basse température, avec une surface sous 70 °C.</p>
<p>L'ADEME lui reconnaît un « assez bon confort » et la possibilité de profiter d'un tarif électrique de nuit, mais signale un volume important et une chauffe lente. Dans un petit appartement, vérifiez la place disponible sous les fenêtres ou contre les murs avant de choisir.</p>""",
                "pros": ["Chaleur plus douce et homogène", "Peut tirer parti d'un tarif de nuit", "Bon confort pour les pièces occupées longtemps"],
                "cons": ["Volume et poids importants", "Ne chauffe pas vite", "Coût d'usage élevé, comme tout chauffage électrique direct (ADEME)"],
            },
            {
                "id": "plafond-rayonnant",
                "name": "Plafond rayonnant électrique",
                "best_for": "Une rénovation complète où les plafonds sont refaits",
                "watch": "Équipement cher qui réduit la hauteur sous plafond",
                "body": """<p>Des éléments chauffants intégrés au plafond rayonnent vers la pièce. Dans le tableau de l'ADEME, c'est l'émetteur électrique le mieux noté : « pas d'entretien, aucun appareil visible, économique à l'usage, bon confort ». Les murs restent libres pour les meubles, un vrai atout dans un petit espace.</p>
<p>Les contreparties sont lourdes : il « nécessite la rénovation du plafond », l'équipement est cher et il réduit la hauteur sous plafond. Sous des moulures haussmanniennes que l'on veut conserver, ce n'est généralement pas envisageable. Il a du sens si le plafond est de toute façon refait.</p>""",
                "pros": ["Aucun appareil visible", "Bon confort, économique à l'usage selon l'ADEME", "Murs libres"],
                "cons": ["Plafond à refaire", "Équipement cher", "Hauteur sous plafond réduite, moulures incompatibles"],
            },
            {
                "id": "pac-air-air",
                "name": "Pompe à chaleur air/air",
                "best_for": "Remplacer tout un chauffage électrique direct",
                "watch": "Unité extérieure à faire accepter par la copropriété",
                "body": """<p>Une pompe à chaleur air/air prélève les calories de l'air extérieur et souffle de l'air chaud dans les pièces. L'ADEME la juge « adaptée pour remplacer un chauffage électrique » et note qu'elle améliore le rendement de l'installation. Ces PAC sont sensibles à la température extérieure : leur rendement varie et elles nécessitent un appoint, souvent électrique et intégré.</p>
<p>Points de vigilance : l'ADEME rappelle qu'une PAC demande un entretien régulier, notamment du circuit de fluide frigorigène, un puissant gaz à effet de serre s'il s'échappe. Elle chauffe par air pulsé, donc sans rayonnement. En appartement, l'unité extérieure se pose sur une façade, un balcon ou une cour : c'est un sujet de copropriété, et parfois d'urbanisme (voir plus bas).</p>""",
                "pros": ["Adaptée pour remplacer un chauffage électrique (ADEME)", "Meilleur rendement de l'installation", "Appoint électrique souvent intégré à l'installation"],
                "cons": ["Accord de copropriété souvent nécessaire", "Entretien régulier du circuit frigorigène", "Air pulsé, sans rayonnement"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Isolez d'abord, chauffez ensuite.</strong> L'ADEME le conseille avant tout changement de chauffage : un logement isolé consomme moins et un système choisi avant isolation risque d'être surdimensionné. Voir notre guide <a href="/guides/isolation-murs-par-l-interieur-quelle-technique.html">isolation des murs par l'intérieur</a> et, pour les menuiseries, <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois, alu ou mixte</a>.</li>
<li><strong>Raisonnez pièce par pièce.</strong> Rien n'oblige à installer partout le même émetteur : inertie dans le séjour et les chambres, panneau rayonnant dans une pièce peu occupée, par exemple.</li>
<li><strong>Exigez régulation et programmation.</strong> L'ADEME rappelle qu'elles permettent d'avoir la bonne température au bon endroit et au bon moment. France Rénov' cite les fonctions utiles des émetteurs à régulation électronique : détection de présence, détection d'ouverture de fenêtre, programmation, pilotage à distance, suivi de la consommation.</li>
<li><strong>Bannissez les appareils d'appoint.</strong> L'ADEME déconseille les radiateurs d'appoint et les poêles à pétrole, peu performants ; elle déconseille aussi fortement les cheminées à éthanol, qui ne sont pas des systèmes de chauffage.</li>
<li><strong>Pour une PAC air/air, passez par la copropriété.</strong> L'unité extérieure touche les parties communes ou l'aspect de l'immeuble : voir notre article <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a> et, pour la façade, <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable de travaux</a>.</li>
<li><strong>Faites vérifier l'installation électrique</strong> et demandez un devis détaillé par pièce (voir <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">ce qu'il faut vérifier sur un devis</a>). Sur la TVA applicable selon les équipements, voir <a href="/journal/tva-reduite-travaux-10-ou-5-5.html">TVA réduite sur les travaux : 10 % ou 5,5 % ?</a></li>
</ol>""",
        "faq": [
            ("Quel radiateur électrique est le plus confortable ?",
             "<p>Selon le tableau de l'ADEME, le plafond rayonnant offre un bon confort sans appareil visible, mais demande de refaire le plafond. Parmi les radiateurs muraux, le radiateur à inertie offre un assez bon confort, meilleur que le panneau rayonnant et nettement meilleur que le convecteur.</p>"),
            ("Faut-il remplacer ses vieux convecteurs ?",
             "<p>C'est souvent pertinent : l'ADEME note que les panneaux rayonnants ou convecteurs dernière génération, grâce à leur régulation et leur programmation, procurent un meilleur confort que les vieux radiateurs électriques. Mais elle conseille d'isoler d'abord le logement.</p>"),
            ("Une pompe à chaleur air/air peut-elle remplacer des radiateurs électriques en appartement ?",
             "<p>Oui sur le principe : l'ADEME la juge adaptée pour remplacer un chauffage électrique. En copropriété, l'installation de l'unité extérieure demande en général l'accord de l'assemblée générale, et un entretien régulier du circuit frigorigène est nécessaire.</p>"),
            ("Le chauffage électrique convient-il à un appartement mal isolé ?",
             "<p>L'ADEME est claire : le chauffage électrique est coûteux à l'usage et ne peut être envisagé que dans un logement bien isolé, avec des émetteurs équipés de programmation. Dans un appartement mal isolé, l'isolation est la première étape.</p>"),
        ],
        "sources": [
            ("ADEME — Guide « Comment changer de chauffage ? » (décembre 2025)", "https://librairie.ademe.fr/index.php?controller=attachment&id_attachment=8225"),
            ("La Maison Saint-Gobain — Bien choisir son radiateur électrique (mis à jour le 7 septembre 2022)", "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-le-chauffage-et-la-ventilation/bien-choisir-son-radiateur-electrique"),
            ("France Rénov' — Émetteur pour chauffage électrique en appartement", "https://france-renov.gouv.fr/renovation/chauffage/electrique-emetteurs-appartement"),
        ],
        "cta": "Vous voulez changer le chauffage électrique d'un appartement à Paris ? Nous regardons l'isolation, l'installation électrique et l'usage de chaque pièce, puis vous proposons les émetteurs adaptés dans un devis détaillé.",
    },
    {
        "slug": "isolation-murs-par-l-interieur-quelle-technique",
        "title": "Isolation des murs par l'intérieur : quelle technique ?",
        "h1": "Isolation des murs par l'intérieur : contre-cloison, doublage collé ou enduit isolant ?",
        "description": "Isolation des murs par l'intérieur : contre-cloison sur ossature, isolant biosourcé, doublage collé ou enduit chanvre-chaux. Atouts, limites et comparatif.",
        "date": "2026-12-09",
        "read": 7,
        "image": "/img/og/isolation-murs-par-l-interieur-quelle-technique.jpg",
        "intro": """<p>Dans un appartement parisien, les murs donnant sur l'extérieur sont souvent froids en hiver : façade en pierre, en brique ou en béton, rarement isolée. L'isolation par l'extérieur se décide en copropriété et modifie la façade, ce qui est rarement possible en ville. L'<strong>isolation des murs par l'intérieur</strong> reste donc la solution la plus courante, logement par logement.</p>
<p>L'ADEME, dans son guide {{lien:ADEME guide comment isoler sa maison|« Comment isoler sa maison »}} (édition de novembre 2024), lui reconnaît deux atouts : un coût inférieur à l'isolation par l'extérieur et un aspect extérieur inchangé. Elle a aussi des contreparties : perte de surface habitable, pièce indisponible pendant les travaux, fenêtres, prises et canalisations à reprendre, et des ponts thermiques difficiles à supprimer au niveau des planchers, des refends et des balcons. Voici les quatre techniques que nous comparons le plus souvent, d'après l'ADEME et le {{lien:Saint-Gobain isolation murs intérieur|guide de La Maison Saint-Gobain}} (mis à jour le 16 mai 2025). Nous ne donnons pas de prix : ils dépendent de la surface, de l'état du mur et des reprises (électricité, menuiseries, radiateurs).</p>""",
        "verdict": """<ul>
<li><strong>Le choix de référence pour la plupart des murs :</strong> la contre-cloison sur ossature métallique avec laine minérale, qui isole et masque les gaines.</li>
<li><strong>Pour privilégier un isolant biosourcé :</strong> la même contre-cloison avec laine de bois ou de chanvre, en acceptant un peu plus d'épaisseur.</li>
<li><strong>Pour un mur sain, plan et sans réseaux à passer :</strong> le doublage collé, plus compact.</li>
<li><strong>Pour un mur ancien en pierre ou en brique :</strong> l'enduit isolant chanvre-chaux, moins performant mais respectueux du mur.</li>
</ul>""",
        "options": [
            {
                "id": "contre-cloison-laine-minerale",
                "name": "Contre-cloison sur ossature métallique + laine minérale",
                "best_for": "La plupart des murs, notamment s'il faut passer des gaines électriques",
                "watch": "Épaisseur d'environ 14 cm et membrane pare-vapeur à poser avec soin",
                "body": """<p>C'est la solution que La Maison Saint-Gobain présente comme la plus recommandée : une laine minérale souple (verre ou roche) entre des rails et montants métalliques, fermée par des plaques de plâtre. Une lame d'air sépare le système du mur, et les gaines électriques passent entre l'isolant et la plaque. Saint-Gobain indique un encombrement d'environ 14 cm et de bonnes performances acoustiques, avec une bande résiliente entre le rail bas et le sol.</p>
<p>La membrane posée côté pièce freine la vapeur d'eau venant du logement et assure l'étanchéité à l'air ; chaque traversée de gaine doit être rendue étanche avec des manchettes adhésives. C'est un vrai savoir-faire : une membrane percée ou mal raccordée fait perdre une partie de l'intérêt du système.</p>""",
                "pros": ["Bonne performance thermique et acoustique", "Gaines et prises intégrées", "S'adapte aux murs irréguliers grâce à l'ossature"],
                "cons": ["Encombrement le plus important", "Membrane à ne pas percer ensuite", "Prises et radiateurs à déplacer"],
            },
            {
                "id": "contre-cloison-biosourcee",
                "name": "Contre-cloison avec isolant biosourcé (fibre de bois, chanvre)",
                "best_for": "Ceux qui veulent un isolant d'origine végétale",
                "watch": "Il faut plus d'épaisseur que la laine minérale pour la même performance",
                "body": """<p>Le principe est le même que la contre-cloison classique, mais l'isolant est en laine de bois ou de chanvre, que l'ADEME range parmi les isolants biosourcés. Selon La Maison Saint-Gobain, ces laines demandent une épaisseur supplémentaire pour atteindre des performances équivalentes à la laine de verre ou de roche : dans une petite pièce parisienne, chaque centimètre compte.</p>
<p>L'ADEME rappelle aussi qu'un isolant biosourcé n'est pas « 100 % naturel » : il contient souvent des additifs. Comme pour tout isolant, vérifiez sur le devis la résistance thermique (R) et la certification ACERMI, qui garantit au minimum la résistance thermique, la conductivité, le comportement à l'eau et le comportement mécanique annoncés.</p>""",
                "pros": ["Isolant d'origine végétale", "Même facilité pour passer les gaines", "Même principe de pose que la solution classique"],
                "cons": ["Encore plus d'épaisseur", "Pas forcément 100 % naturel (additifs)", "Membrane et étanchéité à l'air tout aussi exigeantes"],
            },
            {
                "id": "doublage-colle",
                "name": "Doublage collé (complexe isolant + plaque de plâtre)",
                "best_for": "Un mur sain et plan, quand chaque centimètre compte",
                "watch": "Ne convient pas à tous les murs ni au passage des réseaux",
                "body": """<p>Des panneaux isolants (polystyrène ou laine minérale) associés à une plaque de plâtre sont collés directement sur le mur : l'ADEME note que le produit sert à la fois d'isolant et de parement intérieur. C'est la technique la plus compacte et la plus rapide.</p>
<p>Ses limites sont claires : La Maison Saint-Gobain précise qu'elle « ne convient pas à tous les types de rénovation », selon la nature du mur et le passage des réseaux. Le mur doit être plan, sain et sec : l'ADEME insiste sur le fait qu'une isolation ne doit jamais être posée sur une paroi présentant des signes d'humidité.</p>""",
                "pros": ["Faible encombrement", "Pose rapide", "Une seule couche isolant + parement"],
                "cons": ["Mur plan et sain indispensable", "Gaines difficiles à intégrer", "Isolation phonique moins travaillée qu'une contre-cloison"],
            },
            {
                "id": "enduit-isolant",
                "name": "Enduit isolant chanvre-chaux",
                "best_for": "Les murs anciens en pierre ou en brique",
                "watch": "Performance plus modeste, qui n'atteint pas toujours les seuils des aides",
                "body": """<p>L'ADEME décrit ces enduits comme des mélanges de liants et de fibres végétales, par exemple chanvre et chaux, projetés ou coffrés contre le mur. Ils sont adaptés aux murs anciens, limitent la sensation de paroi froide et régulent l'humidité de la pièce. Pour ces murs, l'ADEME recommande d'une manière générale des enduits et joints perspirants, à la chaux ou au plâtre plutôt qu'au ciment.</p>
<p>La contrepartie : à épaisseur raisonnable, l'enduit isole moins qu'un panneau isolant, et l'ADEME signale que certaines techniques comme l'enduit isolant n'atteignent pas toujours les seuils exigés pour les aides. C'est souvent un bon choix pour un mur ancien à corriger plutôt qu'à isoler fortement.</p>""",
                "pros": ["Respecte les murs anciens", "Supprime l'effet de paroi froide", "Régule l'humidité intérieure"],
                "cons": ["Performance thermique plus faible", "Temps de séchage", "Pas toujours éligible aux aides"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Diagnostiquez le mur.</strong> Taches, salpêtre, enduit qui se décolle : une isolation ne se pose jamais sur un mur humide. Il faut d'abord traiter la cause. Un {{lien:Amazon hygromètre|hygromètre}} aide à suivre l'humidité de la pièce avant et après les travaux.</li>
<li><strong>Mesurez la surface que vous acceptez de perdre.</strong> Une contre-cloison prend plus de place qu'un doublage collé ; dans un studio, comparez sur plan avant de décider.</li>
<li><strong>Pensez réseaux et menuiseries.</strong> Prises, radiateurs et appuis de fenêtre sont à reprendre. Si vous changez les fenêtres en même temps, voyez notre guide <a href="/guides/fenetres-pvc-bois-aluminium-ou-mixte.html">fenêtres PVC, bois, alu ou mixte</a> et soignez la jonction mur-fenêtre, un pont thermique classique.</li>
<li><strong>Anticipez la ventilation.</strong> L'ADEME et Saint-Gobain le rappellent : en supprimant les infiltrations d'air, l'isolation rend une ventilation efficace indispensable, sinon l'humidité s'installe.</li>
<li><strong>Exigez un devis précis.</strong> Résistance thermique (R), épaisseur, référence ACERMI de l'isolant, membrane, traitement des ponts thermiques : tout doit y figurer (voir notre article sur les <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">points à vérifier sur un devis</a>). Si vous visez une aide comme l'<a href="/journal/eco-ptz-conditions-travaux-finances.html">éco-PTZ</a>, vérifiez les critères en vigueur sur les sites officiels et la qualification RGE de l'entreprise dans l'{{lien:France Rénov' annuaire RGE|annuaire officiel}}.</li>
</ol>""",
        "faq": [
            ("Combien de centimètres perd-on avec une isolation intérieure ?",
             "<p>Cela dépend de la technique et de l'isolant. La Maison Saint-Gobain indique environ 14 cm pour une contre-cloison sur ossature avec laine de verre ou de roche, et davantage avec laine de bois ou de chanvre. Le doublage collé est plus compact.</p>"),
            ("Faut-il un pare-vapeur pour isoler un mur par l'intérieur ?",
             "<p>La membrane côté pièce freine la vapeur d'eau et assure l'étanchéité à l'air. Saint-Gobain précise qu'elle n'est pas imposée par le DTU dans tous les cas, mais qu'elle est souvent nécessaire à la durabilité du système ; son type dépend du mur et de l'isolant.</p>"),
            ("Peut-on isoler par l'intérieur un mur humide ?",
             "<p>Non. L'ADEME est claire : une isolation ne doit jamais être posée sur une paroi présentant des signes d'humidité. Il faut d'abord en trouver et traiter la cause, puis laisser sécher.</p>"),
            ("Faut-il l'accord de la copropriété pour isoler ses murs par l'intérieur ?",
             "<p>Une isolation intérieure se fait dans les parties privatives, mais elle peut toucher des éléments communs (murs de façade, gaines, fenêtres). Relisez votre règlement de copropriété et notre article <a href=\"/journal/travaux-copropriete-faut-il-une-autorisation.html\">travaux en copropriété : faut-il une autorisation ?</a></p>"),
            ("L'isolation intérieure améliore-t-elle aussi l'isolation phonique ?",
             "<p>Une contre-cloison avec laine minérale et bande résiliente apporte, selon Saint-Gobain, de bonnes performances acoustiques, surtout avec des plaques prévues pour cela. Un doublage collé en polystyrène est moins efficace contre le bruit.</p>"),
        ],
        "sources": [
            ("ADEME — Guide « Comment isoler sa maison » (novembre 2024)", "https://librairie.ademe.fr/ged/9380/guide-comment-isoler-sa-maison.pdf"),
            ("La Maison Saint-Gobain — Isolation des murs par l'intérieur (mis à jour le 16 mai 2025)", "https://www.lamaisonsaintgobain.fr/guides-travaux/isolation/isolation-murs-interieur"),
        ],
        "cta": "Vous voulez isoler les murs d'un appartement à Paris ? Nous examinons l'état des murs, les réseaux et la ventilation, puis vous proposons la technique adaptée dans un devis détaillé.",
    },
    {
        "slug": "credence-cuisine-carrelage-verre-inox-ou-stratifie",
        "title": "Crédence de cuisine : carrelage, verre, inox ou stratifié ?",
        "h1": "Crédence de cuisine : carrelage, verre, inox, stratifié ou pierre, que choisir ?",
        "description": "Crédence de cuisine en carrelage, verre, inox, stratifié ou même matériau que le plan de travail : chaleur, joints, entretien et pose. Notre comparatif honnête.",
        "date": "2026-12-06",
        "read": 7,
        "image": "/img/og/credence-cuisine-carrelage-verre-inox-ou-stratifie.jpg",
        "intro": """<p>La crédence protège le mur entre le plan de travail et les meubles hauts : projections de graisse, éclaboussures, chaleur de la plaque. Dans une petite cuisine parisienne, souvent ouverte sur le séjour, elle compte aussi beaucoup dans l'aspect de la pièce. Elle peut couvrir toute la longueur du plan de travail ou seulement la zone derrière la plaque de cuisson (le fond de hotte).</p>
<p>Voici les cinq familles que nous comparons le plus souvent en rénovation, d'après le {{lien:Saint-Gobain crédence|guide de La Maison Saint-Gobain}} et les documents des fabricants. Nous ne donnons pas de prix : ils varient selon la surface, le format, les découpes (prises, hotte, fenêtre) et l'état du mur. Le plus fiable reste un devis sur relevé.</p>""",
        "verdict": """<ul>
<li><strong>Le choix polyvalent, à l'aise derrière la plaque :</strong> le carrelage, de préférence en grand format pour limiter les joints.</li>
<li><strong>Une cuisine lumineuse et facile à nettoyer :</strong> le verre, en le tenant à distance des feux.</li>
<li><strong>Un fond de hotte robuste, style atelier ou contemporain :</strong> l'inox.</li>
<li><strong>Un rafraîchissement rapide, loin des sources de chaleur :</strong> le stratifié.</li>
<li><strong>Une ligne continue avec le plan de travail :</strong> le même matériau minéral (quartz ou céramique ultracompacte) en grandes plaques.</li>
</ul>""",
        "options": [
            {
                "id": "carrelage",
                "name": "Carrelage (faïence, grès cérame, zellige)",
                "best_for": "Le meilleur compromis, y compris derrière la plaque de cuisson",
                "watch": "Les joints s'encrassent : choisir de grands formats ou des joints adaptés",
                "body": """<p>Le carrelage est le grand classique de la crédence. La Maison Saint-Gobain le décrit comme robuste, résistant à l'humidité, à la chaleur et aux taches, et facile à nettoyer à l'éponge. Le choix est immense : faïence, grès cérame, carreaux de ciment, imitations pierre, marbre, bois ou béton. C'est aussi le matériau le plus indiqué pour le fond de hotte.</p>
<p>Son point faible, ce sont les joints, qui retiennent la graisse et se ternissent. Saint-Gobain conseille de privilégier les grands formats pour en limiter le nombre ; avec des petits carreaux ou du zellige, comptez un entretien régulier des joints (un {{lien:Amazon rénovateur de joints|stylo rénovateur de joints}} aide à les raviver). La pose demande un mur plan et un savoir-faire réel pour les découpes autour des prises.</p>""",
                "pros": ["Résiste à la chaleur, à l'eau et aux taches", "Choix de styles très large", "Adapté au fond de hotte"],
                "cons": ["Joints à entretenir", "Pose plus longue, mur à préparer", "Petits formats plus salissants"],
            },
            {
                "id": "verre",
                "name": "Verre (trempé, laqué, miroir)",
                "best_for": "Cuisines sombres ou étroites, surface lisse sans joints",
                "watch": "Craint la chaleur : à tenir à distance des plaques",
                "body": """<p>Le verre, souvent trempé et laqué au dos dans la couleur choisie, donne une surface lisse, sans joints, qui renvoie la lumière : un vrai atout dans une cuisine sur cour ou en second jour. Saint-Gobain le présente comme non poreux, hygiénique et rapide à entretenir, avec une bonne résistance aux chocs pour le verre trempé, et une grande variété d'effets (brillant, mat, miroir, dépoli).</p>
<p>Sa limite est la chaleur : le même guide recommande de le placer à au moins 10 cm des plaques de cuisson. Les panneaux sont fabriqués sur mesure, découpes comprises : les prises et la hotte doivent être définies avant la commande, et un panneau cassé se remplace en entier.</p>""",
                "pros": ["Aucun joint, nettoyage très simple", "Renvoie la lumière", "Toutes les couleurs"],
                "cons": ["Sensible à la chaleur près des feux", "Fabrication sur mesure, découpes à anticiper", "Traces de doigts visibles sur les teintes foncées"],
            },
            {
                "id": "inox",
                "name": "Inox",
                "best_for": "Fond de hotte, cuisine contemporaine ou style atelier",
                "watch": "Se raye et marque les traces ; rendu « cuisine professionnelle »",
                "body": """<p>L'inox est le matériau des cuisines professionnelles. Saint-Gobain souligne une surface lisse et hygiénique, la résistance aux chocs et aux écarts de température, l'absence de rouille et un bon rapport qualité-prix ; il s'entretient à l'eau savonneuse ou au vinaigre blanc dilué. C'est une solution très pratique en fond de hotte, juste derrière les feux.</p>
<p>À l'usage, l'inox brossé marque les traces de doigts et les rayures fines, et son aspect technique ne convient pas à tous les intérieurs. Dans un appartement ancien, nous le réservons souvent au seul fond de hotte, associé à une peinture lessivable ou à un autre matériau sur le reste du mur.</p>""",
                "pros": ["Supporte la chaleur et les chocs", "Hygiénique, entretien simple", "Pose rapide en panneau"],
                "cons": ["Rayures et traces visibles", "Style marqué", "Moins chaleureux sur de grandes surfaces"],
            },
            {
                "id": "stratifie",
                "name": "Stratifié",
                "best_for": "Petit budget, rafraîchissement rapide, cuisine avant location ou vente",
                "watch": "Mal à l'aise derrière les plaques de cuisson",
                "body": """<p>Le panneau stratifié imite fidèlement le bois, la pierre ou le béton, est étanche et facile à entretenir, selon Saint-Gobain. Il se pose vite, souvent assorti au plan de travail stratifié, ce qui en fait une bonne option pour rafraîchir une cuisine avant une mise en location ou une vente, sans gros travaux.</p>
<p>Le même guide prévient que sa durabilité est mise à rude épreuve derrière les plaques de cuisson : on le réserve aux zones éloignées de la chaleur, et l'on traite le fond de hotte avec un autre matériau (inox, carrelage). Les chants et les jonctions doivent être bien protégés de l'eau près de l'évier.</p>""",
                "pros": ["Budget le plus accessible", "Pose rapide, peu de poussière", "Nombreux décors imitation"],
                "cons": ["Supporte mal la chaleur directe", "Jonctions sensibles à l'eau", "Rendu moins haut de gamme"],
            },
            {
                "id": "mineral",
                "name": "Même matériau que le plan de travail (quartz, céramique ultracompacte)",
                "best_for": "Cuisine haut de gamme, effet monolithique, très peu de joints",
                "watch": "Budget élevé ; plaques lourdes et grandes à manutentionner",
                "body": """<p>Prolonger le plan de travail sur le mur crée une surface continue, avec peu de joints. {{lien:Cosentino crédences|Cosentino}} met en avant cette continuité pour ses plaques de quartz Silestone, disponibles en très grands formats. Pour sa céramique ultracompacte {{lien:Cosentino Dekton|Dekton}}, le fabricant revendique un classement au feu A1 (incombustible), une très faible porosité, une bonne résistance aux rayures et aux UV, et propose des plaques fines destinées aux murs.</p>
<p>C'est la solution la plus élégante, mais aussi l'une des plus coûteuses, avec des plaques lourdes qui demandent une prise de mesures précise et une manutention soignée dans les escaliers parisiens. Les granits et les surfaces composites (Corian, résines), que Saint-Gobain classe aussi dans le haut de gamme, relèvent de la même logique. Pour comparer ces matériaux côté plan de travail, voyez notre <a href="/guides/plan-de-travail-cuisine-quel-materiau-choisir.html">guide du plan de travail</a>.</p>""",
                "pros": ["Continuité visuelle avec le plan de travail", "Très peu de joints", "Céramique ultracompacte à l'aise près des feux (selon le fabricant)"],
                "cons": ["Budget élevé", "Plaques lourdes, accès à vérifier", "Découpes à prévoir en atelier"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Commencez par la plaque de cuisson.</strong> Derrière les feux, privilégiez un matériau qui supporte la chaleur (carrelage, inox, céramique). Le verre doit rester à au moins 10 cm des plaques, et le stratifié loin de la chaleur directe.</li>
<li><strong>Décidez de la surface.</strong> Toute la longueur du plan de travail, ou seulement un fond de hotte complété par une peinture lessivable : c'est souvent là que se joue le budget.</li>
<li><strong>Pensez entretien.</strong> Moins il y a de joints, plus le nettoyage est rapide : grands carreaux, verre, plaques minérales. Évitez les pierres de parement et briques en relief, qui retiennent la graisse, et le bois, que Saint-Gobain déconseille en crédence.</li>
<li><strong>Anticipez les découpes.</strong> Prises, interrupteurs, hotte, fenêtre : pour le verre et les plaques minérales, tout doit être fixé avant la commande. Profitez-en pour prévoir un <a href="/journal/ampoule-led-comment-choisir-lumens-kelvins.html">éclairage LED sous les meubles hauts</a>.</li>
<li><strong>Vérifiez le mur.</strong> Un support plan et sain conditionne la pose. Dans l'ancien, un mur à reprendre fait partie du chantier : faites-le apparaître dans le <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">devis</a>.</li>
</ol>""",
        "faq": [
            ("Quelle crédence résiste le mieux à la chaleur ?",
             "<p>Le carrelage et l'inox sont les plus indiqués derrière une plaque de cuisson, de même que la céramique ultracompacte selon son fabricant. Le verre doit être placé à au moins 10 cm des plaques et le stratifié loin de la chaleur directe.</p>"),
            ("Peut-on poser une crédence sur un ancien carrelage ?",
             "<p>Souvent, oui, pour un panneau de verre, d'inox ou de stratifié collé, si l'ancien carrelage est plan et bien adhérent. Un nouveau carrelage sur l'ancien demande un primaire adapté et réduit la profondeur au niveau des prises. Nous le vérifions lors du relevé.</p>"),
            ("Quelle hauteur doit faire une crédence ?",
             "<p>Elle couvre généralement l'espace entre le plan de travail et les meubles hauts, et toute la hauteur jusqu'à la hotte en fond de hotte. La hauteur exacte dépend de vos meubles : elle se fixe sur plan.</p>"),
            ("Quelle crédence pour une petite cuisine sombre ?",
             "<p>Une surface claire et lisse renvoie la lumière : verre laqué clair, grands carreaux brillants ou plaque minérale claire. Combinez-la avec un bon éclairage sous les meubles hauts.</p>"),
            ("Combien coûte une crédence posée ?",
             "<p>Cela dépend du matériau, de la surface, du format, des découpes et de l'état du mur. Nous ne donnons pas de fourchette générique : envoyez-nous les dimensions et quelques photos de la cuisine pour un devis.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Crédence de cuisine : comment la choisir ?", "https://www.lamaisonsaintgobain.fr/cuisines/conseils/decorer-sa-cuisine/comment-choisir-la-credence-de-sa-cuisine"),
            ("Cosentino — Murs et plans de travail dans le même matériau", "https://www.cosentino.com/fr-fr/cuisine/credences/"),
            ("Cosentino — Qu'est-ce que Dekton ?", "https://www.cosentino.com/fr-fr/dekton/"),
        ],
        "cta": "Vous rénovez la cuisine d'un appartement à Paris ? Nous relevons le mur, vous aidons à choisir la crédence adaptée à votre plaque et à votre budget, puis la posons avec le plan de travail.",
    },
    {
        "slug": "fenetres-pvc-bois-aluminium-ou-mixte",
        "title": "Fenêtres PVC, bois, alu ou mixte : que choisir ?",
        "h1": "Fenêtres PVC, bois, aluminium ou mixte : que choisir pour un appartement à Paris ?",
        "description": "Fenêtres PVC, bois, aluminium ou mixte bois-alu : isolation, entretien, finesse, règles de copropriété et d'urbanisme. Comparatif pour un appartement à Paris.",
        "date": "2026-12-04",
        "read": 8,
        "image": "/img/og/fenetres-pvc-bois-aluminium-ou-mixte.jpg",
        "intro": """<p>Changer ses fenêtres améliore le confort d'hiver comme d'été, réduit les courants d'air et, sur une rue passante, le bruit. France Rénov' rappelle toutefois que la chaleur s'échappe surtout par les murs et la toiture : en appartement, les fenêtres sont un chantier utile, rarement le seul. Avant de choisir le matériau, il faut aussi savoir ce que la copropriété et les règles d'urbanisme autorisent sur la façade.</p>
<p>Voici les cinq solutions que nous comparons pour un appartement parisien : les quatre matériaux de menuiserie courants (PVC, bois, aluminium, mixte bois-alu) et l'option qui consiste à garder la fenêtre d'origine et à la doubler. Nous ne donnons pas de prix : ils dépendent des dimensions, du nombre de fenêtres, de la pose et de l'accès au chantier. Pour la performance, ce n'est pas seulement le matériau qui compte : le vitrage et la qualité de pose pèsent autant, comme le souligne le guide de l'ADEME.</p>""",
        "verdict": """<ul>
<li><strong>Meilleur rapport isolation / budget, sans entretien :</strong> le PVC, si la copropriété et le secteur l'autorisent.</li>
<li><strong>Immeuble ancien, façade ou secteur protégés, rendu d'origine :</strong> le bois, souvent le seul accepté sur les façades anciennes.</li>
<li><strong>Grandes baies, profilés fins, maximum de lumière :</strong> l'aluminium à rupture de pont thermique.</li>
<li><strong>Le haut de gamme durable (bois à l'intérieur, alu à l'extérieur) :</strong> le mixte bois-alu, pour qui accepte un budget nettement plus élevé.</li>
<li><strong>Façade intouchable ou fenêtres anciennes à conserver :</strong> la double fenêtre intérieure.</li>
</ul>""",
        "options": [
            {
                "id": "pvc",
                "name": "Fenêtres en PVC",
                "best_for": "Bon niveau d'isolation pour un budget maîtrisé, sans entretien",
                "watch": "Parfois refusé par la copropriété ou en secteur protégé ; profilés plus épais",
                "body": """<p>Le PVC est le matériau le plus répandu en rénovation. Le guide de {{lien:Saint-Gobain matériau fenêtre|La Maison Saint-Gobain}} lui reconnaît une très bonne isolation thermique et acoustique, une bonne résistance aux chocs, l'absence de rouille et d'entretien, et le budget le plus bas des matériaux comparés.</p>
<p>Ses limites sont surtout esthétiques et réglementaires : des profilés plus épais que l'aluminium (donc un peu moins de vitrage), un choix de teintes plus restreint, un usage déconseillé pour les très grandes baies, et des mairies ou des copropriétés qui l'interdisent en rénovation. Sur un immeuble haussmannien, vérifiez ce point avant tout.</p>""",
                "pros": ["Très bonne isolation thermique et phonique", "Aucun entretien", "Le budget le plus accessible"],
                "cons": ["Profilés plus épais, moins de clair de vitrage", "Teintes et aspect plus limités", "Pas toujours autorisé sur les façades anciennes"],
            },
            {
                "id": "bois",
                "name": "Fenêtres en bois",
                "best_for": "Immeubles anciens, façades protégées, rendu chaleureux",
                "watch": "Entretien régulier de la finition extérieure",
                "body": """<p>Le bois isole très bien, se façonne à la demande (petits bois, moulures, cintres) et se peint ou se lasure dans toutes les teintes. C'est souvent le seul matériau autorisé en site classé, et le plus proche des menuiseries d'origine des immeubles anciens parisiens. Les essences dures sont naturellement résistantes ; les essences courantes sont traitées contre l'eau, la pourriture et les insectes.</p>
<p>La contrepartie est l'entretien : Saint-Gobain indique une lasure à refaire environ tous les deux ans et une peinture environ tous les dix ans, selon l'exposition. Sur une façade exposée aux intempéries, c'est un point à intégrer dès le départ, d'autant que l'entretien extérieur se fait parfois depuis la rue ou une nacelle.</p>""",
                "pros": ["Excellente isolation", "Sur mesure et fidèle aux façades anciennes", "Matériau renouvelable"],
                "cons": ["Entretien régulier de la finition", "Budget supérieur au PVC", "Grandes baies plus coûteuses"],
            },
            {
                "id": "aluminium",
                "name": "Fenêtres en aluminium (à rupture de pont thermique)",
                "best_for": "Grandes baies, verrières, intérieurs contemporains, maximum de lumière",
                "watch": "Isolation phonique moindre sans profilés renforcés ; budget élevé",
                "body": """<p>L'aluminium est rigide, ne rouille pas et ne demande pas d'entretien. Ses montants très fins laissent passer davantage de lumière, un vrai atout dans un appartement sombre ou sur cour, et le laquage permet presque toutes les couleurs, y compris une teinte différente à l'intérieur et à l'extérieur. Pour isoler correctement, il doit être à <strong>rupture de pont thermique</strong> (une barrière isolante sépare les faces intérieure et extérieure du profilé).</p>
<p>Saint-Gobain signale une isolation phonique plus faible sans châssis renforcé, un budget élevé et une fabrication de la matière brute très consommatrice d'énergie. Sur une rue bruyante, demandez les performances acoustiques de l'ensemble (profilé et vitrage).</p>""",
                "pros": ["Profilés très fins, plus de lumière", "Aucun entretien, couleurs au choix", "Adapté aux grandes dimensions"],
                "cons": ["Exige une rupture de pont thermique", "Acoustique à vérifier", "Budget élevé, matière énergivore à produire"],
            },
            {
                "id": "mixte",
                "name": "Fenêtres mixtes bois-aluminium",
                "best_for": "Rénovation haut de gamme, chaleur du bois à l'intérieur sans entretien dehors",
                "watch": "Le matériau le plus cher, et moins de fabricants",
                "body": """<p>La menuiserie mixte associe un cadre en bois côté intérieur et un capotage en aluminium côté extérieur. On garde l'aspect et l'isolation du bois dans la pièce, et la résistance aux intempéries de l'aluminium sur la façade. Saint-Gobain la classe parmi les meilleures en isolation thermique et acoustique, durable et adaptée aux grandes dimensions.</p>
<p>Son principal frein est le budget, nettement supérieur aux autres matériaux, et une offre moins répandue en France. Elle reste aussi soumise aux règles de façade : l'aluminium extérieur n'est pas forcément accepté là où seul le bois l'est.</p>""",
                "pros": ["Bois à l'intérieur, alu à l'extérieur", "Isolation parmi les meilleures", "Peu d'entretien extérieur"],
                "cons": ["Le budget le plus élevé", "Offre plus restreinte", "Aspect extérieur à faire valider"],
            },
            {
                "id": "double-fenetre",
                "name": "Conserver la fenêtre d'origine et la doubler",
                "best_for": "Façade protégée, fenêtres anciennes de qualité, bruit de rue",
                "watch": "Prend de la place dans l'embrasure et demande une ventilation soignée",
                "body": """<p>Quand la façade ne peut pas être modifiée ou que les fenêtres d'origine méritent d'être gardées, {{lien:France Rénov' menuiseries appartement|France Rénov'}} cite la double fenêtre, posée côté intérieur ou extérieur. Il faut prévoir un écart suffisant entre les deux châssis et des entrées d'air pour limiter la condensation.</p>
<p>Cette solution préserve l'aspect de l'immeuble et améliore souvent nettement le confort acoustique, au prix d'un peu de profondeur dans l'embrasure et de deux fenêtres à ouvrir. C'est une piste à étudier avant de renoncer à une rénovation dans un immeuble où le remplacement serait refusé.</p>""",
                "pros": ["Façade inchangée", "Gain acoustique et thermique", "Pas de dépose des fenêtres anciennes"],
                "cons": ["Deux châssis à ouvrir et entretenir", "Empiète sur l'embrasure", "Condensation si la ventilation est négligée"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Commencez par les règles de la façade.</strong> Changer des fenêtres en modifiant l'aspect extérieur (matériau, couleur, découpage) demande une déclaration préalable en mairie et, en copropriété, l'accord de l'assemblée générale ({{lien:Service-Public fenêtres urbanisme|fiche Service-Public}}). Le règlement de copropriété ou le PLU peuvent imposer un matériau ou une teinte. Voir aussi <a href="/journal/declaration-prealable-de-travaux-quand-la-deposer.html">déclaration préalable : quand la déposer ?</a> et <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété</a>.</li>
<li><strong>Choisissez le type de pose.</strong> Le guide de l'ADEME ({{lien:ADEME isoler sa maison|« Isoler sa maison »}}) privilégie la dépose totale (dormant compris), plus performante et sans perte de lumière, mais qui demande des reprises de maçonnerie. La pose sur l'ancien dormant est plus rapide, au prix d'un peu de surface vitrée et de ponts thermiques.</li>
<li><strong>Comparez les performances, pas seulement le matériau.</strong> Le coefficient Uw (plus il est bas, plus la fenêtre isole) et le facteur solaire Sw (plus il est élevé, plus la fenêtre laisse entrer la chaleur du soleil) figurent sur les fiches techniques. Le double vitrage à isolation renforcée est aujourd'hui le standard.</li>
<li><strong>Pensez ventilation.</strong> Des fenêtres plus étanches réduisent le renouvellement d'air : faites vérifier la ventilation et prévoir des entrées d'air si nécessaire. Un {{lien:Amazon hygromètre|hygromètre}} aide à surveiller l'humidité intérieure les premières semaines.</li>
<li><strong>Vérifiez l'artisan et les aides.</strong> Les aides à la rénovation énergétique évoluent souvent et exigent en général un professionnel RGE et un dossier déposé avant les travaux : contrôlez les conditions sur France Rénov' avant de signer, puis relisez le devis (voir <a href="/journal/devis-travaux-que-verifier-avant-de-signer.html">devis de travaux : que vérifier ?</a>).</li>
</ol>""",
        "faq": [
            ("Quel matériau de fenêtre isole le mieux ?",
             "<p>PVC, bois et mixte bois-alu isolent très bien ; l'aluminium doit être à rupture de pont thermique pour rivaliser. Le vitrage et la qualité de pose comptent autant que le matériau : comparez le coefficient Uw indiqué sur les fiches techniques.</p>"),
            ("Faut-il une autorisation pour changer ses fenêtres à Paris ?",
             "<p>Une déclaration préalable est nécessaire si les travaux modifient l'aspect extérieur du bâtiment. En copropriété, toucher à l'aspect de la façade suppose aussi l'accord de l'assemblée générale, et un locataire doit obtenir l'accord écrit du bailleur.</p>"),
            ("Le PVC est-il interdit dans les immeubles anciens ?",
             "<p>Pas partout, mais certaines mairies, certains secteurs protégés et de nombreux règlements de copropriété l'excluent ou imposent un aspect précis. Consultez le règlement de copropriété, le syndic et les règles d'urbanisme avant de commander.</p>"),
            ("Pose en rénovation ou dépose totale ?",
             "<p>La dépose totale, qui remplace aussi le dormant, est la plus performante et conserve la surface vitrée. La pose sur l'ancien dormant est plus rapide et moins salissante, mais réduit un peu la lumière et ne supprime pas tous les ponts thermiques.</p>"),
            ("Combien coûte le remplacement d'une fenêtre ?",
             "<p>Tout dépend des dimensions, du matériau, du vitrage, du type de pose et de l'accès (étage, cour, rue). Nous ne donnons pas de fourchette générique : envoyez-nous le nombre de fenêtres, leurs dimensions approximatives et quelques photos pour un devis.</p>"),
        ],
        "sources": [
            ("France Rénov' — Isoler les menuiseries extérieures en appartement", "https://france-renov.gouv.fr/renovation/isolation/menuiseries-exterieures-appartement"),
            ("ADEME — Guide pratique « Isoler sa maison »", "https://www.ecologie.gouv.fr/sites/default/files/documents/guide-pratique-isoler-sa-maison.pdf"),
            ("Service-Public — Règles d'urbanisme pour changer une fenêtre, un volet ou une porte", "https://www.service-public.gouv.fr/particuliers/vosdroits/F36762"),
            ("La Maison Saint-Gobain — Quel matériau choisir pour ma fenêtre ?", "https://www.lamaisonsaintgobain.fr/guides-travaux/tout-savoir-sur-les-menuiseries-exterieures/quel-materiau-choisir-pour-ma-fenetre"),
        ],
        "cta": "Vous voulez changer ou doubler les fenêtres d'un appartement à Paris ? Nous vérifions avec vous les règles de la copropriété et de la façade, puis vous proposons la solution adaptée.",
    },
    {
        "slug": "douche-italienne-ou-receveur-extra-plat",
        "title": "Douche à l'italienne ou receveur extra-plat ?",
        "h1": "Douche à l'italienne ou receveur extra-plat : que choisir ?",
        "description": "Douche à l'italienne carrelée, receveur à carreler ou receveur extra-plat : que choisir pour une salle de bains à Paris ? Hauteur, évacuation, étanchéité.",
        "date": "2026-12-02",
        "read": 8,
        "image": "/img/og/douche-italienne-ou-receveur-extra-plat.jpg",
        "intro": """<p>Remplacer une baignoire par une douche de plain-pied est l'un des travaux les plus demandés dans les salles de bains parisiennes. Mais « douche à l'italienne » recouvre plusieurs techniques très différentes : un sol carrelé façonné en pente sur place, un receveur à carreler préfabriqué, ou un receveur extra-plat posé ou encastré. Elles n'exigent ni la même hauteur sous le sol, ni le même niveau d'exigence sur l'étanchéité.</p>
<p>En appartement, tout se joue sur une question : peut-on loger l'évacuation et sa pente sous le sol, sans toucher à la dalle de l'immeuble ? Voici les cinq solutions que nous comparons avant chaque chantier de salle de bains, de la plus intégrée à la plus simple. Nous ne donnons pas de prix : ils dépendent surtout de l'existant (plancher, évacuations, murs). Pour le revêtement du reste de la pièce, voyez aussi notre comparatif <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">parquet, stratifié, vinyle ou carrelage</a>.</p>""",
        "verdict": """<ul>
<li><strong>Vraie douche de plain-pied, sur mesure, sol continu :</strong> la douche à l'italienne carrelée sur chape, si la hauteur sous le sol le permet.</li>
<li><strong>Peu de hauteur disponible mais envie d'un sol continu :</strong> l'évacuation murale ou le receveur à carreler à pente intégrée.</li>
<li><strong>Plain-pied avec une pose plus sûre et plus rapide :</strong> le receveur extra-plat encastré à fleur du sol.</li>
<li><strong>Petit budget, location, vente prochaine, plancher intouchable :</strong> le receveur extra-plat posé sur le sol, avec un ressaut de quelques centimètres.</li>
<li><strong>Accessibilité (âge, mobilité réduite) :</strong> une solution sans ressaut, avec un sol antidérapant ; des aides comme MaPrimeAdapt' peuvent la financer sous conditions.</li>
</ul>""",
        "options": [
            {
                "id": "italienne-carrelee",
                "name": "Douche à l'italienne carrelée sur chape",
                "best_for": "Grandes douches sur mesure, sol continu de la pièce à la douche, rénovation lourde",
                "watch": "Hauteur sous le sol, pentes, étanchéité : aucun défaut n'est toléré",
                "body": """<p>C'est la douche à l'italienne « traditionnelle » : le sol est façonné sur place avec une pente vers un siphon de sol ou un caniveau, puis recouvert d'un système d'étanchéité (natte ou enduit) et de carrelage. Elle s'adapte à toutes les formes et à tous les formats de carreaux, et le même carrelage peut couvrir toute la salle de bains.</p>
<p>C'est aussi la solution la plus exigeante. Le guide de {{lien:Saint-Gobain douche italienne|La Maison Saint-Gobain}} le résume : l'étanchéité d'une douche à l'italienne « ne supporte aucun défaut ». Il faut traiter le sol, les murs et surtout les jonctions, et loger le siphon et la pente d'évacuation sous le sol. En appartement, on ne peut pas toujours décaisser : il faut alors surélever le sol, ce qui recrée une marche, ou reprendre les canalisations jusqu'à la colonne. Le carrelage doit être adapté aux pieds nus mouillés (antidérapant).</p>""",
                "pros": ["Totalement sur mesure (forme, format, carrelage)", "Sol continu, rendu le plus haut de gamme", "Aucun bac visible"],
                "cons": ["Demande de la hauteur sous le sol pour l'évacuation", "Étanchéité très exigeante, à confier à un professionnel assuré", "Chantier le plus long et le plus lourd"],
            },
            {
                "id": "evacuation-murale",
                "name": "Plain-pied avec évacuation murale",
                "best_for": "Rénovation en appartement quand on ne peut pas percer ou creuser le sol",
                "watch": "Il faut une cloison ou un doublage technique derrière la douche",
                "body": """<p>Variante de la douche carrelée : au lieu d'un siphon dans le sol, l'eau est récupérée en pied de mur et l'évacuation passe dans une cloison technique (bâti-support en applique). Le fabricant {{lien:Geberit plain-pied|Geberit}} présente cette solution comme adaptée aux rénovations et aux espaces réduits, avec un carrelage de sol sans interruption.</p>
<p>Elle supprime la grille au sol et une partie des contraintes de hauteur, mais demande de créer un doublage derrière la douche, ce qui prend quelques centimètres de profondeur sur la pièce. La pente du sol vers le mur et l'étanchéité restent à réaliser avec le même soin qu'une douche à l'italienne classique.</p>""",
                "pros": ["Pas de siphon dans le sol", "Sol carrelé continu, très épuré", "Souvent la clé d'un plain-pied en étage"],
                "cons": ["Nécessite une cloison ou un doublage technique", "Mêmes exigences d'étanchéité que la version carrelée", "Moins courant : poseur habitué indispensable"],
            },
            {
                "id": "receveur-a-carreler",
                "name": "Receveur à carreler (pente intégrée)",
                "best_for": "Rendu d'une douche carrelée avec une base préfabriquée plus fiable",
                "watch": "Formats et position de la bonde imposés par le fabricant",
                "body": """<p>C'est un panneau préfabriqué, léger, qui intègre déjà les pentes jusqu'à la bonde et que l'on recouvre de carrelage. Les fabricants de ces systèmes (par exemple le receveur Fundo de wedi présenté par {{lien:Saint-Gobain receveur à carreler|La Maison Saint-Gobain}}) le décrivent comme étanche et découpable, pour une pose de plain-pied, sur réhausse ou en angle.</p>
<p>Il évite de façonner la pente à la main, qui est l'étape la plus délicate d'une douche à l'italienne, tout en gardant un carrelage continu. Il faut en revanche choisir parmi les formats et les positions d'évacuation proposés, et respecter strictement le système d'étanchéité du fabricant aux raccords avec les murs et le sol.</p>""",
                "pros": ["Pentes faites en usine, régulières", "Faible épaisseur, adapté à la rénovation", "Carrelage continu comme une douche maçonnée"],
                "cons": ["Formats et emplacements de bonde imposés", "Jonctions à traiter avec le système du fabricant", "Reste un chantier de carreleur"],
            },
            {
                "id": "receveur-encastre",
                "name": "Receveur extra-plat encastré",
                "best_for": "Plain-pied simple et fiable, salles de bains familiales",
                "watch": "Il faut encastrer le receveur et son siphon dans le sol",
                "body": """<p>Un receveur extra-plat (résine, céramique, acier émaillé ou matériau minéral selon les gammes) est posé de façon que sa surface arrive au niveau du sol fini. Visuellement, on obtient une douche de plain-pied ; techniquement, la pente et l'étanchéité de la zone de douche sont assurées par le receveur lui-même.</p>
<p>C'est souvent le meilleur compromis en rénovation : moins de risques qu'une douche entièrement carrelée, un entretien simple, de nombreux formats et coloris. La condition reste la même : il faut pouvoir loger le receveur, ses pieds et sa bonde dans l'épaisseur du sol, d'où l'importance de faire vérifier le plancher et le trajet des évacuations avant de choisir.</p>""",
                "pros": ["Plain-pied avec une étanchéité plus simple", "Surface d'un seul tenant, facile à nettoyer", "Pose plus rapide qu'une douche carrelée"],
                "cons": ["Encastrement à prévoir dans le sol", "Formats standards (découpe possible selon les matériaux)", "Joint périphérique à surveiller et refaire"],
            },
            {
                "id": "receveur-pose",
                "name": "Receveur extra-plat posé sur le sol",
                "best_for": "Petits budgets, location, préparation d'une vente, plancher qu'on ne peut pas toucher",
                "watch": "Il reste une petite marche : ce n'est pas une douche de plain-pied",
                "body": """<p>Le receveur extra-plat est simplement posé sur le sol existant (sur pieds réglables ou sur un lit de pose), avec sa bonde au-dessus du plancher. La {{lien:Saint-Gobain douche italienne|Maison Saint-Gobain}} rappelle que les bondes et receveurs extra-plats limitent le décrochement à quelques centimètres, là où une douche carrelée surélevée imposerait une vraie marche.</p>
<p>C'est la solution la plus rapide et la moins invasive pour remplacer une baignoire, et elle suffit largement pour moderniser une salle de bains avant de vendre ou de louer. Elle laisse toutefois un petit ressaut, moins adapté à une personne à mobilité réduite, et la pente d'évacuation sous le receveur doit rester suffisante.</p>""",
                "pros": ["Aucune intervention lourde sur le sol", "Chantier le plus court", "Facile à remplacer plus tard"],
                "cons": ["Petit ressaut à l'entrée de la douche", "Rendu moins intégré", "Moins adapté à la perte d'autonomie"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Faites mesurer la hauteur disponible.</strong> Tout dépend de l'épaisseur du sol et du trajet vers la descente d'eaux usées : c'est ce relevé, pas le catalogue, qui dit si un vrai plain-pied est possible.</li>
<li><strong>Vérifiez les règles de la copropriété.</strong> Les travaux restent privatifs, mais toucher aux canalisations communes ou percer la dalle demande en général l'accord de l'assemblée générale ({{lien:Service-Public copropriété|service-public.fr}}). Lisez aussi <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></li>
<li><strong>Exigez une étanchéité sous carrelage</strong> dans toute la zone de douche (et pas seulement un joint), surtout au-dessus d'un voisin. Un dégât des eaux par infiltration coûte bien plus cher que l'étanchéité.</li>
<li><strong>Pensez à l'accessibilité.</strong> Remplacer une baignoire par une douche fait partie des travaux finançables par {{lien:Service-Public MaPrimeAdapt|MaPrimeAdapt'}}, sous conditions d'âge ou de handicap et de ressources, et à condition d'attendre l'accord de l'Anah avant de commencer.</li>
<li><strong>Vérifiez l'assurance de l'artisan.</strong> Une douche à l'italienne mal faite se révèle souvent après plusieurs mois : demandez l'attestation décennale (voir <a href="/journal/assurance-decennale-artisan-que-verifier.html">assurance décennale : que vérifier ?</a>).</li>
</ol>
<p>Côté entretien, quelle que soit la solution, une {{lien:Amazon raclette douche|raclette de douche}} après usage limite le calcaire sur la paroi et les joints.</p>""",
        "faq": [
            ("Peut-on faire une douche à l'italienne dans un appartement ?",
             "<p>Oui, dans la plupart des cas, mais pas toujours avec un sol parfaitement de plain-pied. Si l'on ne peut pas décaisser le sol, on passe par une évacuation murale, un receveur à carreler de faible épaisseur ou un léger rehaussement. Un relevé sur place permet de trancher.</p>"),
            ("Quelle différence entre douche à l'italienne et receveur extra-plat ?",
             "<p>Dans une douche à l'italienne, c'est le sol carrelé lui-même qui forme la pente et doit être rendu étanche. Avec un receveur extra-plat, la pente et l'étanchéité de la zone de douche sont assurées par un bac préfabriqué, posé sur le sol ou encastré à fleur.</p>"),
            ("Une douche à l'italienne fuit-elle plus souvent ?",
             "<p>Le risque vient de la mise en œuvre : pentes mal réglées, jonctions murs / sol mal traitées, étanchéité incomplète. Bien faite par un professionnel assuré, avec un système d'étanchéité complet, elle est fiable. Un receveur réduit le nombre de points critiques.</p>"),
            ("Faut-il une autorisation pour remplacer une baignoire par une douche ?",
             "<p>Pas d'autorisation d'urbanisme pour des travaux intérieurs. En copropriété, l'accord de l'assemblée générale est nécessaire si les travaux touchent aux parties communes (dalle, colonne d'évacuation). Un locataire doit obtenir l'accord de son bailleur.</p>"),
            ("Combien coûte une douche à l'italienne ?",
             "<p>Cela dépend avant tout de l'existant : dépose de la baignoire, état du plancher, trajet des évacuations, surface à carreler. Nous ne donnons pas de fourchette générique : envoyez-nous des photos et les dimensions de votre salle de bains pour un devis précis.</p>"),
        ],
        "sources": [
            ("La Maison Saint-Gobain — Installer une douche à l'italienne", "https://www.lamaisonsaintgobain.fr/salles-de-bain/conseils/equipement-de-la-salle-de-bain/installer-une-douche-l-italienne"),
            ("La Maison Saint-Gobain — Receveur de douche à carreler Fundo Primo", "https://www.lamaisonsaintgobain.fr/innovation-produit/receveur-de-douche-carreler-fundo-primo"),
            ("Geberit — Solutions pour douches à zéro ressaut (brochure)", "https://geberit.fr/_assets/local-media/catalogues/fichiers-pdf/brochure-zero-ressaut-bd.pdf"),
            ("Service-Public.fr — MaPrimeAdapt' : travaux d'adaptation du logement à la perte d'autonomie", "https://www.service-public.gouv.fr/particuliers/vosdroits/F37501"),
        ],
        "cta": "Vous voulez remplacer votre baignoire par une douche dans un appartement à Paris ? Nous venons relever la hauteur disponible et les évacuations, puis vous proposons la solution adaptée.",
    },
    {
        "slug": "finition-peinture-mate-velours-satinee-brillante",
        "title": "Finition peinture : mate, velours, satinée ou brillante ?",
        "h1": "Finition peinture : mate, velours, satinée ou brillante ?",
        "description": "Mate, velours, satinée ou brillante : quelle finition de peinture choisir pièce par pièce ? Murs, plafonds, cuisine, salle de bains, boiseries : le comparatif.",
        "date": "2026-11-29",
        "read": 7,
        "image": "/img/og/finition-peinture-mate-velours-satinee-brillante.jpg",
        "intro": """<p>À teinte égale, la finition peinture change tout : la façon dont le mur renvoie la lumière, la visibilité de ses défauts et sa résistance au lavage. Une même couleur paraîtra profonde et douce en mat, plus lumineuse en satiné. Choisir la mauvaise finition, c'est s'exposer à un plafond qui révèle chaque bosse ou à un couloir impossible à nettoyer.</p>
<p>Voici les quatre niveaux de brillance que l'on rencontre en rénovation, du plus mat au plus brillant, avec les pièces où chacun a sa place. Les fabricants les classent selon leur brillant spéculaire, mais les appellations varient d'une marque à l'autre : fiez-vous à la fiche technique du produit. Pour le sol qui ira avec, voyez notre comparatif <a href="/guides/revetement-de-sol-parquet-stratifie-vinyle-carrelage.html">parquet, stratifié, vinyle ou carrelage</a>.</p>""",
        "verdict": """<ul>
<li><strong>Plafonds, salon, chambre d'adulte :</strong> le mat, qui absorbe la lumière et discrétise les défauts.</li>
<li><strong>Chambres (y compris d'enfant), pièces sèches à vivre :</strong> le velours, bon compromis entre rendu et entretien.</li>
<li><strong>Cuisine, salle de bains, couloir, entrée :</strong> le satiné, qui se lessive, à condition d'avoir un mur bien lisse.</li>
<li><strong>Portes, plinthes, menuiseries, métal :</strong> le satiné ou le brillant (laque), pour la résistance aux chocs et au nettoyage.</li>
<li><strong>Appartement à vendre :</strong> mat ou velours clair sur les murs, satiné sur les boiseries, pour des photos sans reflets.</li>
</ul>""",
        "options": [
            {
                "id": "mat",
                "name": "Mat",
                "best_for": "Plafonds, salons, chambres d'adultes, murs un peu irréguliers",
                "watch": "Pièces de passage, cuisine, salle de bains, chambres d'enfant",
                "body": """<p>La peinture mate absorbe la lumière au lieu de la renvoyer. C'est ce qui lui donne un rendu profond et élégant, et c'est surtout ce qui la rend précieuse dans les appartements anciens : moins tendue qu'une satinée, elle laisse moins voir les petits défauts du support. C'est la finition de référence pour les plafonds.</p>
<p>Le revers, rappelé par les fabricants : plus une peinture est mate, plus elle est poreuse. Elle supporte au mieux un nettoyage léger, et les taches s'y incrustent. On l'évite donc dans les couloirs, la cuisine, la salle de bains et les chambres d'enfant. Certaines gammes récentes affichent un mat lessivable : vérifiez la classe de résistance au lavage sur la fiche technique.</p>""",
                "pros": ["Rendu profond, couleurs denses", "Atténue les petits défauts du mur", "Aucun reflet gênant (idéal en photo)"],
                "cons": ["Poreuse : retient les taches", "Lavage léger seulement", "Retouches parfois visibles"],
            },
            {
                "id": "velours",
                "name": "Velours",
                "best_for": "Chambres, chambres d'enfant, séjours, toutes les pièces sèches",
                "watch": "Pièces humides et murs très abîmés",
                "body": """<p>Le velours se situe entre le mat et le satiné : un léger reflet soyeux, presque poudré. Il masque encore légèrement les défauts du support tout en étant nettement plus facile à entretenir qu'un mat ; de nombreuses gammes velours sont annoncées lessivables par leur fabricant.</p>
<p>C'est la finition « passe-partout » des pièces sèches, souvent le meilleur choix quand on hésite pour un séjour ou une chambre. Elle convient aussi très bien à un appartement que l'on prépare pour la vente : rendu chaleureux, entretien facile pendant les visites.</p>""",
                "pros": ["Bon compromis rendu / entretien", "Souvent lessivable", "Tolère encore de légers défauts"],
                "cons": ["Moins couvrante visuellement qu'un mat sur un mur irrégulier", "Pas la plus adaptée aux pièces très humides"],
            },
            {
                "id": "satinee",
                "name": "Satinée",
                "best_for": "Cuisine, salle de bains, WC, couloirs, entrée, boiseries",
                "watch": "Support imparfait : le satin révèle chaque défaut",
                "body": """<p>La peinture satinée renvoie une partie de la lumière. Moins poreuse que le mat, elle résiste mieux et se lessive : les taches ne s'y installent pas. C'est la finition des pièces humides et des zones de passage où l'on frotte les murs.</p>
<p>Sa contrainte est la préparation. Plus une peinture est satinée, plus elle est tendue et plus elle souligne les bosses, les raccords d'enduit et les traces de reprise, surtout en blanc. Il faut un support très lisse (rebouchage, ponçage, sous-couche), et c'est souvent là que se joue la différence entre un résultat amateur et un résultat propre. Un {{lien:Amazon ruban de masquage|ruban de masquage de peintre}} aide à obtenir des arrêts nets autour des boiseries.</p>""",
                "pros": ["Lessivable, résiste aux taches", "Adaptée aux pièces humides et de passage", "Éclaire légèrement la pièce"],
                "cons": ["Révèle les défauts du mur", "Exige une préparation soignée", "Reflets sur les grandes surfaces"],
            },
            {
                "id": "brillante",
                "name": "Brillante (laque)",
                "best_for": "Portes, plinthes, menuiseries, radiateurs, métal, meubles peints",
                "watch": "Grandes surfaces murales et supports imparfaits",
                "body": """<p>La finition brillante agit presque comme un miroir. Très fermée, elle est la plus résistante aux chocs et au nettoyage, d'où son usage sur les boiseries, le métal et les meubles. Elle peut aussi donner un effet laqué spectaculaire sur une porte ou un meuble ancien.</p>
<p>Sur un mur entier, elle montre la moindre imperfection et crée des reflets marqués : elle est rarement conseillée en intérieur sur de grandes surfaces. Pour une application régulière sur les boiseries, on utilise un {{lien:Amazon rouleau laqueur|rouleau laqueur}} ou un pinceau adapté à la laque.</p>""",
                "pros": ["La plus résistante et la plus facile à nettoyer", "Effet laqué décoratif", "Idéale pour menuiseries et métal"],
                "cons": ["Montre tous les défauts", "Reflets très marqués sur un mur", "Application plus technique"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Regardez l'état du mur.</strong> Mur ancien, plâtre irrégulier, reprises visibles : restez en mat ou velours, ou prévoyez un vrai travail de préparation avant un satiné.</li>
<li><strong>Pensez à l'usage de la pièce.</strong> Humidité, éclaboussures, passages, mains d'enfants : il faut une finition lessivable (velours lessivable ou satiné).</li>
<li><strong>Tenez compte de la lumière.</strong> Une pièce sombre gagne un peu de luminosité avec une finition légèrement satinée ; une pièce très exposée ou rasante supporte mal les reflets.</li>
<li><strong>Jouez le contraste murs / boiseries.</strong> Murs mats ou velours et boiseries satinées : c'est la combinaison classique, durable et facile à vivre.</li>
<li><strong>Vérifiez l'étiquette.</strong> Pour l'intérieur, l'étiquette « Émissions dans l'air intérieur » est obligatoire ; la classe A+ correspond aux plus faibles émissions ({{lien:Écologie étiquetage COV|ministère de la Transition écologique}}). Aérez largement pendant et après les travaux.</li>
</ol>
<p>Vous préparez une vente ? Notre page <a href="/home-staging-paris.html">home staging à Paris</a> explique comment nous rafraîchissons un appartement avant les photos et les visites. Et si les travaux touchent aux parties communes ou à l'aspect extérieur, lisez <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></p>""",
        "faq": [
            ("Quelle finition de peinture pour un plafond ?",
             "<p>Le mat, dans la grande majorité des cas. Il absorbe la lumière et n'accroche pas les reflets, ce qui évite de souligner les irrégularités, très visibles en lumière rasante sur un plafond.</p>"),
            ("Peut-on mettre de la peinture mate dans une salle de bains ?",
             "<p>C'est déconseillé : la peinture mate est poreuse et supporte mal les lavages répétés. Dans une salle de bains ou une cuisine, on choisit une finition satinée, idéalement un produit conçu pour les pièces humides.</p>"),
            ("Velours ou satiné pour une chambre d'enfant ?",
             "<p>Les deux fonctionnent. Le velours garde un rendu plus doux et tolère mieux les petits défauts ; le satiné se nettoie encore plus facilement mais demande un mur bien lisse. Dans tous les cas, vérifiez que la peinture est annoncée lessivable.</p>"),
            ("Faut-il la même finition sur les murs et les boiseries ?",
             "<p>Non. La pratique courante est une finition mate ou velours sur les murs et satinée (ou brillante) sur les portes, plinthes et encadrements, plus exposés aux chocs et aux mains.</p>"),
            ("Combien coûte la peinture d'un appartement ?",
             "<p>Cela dépend surtout de l'état des murs et du temps de préparation (rebouchage, ponçage, sous-couche), plus que de la finition elle-même. Nous préférons ne pas avancer de chiffre générique : envoyez-nous quelques photos pour un devis précis.</p>"),
        ],
        "sources": [
            ("Tollens — Peinture mat ou satin : quelle finition choisir", "https://tollens.com/conseils/comprendre-la-peinture/peintures-mat-satin"),
            ("Ministère de la Transition écologique — Étiquetage des produits de construction (émissions dans l'air intérieur)", "https://www.ecologie.gouv.fr/politiques-publiques/etiquetage-produits-construction"),
        ],
    },
    {
        "slug": "revetement-de-sol-parquet-stratifie-vinyle-carrelage",
        "title": "Revêtement de sol : parquet, stratifié, vinyle, carrelage",
        "h1": "Revêtement de sol : parquet, stratifié, vinyle ou carrelage ?",
        "description": "Parquet massif ou contrecollé, stratifié, vinyle, carrelage : quel revêtement de sol choisir pour un appartement à Paris ? Le comparatif, pièce par pièce.",
        "date": "2026-11-27",
        "read": 9,
        "image": "/img/og/revetement-de-sol-parquet-stratifie-vinyle-carrelage.jpg",
        "intro": """<p>Le revêtement de sol, c'est ce que l'on voit en premier en entrant dans une pièce, et ce que l'on use tous les jours. En appartement parisien, le choix se joue sur quatre critères : la pièce (sèche ou humide), le bruit transmis aux voisins du dessous, l'entretien que vous êtes prêt à faire et la durée pendant laquelle vous comptez garder le logement.</p>
<p>Voici les cinq familles que nous posons le plus souvent en rénovation, avec leurs vrais points forts et leurs limites. Nous ne donnons pas de prix au mètre carré : ils dépendent du produit, de l'état du support, de la sous-couche, des seuils et plinthes, et de la pose. Avant de remplacer un sol en copropriété, lisez aussi <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></p>""",
        "verdict": """<ul>
<li><strong>Séjour et chambres, logement gardé longtemps :</strong> le parquet massif, qui se ponce et se rénove.</li>
<li><strong>Rendu bois authentique, pose plus simple :</strong> le parquet contrecollé.</li>
<li><strong>Budget serré, location ou préparation d'une vente :</strong> le stratifié, avec une {{lien:Amazon sous-couche acoustique|sous-couche acoustique}} adaptée.</li>
<li><strong>Cuisine, entrée, salle de bains sans carrelage :</strong> le vinyle (lames ou rouleau).</li>
<li><strong>Salle de bains, douche à l'italienne, pièces très sollicitées :</strong> le carrelage en grès cérame.</li>
</ul>""",
        "options": [
            {
                "id": "parquet-massif",
                "name": "Parquet massif",
                "best_for": "Séjours et chambres, appartements anciens, logement gardé longtemps",
                "watch": "Eau stagnante, variations d'humidité, rayures des pieds de meubles",
                "body": """<p>Chaque lame est taillée dans une seule épaisseur de bois (chêne le plus souvent). C'est le sol des appartements haussmanniens : point de Hongrie, bâtons rompus, lames droites. Son grand atout est sa longévité : un parquet massif usé se ponce et se vitrifie ou se huile à nouveau, plusieurs fois au cours de sa vie.</p>
<p>Il reste un matériau vivant, sensible à l'eau et aux écarts d'humidité : on l'évite dans la salle de bains et on le nettoie avec une serpillière bien essorée. Des {{lien:Amazon patins feutre|patins en feutre}} sous les chaises limitent les rayures. Si vous avez déjà un parquet ancien sous une moquette, sa rénovation est souvent plus intéressante qu'un remplacement.</p>""",
                "pros": ["Très durable, se ponce et se rénove plusieurs fois", "Matériau noble, valorise un bien ancien", "Grand choix de poses (bâtons rompus, point de Hongrie…)"],
                "cons": ["Sensible à l'eau et à l'humidité", "Pose plus longue, souvent collée ou clouée", "Bruits de pas si la pose n'intègre pas d'isolation"],
            },
            {
                "id": "parquet-contrecolle",
                "name": "Parquet contrecollé",
                "best_for": "Rendu bois véritable avec une pose plus rapide, y compris flottante",
                "watch": "Épaisseur de la couche d'usure : elle conditionne les ponçages possibles",
                "body": """<p>Le contrecollé associe une couche supérieure en bois noble (la couche d'usure) à un support en bois ou en panneau. En surface, c'est du vrai bois ; dessous, la structure en couches le rend plus stable que le massif face aux variations d'humidité.</p>
<p>Il se pose collé ou flottant (clipsé sur une sous-couche), ce qui le rend adapté à la rénovation. Le point à vérifier est l'épaisseur de la couche d'usure indiquée par le fabricant : plus elle est épaisse, plus le parquet pourra être poncé un jour. Certaines couches très fines ne se poncent pas.</p>""",
                "pros": ["Vrai bois en surface", "Plus stable que le massif", "Pose flottante possible, rapide en rénovation"],
                "cons": ["Nombre de ponçages limité par la couche d'usure", "Craint l'eau stagnante comme tout parquet", "Sonorité « creuse » en pose flottante sans bonne sous-couche"],
            },
            {
                "id": "stratifie",
                "name": "Stratifié",
                "best_for": "Petits budgets, location, home staging avant vente",
                "watch": "Eau sur les joints, sonorité, impossible à poncer",
                "body": """<p>Le stratifié n'est pas du bois : c'est un panneau de fibres recouvert d'une image décorative et d'une couche de protection. Les décors récents imitent bien le bois ou la pierre, et la surface résiste bien aux rayures du quotidien. Il se pose en flottant, rapidement, souvent directement sur l'ancien sol s'il est plan.</p>
<p>Son âme en fibres craint l'eau : les fabricants recommandent un nettoyage à la serpillière à peine humide, sans excès d'eau (voir les conseils de {{lien:Quick-Step humidité|Quick-Step}}). Certaines gammes sont annoncées résistantes à l'eau : fiez-vous à la fiche technique du fabricant pour savoir dans quelles pièces elles sont admises. Une rayure profonde ne se répare pas : on remplace la lame.</p>""",
                "pros": ["Économique et rapide à poser", "Bonne résistance aux rayures de surface", "Grand choix de décors"],
                "cons": ["Ne se ponce pas : une lame abîmée se remplace", "Sensible à l'eau selon la gamme", "Bruit de pas sans sous-couche acoustique adaptée"],
            },
            {
                "id": "vinyle",
                "name": "Vinyle (lames ou rouleau)",
                "best_for": "Cuisine, entrée, salle de bains sans carrelage, petits budgets",
                "watch": "Support parfaitement plan, objets lourds et pieds pointus",
                "body": """<p>Le sol vinyle (PVC) existe en rouleau, en dalles ou en lames clipsables ou à coller (souvent appelées LVT). Il est souple, doux et silencieux sous le pied, et sa surface ne craint pas l'eau : les fabricants comme {{lien:Tarkett pièces humides|Tarkett}} le présentent comme une solution pour la cuisine et la salle de bains, à condition d'une pose soignée aux jonctions et en périphérie.</p>
<p>Il demande un support très plan : les défauts du sol en dessous finissent par se voir. Les pieds de meubles lourds ou pointus peuvent le marquer. Les décors bois et pierre sont réalistes, mais le toucher reste différent d'un matériau naturel.</p>""",
                "pros": ["Surface insensible à l'eau", "Confortable et silencieux", "Pose rapide, faible épaisseur (pratique pour les seuils)"],
                "cons": ["Exige un support très plan", "Peut se marquer sous les charges lourdes", "Aspect moins noble qu'un bois ou une pierre"],
            },
            {
                "id": "carrelage",
                "name": "Carrelage (grès cérame)",
                "best_for": "Salle de bains, douche à l'italienne, cuisine, entrée",
                "watch": "Poids, bruits d'impact, pose et joints exigeants",
                "body": """<p>Le grès cérame est le carrelage le plus courant aujourd'hui : dense, peu poreux, très résistant à l'eau, aux taches et à l'usure. C'est le revêtement de référence pour la salle de bains et la seule option sérieuse sous une douche de plain-pied. Les grands formats et les imitations bois, béton ou pierre permettent d'unifier plusieurs pièces.</p>
<p>Il est froid au toucher (sauf plancher chauffant), lourd, et sa pose demande un support sain, des joints soignés et, dans les pièces d'eau, une étanchéité sous carrelage. En copropriété, remplacer une moquette par du carrelage collé peut augmenter fortement les bruits de chocs chez le voisin du dessous : prévoyez une sous-couche acoustique adaptée.</p>""",
                "pros": ["Insensible à l'eau, très durable", "Entretien simple", "Seul choix fiable sous une douche à l'italienne"],
                "cons": ["Froid et dur sous le pied", "Lourd, pose longue et technique", "Transmet les bruits de chocs sans isolation"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Partez de la pièce.</strong> Pièces sèches (séjour, chambres) : parquet, contrecollé ou stratifié. Pièces humides : carrelage ou vinyle. Une même teinte déclinée dans plusieurs matériaux garde l'unité de l'appartement.</li>
<li><strong>Pensez aux voisins du dessous.</strong> Les bruits de pas se transmettent par le plancher ; l'{{lien:ADEME bruit|ADEME}} rappelle l'intérêt d'une sous-couche ou d'une chape désolidarisée pour les limiter. Vérifiez aussi ce qu'impose votre règlement de copropriété avant de changer un sol.</li>
<li><strong>Regardez l'horizon de temps.</strong> Vous restez longtemps : un sol qui se rénove (massif, contrecollé épais, carrelage). Vous vendez bientôt : un sol neutre et propre suffit, c'est souvent la base d'un <a href="/home-staging-paris.html">home staging</a> efficace.</li>
<li><strong>Faites vérifier le support.</strong> Planéité, humidité, ancien revêtement à déposer ou non : c'est souvent ce qui fait varier le chantier et le devis.</li>
<li><strong>Anticipez les seuils.</strong> Les épaisseurs différentes entre pièces créent des ressauts ; les portes peuvent devoir être recoupées.</li>
</ol>
<p>Vous refaites aussi la cuisine ? Notre guide <a href="/guides/plan-de-travail-cuisine-quel-materiau-choisir.html">plan de travail : quel matériau choisir ?</a> vous aidera à assortir sol et plan.</p>""",
        "faq": [
            ("Quel revêtement de sol choisir pour une salle de bains ?",
             "<p>Le carrelage en grès cérame est la référence, et le seul choix fiable sous une douche à l'italienne. Le vinyle est une alternative confortable hors zone de douche. Le parquet et le stratifié classiques sont à éviter dans les pièces d'eau, sauf gammes explicitement prévues par le fabricant.</p>"),
            ("Parquet massif ou contrecollé : quelle différence ?",
             "<p>Le massif est en bois sur toute son épaisseur et peut être poncé plusieurs fois. Le contrecollé n'a qu'une couche de bois noble en surface, sur un support plus stable : il se pose plus facilement, mais le nombre de ponçages dépend de l'épaisseur de cette couche.</p>"),
            ("Peut-on poser un nouveau sol sur l'ancien ?",
             "<p>Souvent oui pour un stratifié, un contrecollé flottant ou certains vinyles, si l'ancien sol est plan, sain et bien adhérent. La surépaisseur peut toutefois imposer de recouper les portes et créer des seuils. Un diagnostic du support avant devis évite les mauvaises surprises.</p>"),
            ("Faut-il une autorisation pour changer le sol en copropriété ?",
             "<p>Changer un revêtement à l'intérieur de son lot ne demande en général pas d'accord de l'assemblée générale, mais le règlement de copropriété peut imposer des exigences acoustiques. Vous restez responsable si le nouveau sol aggrave les nuisances chez le voisin. Voir <a href=\"/journal/travaux-copropriete-faut-il-une-autorisation.html\">notre article sur les travaux en copropriété</a>.</p>"),
            ("Combien coûte la pose d'un revêtement de sol ?",
             "<p>Cela dépend du matériau, de la surface, de l'état du support, de la sous-couche, des plinthes et des seuils. Nous ne donnons pas de fourchette générique : envoyez-nous des photos et les surfaces pour un devis précis.</p>"),
        ],
        "sources": [
            ("ADEME — Isolation phonique : réduire les nuisances sonores", "https://agirpourlatransition.ademe.fr/particuliers/proteger-sante/proteger-bruit/isolation-phonique-reduire-nuisances-sonores"),
            ("ADEME — Guide pratique « Isoler son logement du bruit »", "https://librairie.ademe.fr/ged/1955/guide-pratique-isoler-son-logement-du-bruit.pdf"),
            ("Quick-Step — How do I avoid humidity problems? (stratifié)", "https://www.quick-step.co.uk/en-gb/frequently-asked-questions/laminate/general/how-do-i-avoid-humidity-problems"),
            ("Tarkett — Vinyl floors in the kitchen and bathroom", "https://home.tarkett.co.uk/en_GB/node/vinyl-floors-in-the-kitchen-and-bathroom-14508"),
        ],
        "cta": "Vous changez les sols d'un appartement à Paris, avant d'emménager ou de vendre ? Nous conseillons, préparons le support et posons, sans intermédiaire.",
    },
    {
        "slug": "plan-de-travail-cuisine-quel-materiau-choisir",
        "title": "Plan de travail de cuisine : quel matériau choisir ?",
        "h1": "Plan de travail de cuisine : quel matériau choisir ?",
        "description": "Stratifié, bois massif, quartz, céramique, granit ou inox : le comparatif honnête des matériaux de plan de travail, usage par usage, avant de rénover votre cuisine.",
        "date": "2026-11-26",
        "read": 9,
        "image": "/img/service-renovation.jpg",
        "intro": """<p>Le plan de travail est la surface la plus sollicitée d'une cuisine : chaleur, eau, couteaux, taches. C'est aussi lui qui donne le ton de la pièce. Il n'existe pas de « meilleur » matériau dans l'absolu : il y a celui qui correspond à votre façon de cuisiner, à votre budget et au temps que vous êtes prêt à consacrer à l'entretien.</p>
<p>Voici les six familles que nous posons le plus souvent en rénovation, avec leurs vrais points forts et leurs limites. Nous ne donnons pas de prix au mètre linéaire : ils varient fortement selon l'épaisseur, la finition, les découpes (évier, plaque) et la pose. Le plus fiable reste un devis sur plan.</p>""",
        "verdict": """<ul>
<li><strong>Budget serré, cuisine de location ou de vente :</strong> le stratifié.</li>
<li><strong>Cuisine chaleureuse, prêt à entretenir :</strong> le bois massif.</li>
<li><strong>Grande cuisine familiale, peu d'entretien :</strong> le quartz (pierre reconstituée), avec des {{lien:Amazon dessous-de-plat|dessous-de-plat}}.</li>
<li><strong>Celui qui pose ses casseroles partout :</strong> la céramique / pierre frittée, en surveillant les chocs sur les chants.</li>
<li><strong>Aspect pierre naturelle unique :</strong> le granit.</li>
<li><strong>Usage intensif, esprit professionnel :</strong> l'inox.</li>
</ul>""",
        "options": [
            {
                "id": "stratifie",
                "name": "Stratifié",
                "best_for": "Petits budgets, cuisines de location, home staging avant vente",
                "watch": "Chaleur directe, eau sur les joints et découpes",
                "body": """<p>Le stratifié est un panneau de particules recouvert d'une feuille décorative résistante. Il imite le bois, la pierre ou le béton, et les rendus récents sont souvent convaincants. C'est la solution la plus économique et la plus rapide à poser.</p>
<p>Son point faible est l'âme du panneau : si l'eau s'infiltre par un chant ou une découpe mal protégée, le panneau peut gonfler. La qualité de la pose (joints silicone, chants scellés autour de l'évier) compte autant que le produit.</p>""",
                "pros": ["Le plus économique", "Très grand choix de décors", "Léger et rapide à poser", "Facile à remplacer"],
                "cons": ["Ne supporte pas une casserole brûlante posée directement", "Gonfle si l'eau pénètre par les chants", "Une rayure ou une brûlure ne se répare pas"],
            },
            {
                "id": "bois-massif",
                "name": "Bois massif",
                "best_for": "Cuisines chaleureuses, style naturel ou campagne chic",
                "watch": "Entretien régulier (huile), eau stagnante près de l'évier",
                "body": """<p>Chêne, hêtre, noyer… Le bois massif apporte une chaleur qu'aucune imitation n'égale tout à fait, et il vieillit bien. Ses marques d'usage se poncent : un plan bien entretenu peut être remis à neuf.</p>
<p>En contrepartie, il demande un entretien régulier ({{lien:Amazon huile plan de travail|huile pour plan de travail}} ou vernis selon la finition) et n'aime pas l'eau qui stagne. Près d'un évier, une découpe soignée et une protection des chants sont indispensables.</p>""",
                "pros": ["Matériau naturel et chaleureux", "Se ponce et se rénove", "Agréable au toucher"],
                "cons": ["Entretien régulier à prévoir", "Sensible à l'eau stagnante et aux taches", "Marque avec les chocs et la chaleur"],
            },
            {
                "id": "quartz",
                "name": "Quartz (pierre reconstituée)",
                "best_for": "Cuisines familiales, plans clairs uniformes, peu d'entretien",
                "watch": "Chaleur directe et chocs thermiques : dessous-de-plat obligatoires",
                "body": """<p>Le quartz de synthèse est un agglomérat de quartz naturel et de résine (c'est le principe de marques comme Silestone ou Caesarstone). Sa surface est très peu poreuse : elle résiste bien aux taches et se nettoie à l'eau savonneuse. Les teintes sont régulières, ce qui permet de beaux plans clairs.</p>
<p>Sa limite, rappelée par les fabricants eux-mêmes dans leurs guides d'entretien : la chaleur directe. Il faut poser poêles et plats sortant du four sur un {{lien:Amazon dessous-de-plat|dessous-de-plat}}, car un choc thermique peut marquer ou fissurer la surface. Les chants et les angles sont aussi les zones les plus fragiles aux chocs.</p>""",
                "pros": ["Très peu poreux : résiste bien aux taches", "Entretien simple au quotidien", "Teintes régulières, grand choix de coloris"],
                "cons": ["Ne pas poser de récipient brûlant directement", "Chants sensibles aux chocs", "Poids et pose par un professionnel"],
            },
            {
                "id": "ceramique",
                "name": "Céramique et pierre frittée",
                "best_for": "Cuisiniers intensifs, plans très fins, usage intérieur et extérieur",
                "watch": "Chocs sur les chants et angles, découpes délicates",
                "body": """<p>Les surfaces en céramique (grès cérame grand format) et en pierre frittée (type Dekton) sont fabriquées à très haute température à partir de minéraux. Résultat : une surface quasi non absorbante, très résistante aux rayures, aux taches et à la chaleur. Elles existent en épaisseurs fines, appréciées pour un look contemporain.</p>
<p>Leur faiblesse est l'impact : un objet lourd qui tombe sur un chant ou un angle peut l'écailler. La découpe et la pose demandent un savoir-faire spécifique ; c'est un poste à confier à un poseur habitué à ces matériaux.</p>""",
                "pros": ["Très résistante à la chaleur et aux rayures", "Quasi non absorbante", "Plans fins possibles, aussi en extérieur"],
                "cons": ["Chants et angles fragiles aux chocs", "Découpe et pose techniques", "Rendu parfois froid selon la finition"],
            },
            {
                "id": "granit",
                "name": "Granit et pierre naturelle",
                "best_for": "Aspect unique, cuisines de caractère",
                "watch": "Porosité variable selon la pierre : traitement à prévoir",
                "body": """<p>Chaque plaque de granit est unique. C'est une pierre dure, qui résiste bien à la chaleur et aux rayures. Sa porosité varie selon les variétés : certaines pierres doivent être traitées ({{lien:Amazon hydrofuge oléofuge pierre|hydrofuge / oléofuge}}) pour éviter que l'huile ou le vin ne marquent.</p>
<p>Les autres pierres naturelles (marbre notamment) sont plus sensibles aux acides et aux taches : superbes, mais à réserver à ceux qui acceptent la patine.</p>""",
                "pros": ["Pièce unique, aspect noble", "Bonne résistance à la chaleur et aux rayures", "Très durable"],
                "cons": ["Porosité selon la pierre : traitement à renouveler", "Très lourd", "Teinte non uniforme d'une plaque à l'autre"],
            },
            {
                "id": "inox",
                "name": "Inox",
                "best_for": "Usage intensif, esprit cuisine professionnelle",
                "watch": "Rayures et traces de doigts visibles",
                "body": """<p>L'inox est le matériau des cuisines professionnelles : hygiénique, insensible à la chaleur et à l'eau, il peut intégrer l'évier sans joint. Il se patine en se rayant ; certains aiment cet aspect, d'autres non.</p>""",
                "pros": ["Hygiénique, évier intégrable sans joint", "Insensible à la chaleur et à l'eau", "Très durable"],
                "cons": ["Se raye et garde les traces de doigts", "Rendu froid dans un intérieur classique", "Bruyant sans panneau support"],
            },
        ],
        "how_to_choose": """<ol>
<li><strong>Partez de votre usage.</strong> Vous posez vos casseroles en sortant du feu ? Évitez le stratifié et le quartz sans dessous-de-plat. Vous cuisinez peu ? Le stratifié ou le quartz suffisent largement.</li>
<li><strong>Pensez à l'entretien que vous êtes prêt à faire.</strong> Le bois et certaines pierres demandent un entretien régulier ; le quartz, la céramique et l'inox presque pas.</li>
<li><strong>Si vous vendez bientôt</strong>, un plan sobre et clair, bien posé, suffit à valoriser la cuisine : c'est souvent le meilleur rapport effet / coût en <a href="/home-staging-paris.html">home staging</a>.</li>
<li><strong>Demandez des échantillons</strong> et regardez-les à la lumière de votre cuisine, à côté des façades et de la crédence.</li>
<li><strong>Faites chiffrer sur plan</strong> : découpes, chants, épaisseur, crédence assortie et pose changent beaucoup le total.</li>
</ol>
<p>Votre cuisine est en copropriété et les travaux touchent aux évacuations ? Lisez aussi <a href="/journal/travaux-copropriete-faut-il-une-autorisation.html">travaux en copropriété : faut-il une autorisation ?</a></p>""",
        "faq": [
            ("Quel est le plan de travail le plus résistant ?",
             "<p>Pour la chaleur et les rayures, la céramique et la pierre frittée sont les plus résistantes, devant le granit. Leur point faible reste les chocs sur les chants. Le quartz résiste très bien aux taches mais pas à la chaleur directe.</p>"),
            ("Peut-on poser une casserole chaude sur un plan en quartz ?",
             "<p>Non. Les fabricants recommandent d'utiliser systématiquement un dessous-de-plat, car un choc thermique peut marquer ou fissurer la surface. Voir par exemple les conseils d'entretien de {{lien:Cosentino}}.</p>"),
            ("Quel plan de travail choisir pour vendre son appartement ?",
             "<p>Un plan sobre, clair et en bon état valorise la cuisine sans gros budget : un stratifié de qualité bien posé suffit souvent. L'important est l'impression d'ensemble (propreté, lumière, rangement) sur les photos et en visite.</p>"),
            ("Le bois massif est-il adapté autour de l'évier ?",
             "<p>Oui, à condition de soigner la découpe, de protéger les chants et d'entretenir régulièrement le bois (huile ou vernis selon la finition). L'eau stagnante est son ennemie.</p>"),
            ("Combien coûte un plan de travail posé ?",
             "<p>Cela dépend du matériau, de l'épaisseur, des découpes, des chants et de la pose. Nous préférons ne pas avancer de fourchette générique : envoyez-nous un plan ou des photos pour un devis précis.</p>"),
        ],
        "sources": [
            ("Cosentino — entretien et garanties Silestone / Dekton", "https://www.cosentino.com/fr-fr/"),
            ("Caesarstone — guide d'entretien (quartz, porcelaine)", "https://www.caesarstone.ca/wp-content/uploads/sites/5/2025/06/digital_FR_care_maintenance_manual.pdf"),
        ],
    },
]
