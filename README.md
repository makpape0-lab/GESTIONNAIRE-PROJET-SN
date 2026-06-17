# GKS — G.I.E Khelcom Services — Site multi-pages

Architecture multi-pages pour GitHub Pages, reconstruite à partir du fichier
`NOUVEAU GKS – G.I.E Khelcom Services.html` d'origine (une seule page, ~2,7 Mo,
images en base64 inline).

## Structure

```
.
├── index.html          Accueil (hero, objectifs, pourquoi GKS, citation, CTA)
├── agence.html          Notre agence, mission & vision, équipe
├── services.html         Nos services
├── realisations.html      Réalisations terrain + chiffres clés
├── references.html        Nos références clients + citation
├── contact.html          Contact
└── assets/
    ├── css/style.css     Feuille de style commune à toutes les pages
    ├── js/main.js        Animations au scroll (IntersectionObserver)
    └── img/               3 photos terrain partagées (jpg), extraites des
                            base64 du fichier d'origine et dédupliquées
```

Chaque section du fichier d'origine a été conservée à l'identique (textes,
icônes Font Awesome, classes CSS) — seule l'organisation a changé :

- une feuille de style et un script JS uniques, chargés par chaque page au
  lieu d'être répétés/inline ;
- les 3 photos (auparavant encodées en base64 et dupliquées 7 fois dans le
  fichier, soit l'essentiel des 2,7 Mo) extraites une seule fois dans
  `assets/img/` ;
- une bannière `.page-header` ajoutée en haut de chaque sous-page pour
  remplacer le grand hero (qui reste exclusif à l'accueil) ;
- la barre de navigation met en surbrillance la page active (classe
  `.active`) et les boutons « Découvrir nos services » / « Nous contacter »
  pointent vers les vraies pages au lieu d'ancres `#section`.

## Déploiement sur GitHub Pages

1. Crée un dépôt GitHub (ou utilise un dépôt existant) et pousse le contenu
   de ce dossier à sa racine.
2. Dans le dépôt : **Settings → Pages → Source**, sélectionne la branche
   `main` et le dossier `/ (root)`.
3. Le site est publié sur `https://<utilisateur>.github.io/<depot>/`.

Aucune étape de build n'est nécessaire : tout est du HTML/CSS/JS statique,
les chemins (`assets/css/style.css`, `agence.html`, etc.) sont relatifs et
fonctionnent aussi bien à la racine d'un domaine que dans un sous-dossier de
projet GitHub Pages.

## Modifier le contenu

Chaque page est un fichier HTML autonome : pas de système de templates côté
serveur. Pour modifier la navigation ou le pied de page sur toutes les pages
à la fois, le plus simple est d'éditer `build.py` (qui a servi à générer les
6 pages depuis des blocs communs) puis de le ré-exécuter avec
`python3 build.py`.
