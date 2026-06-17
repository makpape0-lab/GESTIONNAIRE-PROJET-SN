#!/usr/bin/env python3
"""Generates the multi-page GKS site (index, agence, services, realisations,
references, contact) from shared nav/footer/head templates plus per-page
content blocks. Run once from the gks-site/ directory: python3 build.py
"""
import os

PAGES = {
    "index":        ("index.html",        "Accueil"),
    "agence":       ("agence.html",       "Agence"),
    "services":     ("services.html",     "Services"),
    "realisations": ("realisations.html", "Réalisations"),
    "references":   ("references.html",   "Références"),
    "contact":      ("contact.html",      "Contact"),
}

NAV_ITEMS = ["agence", "services", "realisations", "references", "contact"]


def nav_html(active_key):
    links = []
    for key in NAV_ITEMS:
        href, label = PAGES[key][0], PAGES[key][1]
        cls = ' class="active"' if key == active_key else ""
        links.append(f'    <li><a href="{href}"{cls}>{label}</a></li>')
    links_html = "\n".join(links)
    return f"""<nav>
  <a href="index.html" class="nav-logo">
    <div class="nav-logo-icon">GKS</div>
    <span class="nav-brand">G.I.E <span>Khelcom</span></span>
  </a>
  <ul class="nav-links">
{links_html}
  </ul>
  <a href="contact.html" class="nav-cta">Nous contacter</a>
</nav>"""


FOOTER = """<footer class="site-footer">
  <div class="footer-bar">
    <div class="footer-bar-logo">GKS</div>
    <p>© 2026 G.I.E Khelcom Services — Marketing opérationnel · Stratégie commerciale · Force de vente · Dakar, Sénégal</p>
  </div>
</footer>"""


def head_html(title, description):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | GKS — G.I.E Khelcom Services</title>
<meta name="description" content="{description}">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<link rel="stylesheet" href="assets/css/style.css">
</head>"""


def page(active_key, title, description, body):
    return f"""{head_html(title, description)}
<body>

{nav_html(active_key)}

{body}

{FOOTER}

<script src="assets/js/main.js"></script>
</body>
</html>
"""


def write(active_key, body, description):
    href, label = PAGES[active_key]
    title = "Accueil" if active_key == "index" else label
    html = page(active_key, title, description, body)
    with open(href, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {href} ({len(html)} chars)")


# ---------------------------------------------------------------------------
# PAGE BODIES
# ---------------------------------------------------------------------------

INDEX_BODY = """<!-- HERO -->
<section class="hero" id="hero">
  <div class="hero-bg-circles">
    <div class="hero-circle"></div>
    <div class="hero-circle"></div>
    <div class="hero-circle"></div>
  </div>
  <div class="hero-content animate visible">
    <div class="hero-eyebrow"><i class="fas fa-chart-line"></i>Marketing &amp; Stratégie — Dakar, Sénégal</div>
    <h1 class="hero-title"><span class="gks">GKS</span></h1>
    <p class="hero-subtitle-brand">G . I . E &nbsp; K h e l c o m &nbsp; S e r v i c e s</p>
    <p class="hero-tagline">Votre partenaire de <strong>marketing opérationnel</strong>, stratégie commerciale et force de vente — pour faire grandir votre marque sur le terrain.</p>
    <div class="hero-actions">
      <a href="services.html" class="btn-primary"><i class="fas fa-bolt"></i>Découvrir nos services</a>
      <a href="contact.html" class="btn-secondary"><i class="fas fa-paper-plane"></i>Parlons de votre projet</a>
    </div>
    <div class="hero-stats">
      <div class="hero-stat"><div class="hero-stat-num">4+</div><div class="hero-stat-label">Marques partenaires</div></div>
      <div class="hero-stat"><div class="hero-stat-num">360°</div><div class="hero-stat-label">Approche intégrée</div></div>
      <div class="hero-stat"><div class="hero-stat-num">+10</div><div class="hero-stat-label">Ans d'expérience</div></div>
      <div class="hero-stat"><div class="hero-stat-num">100%</div><div class="hero-stat-label">Engagement terrain</div></div>
    </div>
  </div>
  <div class="scroll-indicator"><i class="fas fa-chevron-down"></i>Découvrir</div>
</section>

<!-- OBJECTIFS -->
<section class="objectifs" id="objectifs">
  <div class="container">
    <div class="section-label">Nos Objectifs</div>
    <h2 class="section-title">Trois engagements qui guident<br>chacune de nos actions</h2>
    <div class="objectifs-grid">
      <div class="obj-card animate">
        <div class="obj-num">01</div>
        <div class="obj-icon"><i class="fas fa-chart-line"></i></div>
        <h3>Piloter votre business</h3>
        <p>Vous permettre de piloter votre activité sur une base certifiée, avec des données fiables et mesurables pour orienter chaque décision.</p>
      </div>
      <div class="obj-card animate">
        <div class="obj-num">02</div>
        <div class="obj-icon"><i class="fas fa-bullseye"></i></div>
        <h3>Répondre au marché</h3>
        <p>Vous permettre de répondre aux exigences du marché grâce à une stratégie parfaitement adaptée à votre secteur et à vos cibles.</p>
      </div>
      <div class="obj-card animate">
        <div class="obj-num">03</div>
        <div class="obj-icon"><i class="fas fa-check-circle"></i></div>
        <h3>Garantir votre satisfaction</h3>
        <p>Garantir votre satisfaction sur la base de services réalisés avec rigueur, exigence et un souci constant de la perfection.</p>
      </div>
    </div>
  </div>
</section>

<!-- POURQUOI -->
<section class="pourquoi" id="pourquoi">
  <div class="container">
    <div class="section-label">Pourquoi GKS</div>
    <h2 class="section-title">6 raisons de nous<br>choisir</h2>
    <div class="pourquoi-grid animate">
      <div class="why-card green-border">
        <div class="why-icon">🛡️</div>
        <h4>Fiabilité</h4>
        <p>Une base de travail certifiée pour piloter votre activité en toute confiance.</p>
      </div>
      <div class="why-card red-border">
        <div class="why-icon">💡</div>
        <h4>Créativité</h4>
        <p>Un générateur d'idées constant pour dynamiser votre image de marque.</p>
      </div>
      <div class="why-card gold-border">
        <div class="why-icon">🤝</div>
        <h4>Accompagnement</h4>
        <p>Un suivi constant et bénéfique à chaque étape de votre projet.</p>
      </div>
      <div class="why-card navy-border">
        <div class="why-icon">📍</div>
        <h4>Couverture Terrain</h4>
        <p>Une présence active partout où votre marque a besoin d'être vue.</p>
      </div>
      <div class="why-card light-border">
        <div class="why-icon">📊</div>
        <h4>Approche Data</h4>
        <p>Des études de marché rigoureuses pour fonder chaque décision stratégique.</p>
      </div>
      <div class="why-card purple-border">
        <div class="why-icon">⭐</div>
        <h4>Excellence</h4>
        <p>Des services réalisés avec exigence, jusqu'à la perfection.</p>
      </div>
    </div>
  </div>
</section>

<!-- QUOTE -->
<div class="quote-slide">
  <blockquote>« Notre vocation est de fournir à l'ensemble de nos clients un travail de qualité, et un accompagnement constant et très bénéfique — en restant fidèles à la logique du couple <strong>marque / entreprise</strong>. »</blockquote>
  <div class="quote-author">— L'équipe GKS</div>
</div>

<!-- CTA BANNER -->
<section class="cta-banner">
  <div class="container">
    <h2>Envie d'en savoir plus sur notre agence ?</h2>
    <p>Découvrez qui nous sommes, notre équipe et les marques qui nous font déjà confiance sur le marché sénégalais.</p>
    <a href="agence.html" class="btn-light"><i class="fas fa-arrow-right"></i>Découvrir l'agence</a>
  </div>
</section>"""

AGENCE_BODY = """<!-- PAGE HEADER -->
<section class="page-header">
  <div class="page-header-circle"></div>
  <div class="container">
    <div class="section-label">Notre Agence</div>
    <h1 class="page-header-title">Une agence marketing au<br>service de votre croissance</h1>
    <p class="page-header-desc">Marketing opérationnel, stratégie commerciale et achat médias — découvrez l'agence derrière les campagnes terrain de GKS.</p>
  </div>
</section>

<!-- AGENCE -->
<section class="agence" id="agence">
  <div class="container">
    <div class="agence-grid animate visible">
      <div class="agence-text">
        <p>GKS est une agence marketing dont le domaine d'activité stratégique couvre le marketing opérationnel, le conseil en stratégie commerciale et l'achat médias. Notre vocation est de fournir à l'ensemble de nos clients un travail de qualité, ainsi qu'un accompagnement constant à chaque étape de leur développement.</p>
        <p>Nous proposons les meilleures démarches pour atteindre vos cibles et les pousser à consolider une relation de confiance durable, tout en restant fidèles à la logique du couple marque/entreprise.</p>
        <div class="agence-quote">
          <p>« À travers les réseaux sociaux et nos dispositifs terrain, nous amplifions vos projets et donnons à votre marque la visibilité qu'elle mérite. »</p>
        </div>
      </div>
      <div class="agence-image-wrap">
        <img src="assets/img/photo-equipe-terrain-a.jpg" alt="Équipe GKS en action" class="agence-img">
        <div class="agence-img-badge"><i class="fas fa-users" style="margin-right:8px"></i>Équipe GKS mobilisée</div>
      </div>
    </div>
  </div>
</section>

<!-- MISSION -->
<section class="mission" id="mission">
  <div class="container">
    <div class="section-label">Mission &amp; Vision</div>
    <h2 class="section-title">Notre vision à<br>long terme</h2>
    <div class="mission-grid animate">
      <div class="mission-vision-box">
        <i class="fas fa-rocket"></i>
        <h3>Devenir un partenaire de référence</h3>
        <p>Pour la croissance des entreprises au Sénégal et dans toute la sous-région ouest-africaine.</p>
      </div>
      <div class="mission-items">
        <div class="mission-item">
          <div class="mission-item-icon green"><i class="fas fa-fire"></i></div>
          <div>
            <h4>Booster votre activité</h4>
            <p>Aider les entreprises à booster leurs activités pour mieux atteindre leurs objectifs commerciaux et stratégiques.</p>
          </div>
        </div>
        <div class="mission-item">
          <div class="mission-item-icon red"><i class="fas fa-trophy"></i></div>
          <div>
            <h4>Devenir leader sur votre marché</h4>
            <p>Vous positionner en tant que leader dans votre propre cercle concurrentiel et développer des avantages décisifs et durables.</p>
          </div>
        </div>
        <div class="mission-item">
          <div class="mission-item-icon gold"><i class="fas fa-pie-chart"></i></div>
          <div>
            <h4>Accroître votre part de marché</h4>
            <p>Vous aider à revaloriser votre entreprise, renforcer votre image de marque et accroître durablement votre part de marché.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- EQUIPE -->
<section class="equipe" id="equipe">
  <div class="container">
    <div class="section-label">Notre Équipe</div>
    <h2 class="section-title">Des talents qualifiés au<br>service de votre croissance</h2>
    <div class="equipe-grid animate">
      <div class="equipe-card">
        <div class="equipe-icon-circle c1"><i class="fas fa-star"></i></div>
        <h3>Équipes hautement qualifiées</h3>
        <p>Des profils sélectionnés avec rigueur pour leur expertise terrain et leur professionnalisme.</p>
      </div>
      <div class="equipe-card">
        <div class="equipe-icon-circle c2"><i class="fas fa-history"></i></div>
        <h3>Plusieurs années d'expérience</h3>
        <p>Des commerciaux totalisant de nombreuses années d'expérience dans l'animation commerciale.</p>
      </div>
      <div class="equipe-card">
        <div class="equipe-icon-circle c3"><i class="fas fa-shield-alt"></i></div>
        <h3>Équipe chevronnée</h3>
        <p>Une équipe aguerrie, capable de s'adapter à tous les contextes et tous les secteurs d'activité.</p>
      </div>
    </div>
  </div>
</section>"""

SERVICES_BODY = """<!-- PAGE HEADER -->
<section class="page-header">
  <div class="page-header-circle"></div>
  <div class="container">
    <div class="section-label">Nos Services</div>
    <h1 class="page-header-title">Une offre complète, pensée<br>pour chaque étape</h1>
    <p class="page-header-desc">De la stratégie à l'exécution terrain — nous couvrons l'intégralité de votre cycle commercial.</p>
  </div>
</section>

<!-- SERVICES -->
<section class="services" id="services">
  <div class="container">
    <div class="services-grid animate visible">
      <div class="svc-card dark">
        <div class="svc-icon-wrap"><i class="fas fa-bolt"></i></div>
        <h3>Marketing Opérationnel</h3>
        <p>Déploiement terrain de votre stratégie marketing mix, pensée spécialement pour vous.</p>
        <ul class="svc-steps">
          <li>Application sur le terrain de vos choix stratégiques</li>
          <li>Techniques de communication ciblées</li>
          <li>Stimulation des ventes et dynamisation de l'image</li>
          <li>Génération d'idées et innovation marketing</li>
        </ul>
      </div>
      <div class="svc-card green">
        <div class="svc-icon-wrap"><i class="fas fa-balance-scale"></i></div>
        <h3>Stratégie Commerciale</h3>
        <p>Méthode rigoureuse en trois temps pour atteindre vos objectifs commerciaux.</p>
        <ul class="svc-steps">
          <li>Diagnostic SWOT complet de votre environnement</li>
          <li>Élaboration d'une stratégie sur-mesure validée</li>
          <li>Déploiement terrain avec suivi des indicateurs</li>
        </ul>
      </div>
      <div class="svc-card light">
        <div class="svc-icon-wrap"><i class="fas fa-search"></i></div>
        <h3>Études de Marché</h3>
        <p>Études menées avec une technique mercatique adaptée à vos enjeux.</p>
        <ul class="svc-steps">
          <li>Enquêtes qualitatives et quantitatives</li>
          <li>Réunions Focus Groupes</li>
          <li>Études d'image et de notoriété</li>
          <li>Stratégie court, moyen et long terme</li>
        </ul>
      </div>
      <div class="svc-card red">
        <div class="svc-icon-wrap"><i class="fas fa-users-cog"></i></div>
        <h3>Force de Vente</h3>
        <p>Animation et gestion d'une équipe commerciale qualifiée pour représenter votre marque.</p>
        <ul class="svc-steps">
          <li>Équipe spécialiste en distribution multi-produit</li>
          <li>Formation et encadrement professionnel</li>
          <li>Présence sur tous les points de vente</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- CTA BANNER -->
<section class="cta-banner">
  <div class="container">
    <h2>Un projet en tête ?</h2>
    <p>Dites-nous où vous voulez emmener votre marque — nous nous occupons du reste, de la stratégie au terrain.</p>
    <a href="contact.html" class="btn-light"><i class="fas fa-paper-plane"></i>Parlons de votre projet</a>
  </div>
</section>"""

REALISATIONS_BODY = """<!-- PAGE HEADER -->
<section class="page-header">
  <div class="page-header-circle"></div>
  <div class="container">
    <div class="section-label">Nos Réalisations</div>
    <h1 class="page-header-title">Nos campagnes terrain<br>en images</h1>
    <p class="page-header-desc">Des activations menées avec rigueur pour le compte de marques majeures du marché sénégalais.</p>
  </div>
</section>

<!-- REALISATIONS -->
<section class="realisations" id="realisations">
  <div class="container">
    <div class="real-grid animate visible">
      <div class="real-card">
        <img src="assets/img/photo-activation-terrain-b.jpg" alt="Campagne The Flecha">
        <div class="real-overlay">
          <div class="real-tag"><i class="fas fa-map-marker-alt"></i> Terrain</div>
          <h4>The Flecha — Mobilisation</h4>
          <p>Briefing &amp; animation commerciale terrain</p>
        </div>
      </div>
      <div class="real-card">
        <img src="assets/img/photo-equipe-terrain-a.jpg" alt="Campagne Senico">
        <div class="real-overlay">
          <div class="real-tag"><i class="fas fa-star"></i> Activation</div>
          <h4>Senico — Caravane CAN</h4>
          <p>Animation et visibilité marque</p>
        </div>
      </div>
      <div class="real-card">
        <img src="assets/img/photo-enquete-terrain-c.jpg" alt="Briefing terrain Senepub">
        <div class="real-overlay">
          <div class="real-tag"><i class="fas fa-users"></i> Équipe</div>
          <h4>Briefing Terrain</h4>
          <p>Coordination avant activation — Dakar</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- CHIFFRES -->
<section class="chiffres">
  <div class="container">
    <div class="section-label" style="color:rgba(255,255,255,0.7)">GKS en chiffres</div>
    <h2 class="section-title">Une expertise qui parle<br>de résultats concrets</h2>
    <div class="chiffres-grid animate">
      <div class="chiffre-item">
        <div class="chiffre-num">4<span>+</span></div>
        <div class="chiffre-label">Marques Partenaires</div>
        <div class="chiffre-sub">Kadi, Senico, Dano, The Flecha</div>
      </div>
      <div class="chiffre-item">
        <div class="chiffre-num"><span>100</span>%</div>
        <div class="chiffre-label">Engagement Terrain</div>
        <div class="chiffre-sub">Présence active sur chaque point de vente</div>
      </div>
      <div class="chiffre-item">
        <div class="chiffre-num">360<span>°</span></div>
        <div class="chiffre-label">Approche Intégrée</div>
        <div class="chiffre-sub">Stratégie, étude, exécution et suivi</div>
      </div>
      <div class="chiffre-item">
        <div class="chiffre-num"><span>+</span>10</div>
        <div class="chiffre-label">Années Cumulées</div>
        <div class="chiffre-sub">Au sein de notre équipe commerciale</div>
      </div>
    </div>
  </div>
</section>"""

REFERENCES_BODY = """<!-- PAGE HEADER -->
<section class="page-header">
  <div class="page-header-circle"></div>
  <div class="container">
    <div class="section-label">Nos Références</div>
    <h1 class="page-header-title">Des marques qui nous<br>font confiance</h1>
    <p class="page-header-desc">Nous avons le privilège d'accompagner des marques fortes sur le marché sénégalais, dans des secteurs variés.</p>
  </div>
</section>

<!-- REFERENCES -->
<section class="references" id="references">
  <div class="container">
    <div class="references-grid animate visible">
      <div class="ref-card">
        <div class="ref-img-wrap">
          <img src="assets/img/photo-equipe-terrain-a.jpg" alt="Kadi">
          <div class="ref-img-overlay"></div>
        </div>
        <div class="ref-body">
          <div class="ref-brand">KADI</div>
          <div class="ref-type"><i class="fas fa-circle"></i>Activation produit &amp; dégustation</div>
        </div>
      </div>
      <div class="ref-card">
        <div class="ref-img-wrap">
          <img src="assets/img/photo-activation-terrain-b.jpg" alt="The Flecha">
          <div class="ref-img-overlay"></div>
        </div>
        <div class="ref-body">
          <div class="ref-brand">THE FLECHA</div>
          <div class="ref-type"><i class="fas fa-circle"></i>Animation commerciale terrain</div>
        </div>
      </div>
      <div class="ref-card">
        <div class="ref-img-wrap">
          <img src="assets/img/photo-enquete-terrain-c.jpg" alt="Senepub">
          <div class="ref-img-overlay"></div>
        </div>
        <div class="ref-body">
          <div class="ref-brand">SENEPUB</div>
          <div class="ref-type"><i class="fas fa-circle"></i>Enquête terrain &amp; force de vente</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- QUOTE -->
<div class="quote-slide">
  <blockquote>« Notre vocation est de fournir à l'ensemble de nos clients un travail de qualité, et un accompagnement constant et très bénéfique — en restant fidèles à la logique du couple <strong>marque / entreprise</strong>. »</blockquote>
  <div class="quote-author">— L'équipe GKS</div>
</div>"""

CONTACT_BODY = """<!-- CONTACT -->
<section class="contact" id="contact" style="padding-top:172px">
  <div class="contact-inner">
    <div class="section-label" style="justify-content:center">Contact</div>
    <h1 class="contact-title">Prêts à <span class="highlight">booster</span><br>votre activité ?</h1>
    <p class="contact-desc">Parlons de votre projet et construisons ensemble la stratégie qui fera grandir votre marque sur le marché sénégalais.</p>
    <div class="contact-cards">
      <div class="contact-card">
        <i class="fas fa-phone"></i>
        <strong>+221 XX XXX XX XX</strong>
        <span>Appelez-nous</span>
      </div>
      <div class="contact-card">
        <i class="fas fa-envelope"></i>
        <strong>contact@gks-services.com</strong>
        <span>Écrivez-nous</span>
      </div>
      <div class="contact-card">
        <i class="fas fa-map-marker-alt"></i>
        <strong>Dakar, Sénégal</strong>
        <span>Notre siège</span>
      </div>
    </div>
    <a href="mailto:contact@gks-services.com" class="btn-primary" style="margin:0 auto"><i class="fas fa-paper-plane"></i>Démarrer votre projet</a>
  </div>
</section>"""

# ---------------------------------------------------------------------------
# WRITE
# ---------------------------------------------------------------------------

write("index", INDEX_BODY,
      "GKS — G.I.E Khelcom Services : agence de marketing opérationnel, stratégie commerciale et force de vente à Dakar, Sénégal.")
write("agence", AGENCE_BODY,
      "Découvrez GKS, agence de marketing opérationnel et de conseil en stratégie commerciale à Dakar : notre mission, notre vision et notre équipe.")
write("services", SERVICES_BODY,
      "Marketing opérationnel, stratégie commerciale, études de marché et force de vente : découvrez l'offre complète de l'agence GKS.")
write("realisations", REALISATIONS_BODY,
      "Découvrez en images les campagnes terrain et activations menées par GKS pour des marques majeures du marché sénégalais.")
write("references", REFERENCES_BODY,
      "Kadi, The Flecha, Senepub... découvrez les marques qui font confiance à GKS pour leurs campagnes terrain au Sénégal.")
write("contact", CONTACT_BODY,
      "Contactez l'agence GKS à Dakar pour parler de votre projet marketing, stratégie commerciale ou force de vente.")

print("Done.")
