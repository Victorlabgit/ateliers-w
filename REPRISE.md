# Ateliers W — fichier de reprise

À lire en premier par toute nouvelle conversation. Mis à jour le 30/11/2026.
Ce dépôt est PUBLIC : ne jamais écrire ici de nom de personne, d'adresse ou d'e-mail personnels, de mot de passe, de jeton ou de clé.
Ce fichier est volontairement à la racine (pas dans docs/, qui est publié tel quel sur ateliers-w.com).

## Objectif
Site vitrine + contenu SEO d'une entreprise d'artisans à Paris (rénovation, home staging, design intérieur, photos immobilières).
But n° 1 : demandes de devis (/contact.html). Ensuite : inscrits à la newsletter, quelques liens affiliés discrets.

## État actuel (30/11/2026)
- Site statique GitHub Pages (branche main, dossier docs/), généré par `python3 build.py` (puis supprimer `__pycache__`).
- Fichiers : build.py (gabarit, LEGAL, LINKS, AMAZON_TAG, NEWSLETTER_ACTION, SOCIAL), content.py (GUIDES), blog.py (POSTS), services.py (4 pages services Paris), docs/js/main.js (écrit à la main), social/ (visuels).
- Contenu : 3 guides (plan de travail, revêtement de sol, finition peinture), 4 articles du Journal, 4 pages services.
- Search Console vérifiée, sitemap envoyé le 27/11 ; Google n'avait encore rien indexé au 27/11.
- Bing Webmaster Tools : FAIT. ateliers-w.com importé depuis Search Console le 27/11 (constaté le 30/11), dans le compte Microsoft du propriétaire qui contient aussi les sites des autres marques (toujours vérifier le site sélectionné). Sitemap importé : 17 URL découvertes au 27/11 (le sitemap actuel en compte 21). Une entrée fautive « sitemap.xmlsitemap.xml » (erreur, 0 URL) a aussi été importée : à supprimer dans Bing (et dans Search Console si elle y figure).
- Newsletter « La lettre de l'atelier » prête sur Brevo, 1 seul abonné (adresse de test).
- Amazon Partenaires actif, 8 clics / 0 commande sur 30 jours (28/11).

## Décisions prises
- Aucun nom de personne affiché (site, réseaux, e-mails) ; on parle au nom de la marque (« nous », « l'atelier »).
- Newsletter MENSUELLE (1er jeudi du mois), compte Brevo dédié, double opt-in.
- Réseaux : plus de « post du jour » par marque (tâche désactivée le 28/11). Posts préparés chaque semaine par « Réseaux sociaux — production hebdo » ; à partir du 07/12/2026, Facebook + Instagram publiés par le robot API Meta (dépôt mon-qg) ; LinkedIn via le navigateur intégré.
- Buffer abandonné.

## Règles à respecter
- Jamais de prix, chiffres, avis, témoignages, tests ou projets inventés ; sources officielles uniquement (service-public, ANIL, ADEME, France Rénov', Légifrance, fabricants).
- Liens sortants uniquement via LINKS + `{{lien:Clé|texte}}` ; affiliés avec rel="sponsored nofollow noopener" et mention visible.
- Ne jamais supprimer docs/CNAME ni docs/googlebe370e82df618218.html ; garder le script Umami et les attributs data-umami-event.
- Le navigateur intégré contient aussi les comptes d'autres marques (The Tool Sommelier, My Pharma IA, jefaismesheures) : toujours vérifier le compte actif.
- Ne jamais saisir de mot de passe ou de code, ni accepter des conditions à la place du propriétaire.

## Comptes et identifiants utiles (sans secrets)
- Domaine ateliers-w.com (DNS chez IONOS) ; e-mail contact@ateliers-w.com redirigé vers le Gmail de la marque contactateliersw@gmail.com.
- Mentions légales : voir LEGAL dans build.py (EI, nom commercial « W. »).
- Umami : site 90b2eca8-3694-41f1-ac79-abb402a58dac ; événements devis-click, affiliate-click, outbound-click, service-click, newsletter-submit, newsletter-confirmed.
- Brevo : compte dédié Ateliers W (login contact@ateliers-w.com, offre gratuite), à utiliser dans le navigateur intégré. NE PAS utiliser le connecteur Brevo (branché sur un autre compte). Liste #3 « Ateliers W — La lettre de l'atelier », modèles #1 (confirmation) et #2 (bienvenue). Après confirmation : redirection vers /?newsletter=confirmee.
- Amazon Partenaires : ID atelierswfr-21 (compte provisoire, revue après 3 ventes) ; infos fiscales terminées le 28/11.
- Awin : compte éditeur Ateliers W 3169228 (ne JAMAIS utiliser 3169293, c'est My Pharma IA). Candidatures en attente depuis le 28/11 : ManoMano FR (17547), Reuter FR (24721), Andlight FR (37310), Trotec FR (62319). Absents d'Awin France : Maisons du Monde, Leroy Merlin, Castorama, Made in Design, La Redoute.
- Réseaux : Instagram @les_ateliersw, page Facebook 61596660734709, page LinkedIn 147035299.
- Comptes rendus des tâches : dossier Google Drive « Ateliers W — journal des tâches » (1DCXJZwdQEBlPt1fH4_hEmtMzfaNEXFu-).

## Tâches programmées (nom → rôle)
Allégées le 30/11/2026 pour économiser les tokens (62 → 22 passages/semaine) : un seul créneau par jour, consigne « lire le texte des pages, capture seulement si nécessaire ».
- « Ateliers W — article du blog » (11 h 26) → un article du Journal par jour, publié + indexation demandée.
- « Ateliers W — nouveau guide (3x/semaine) » (dim/mer/ven, 19 h 34) → un guide comparatif.
- « Ateliers W — réponses aux commentaires » (20 h 16) → lit d'abord les notifications et s'arrête s'il n'y a rien ; sinon réponses et signalements.
- « Ateliers W — affiliations » (lundi et jeudi 21 h 28) → suivi Awin 3169228 + Amazon, ajout des liens approuvés ; se désactive seule quand tout est tranché.
- « Ateliers W — newsletter « La lettre de l'atelier » » (jeudi 8 h 52, seulement le 1er jeudi du mois) → crée et programme l'envoi à 10 h (prochain : jeudi 3/12).
- « Ateliers W — rapport du lundi » (13 h 38 / 17 h 38) → rapport hebdo dans Drive.
- Toutes ces tâches sont liées à l'ordinateur : leur modèle ne peut être changé que depuis une conversation Claude ouverte sur cet ordinateur (toutes sur Opus pour l'instant).
- Désactivées : « Ateliers W — récap du soir » (remplacée par « Récap du soir — toutes marques », 22 h 31) et « Ateliers W — post du jour ».
- Partagées avec les autres marques : « Réseaux sociaux — production hebdo » (dim/lun), « Réseaux sociaux — contrôle quotidien » (21 h 13), « Synchro Mon QG » (7 h 46).
- Les tâches qui utilisent le navigateur intégré exigent que l'ordinateur soit allumé avec l'app Claude ouverte.

## Reste à faire
1. FAIT le 08/12 : entrée fautive « sitemap.xmlsitemap.xml » supprimée dans Search Console (Bing la retire à la prochaine synchro).
2. Prospection des pros (agences, marchands de biens, promoteurs) — EN COURS (01/12) : modèles et règles dans PROSPECTION.md (racine), tableau Drive « Ateliers W — prospection » (5 agences vérifiées), mention RGPD ajoutée sur /confidentialite.html. Expéditeur : « Ateliers W <contact@ateliers-w.com> » depuis le Gmail de la marque (« Envoyer en tant que » via smtp.gmail.com:587 avec mot de passe d'application, validé et testé le 01/12 ; SPF IONOS = include:spf.forwardemail.net include:_spf.google.com). Google annonce la fin de « Envoyer en tant que » pour les adresses tierces en janvier 2027 : à revoir à ce moment-là. Tâche « Ateliers W — prospection (envoi automatique) » (en semaine 10 h 12) : trouve 5 à 10 prospects/jour, envoie (10/jour puis 20, puis 30 max), relance à J+5 et J+12 ouvrés, prévient le propriétaire seulement en cas de réponse ou de blocage.
   - Attention : le 01/12, activer la validation en deux étapes a déconnecté tous les comptes Google du navigateur intégré ; contactateliersw est maintenant en u/0 (les tâches doivent toujours repérer le bon compte par le titre de l'onglet).
3. Houzz (profil GRATUIT, ne pas payer Houzz Pro) : profil https://www.houzz.fr/pro/ateliers-w/ateliersw (compte contactateliersw@gmail.com). Corrigé le 01/12 : nom « Ateliers W », site https://ateliers-w.com (était ateliersw.com sans tiret), Instagram/Facebook/LinkedIn, description (rénovation, home staging, design, photos). Adresse masquée. Reste à faire par le propriétaire : photos du diaporama (0/6, l'ajout de fichiers ne marche pas dans le navigateur intégré : depuis l'appli Houzz ou un navigateur normal) et avis de vrais anciens clients (« Collectez des avis », au moins 3).
4. Fiche Google Business Profile (zone desservie Paris, adresse masquée), puis avis Google d'anciens clients.
5. Annuaires : PagesJaunes (même nom, site et e-mail partout).
6. FAIT (22/12/2026) : photos Wix rapatriées dans docs/img/projets/.
7. Plus tard : Maisons du Monde, Leroy Merlin, etc. sur d'autres réseaux (Effiliation, CJ, Kwanko, Affilae).
8. Un jour : double authentification Awin ; photo et description détaillée du profil Awin.

## Problèmes connus
- Awin n'est pas connecté dans le navigateur intégré : le suivi ne lit que les e-mails. Le propriétaire doit s'y connecter (compte 3169228).
- Adresses incohérentes : siège légal (Nièvre), adresse des e-mails Brevo (Faubourg Saint-Honoré, Paris 8e) et adresse du compte Awin différentes ; à harmoniser avant Google Business Profile.
- Code NAF de l'EI (5911A) incohérent avec l'activité de rénovation : à faire vérifier.
- Le compte rendu Drive « 2026-11-29 08:31 — Article du blog » s'ouvre vide.
- Newsletter : aucun vrai abonné pour l'instant.

## Refonte du 22/12/2026
- Site entièrement redessiné (build.py : `tete`, `tete_image`, `compare`, `colonne`, `avec_sommaire`, `pellicule` ; docs/css/style.css et docs/js/main.js réécrits). Structures de données inchangées : POSTS, GUIDES, SERVICES, TRAVAUX.
- Police Radio Canada Big hébergée dans docs/fonts/ (plus de Google Fonts). Couleurs : #222521, #ecede9, #0f5162.
- Nouvelles pages : /realisations.html, /professionnels.html. Images des services : dictionnaire VISUELS de build.py (SERVICES["image"] ne sert plus qu'au partage).
- Newsletter masquée : NEWSLETTER_ACTION vide ; l'adresse du formulaire est gardée dans NEWSLETTER_FORMULAIRE.
- Formulaire de devis : choix « service » et « objectif », champ caché « estimation » rempli par le simulateur (?service=, ?objectif=, ?estimation=).
- Toute image de projet doit dire si c'est une photo, une vue 3D ou un visuel de projet.
