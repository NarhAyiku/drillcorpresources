<div align="center">

<img src=".github/readme/badge.webp" alt="DrillCorp Resources logo" width="96">

# DrillCorp Resources

**Partnering with world-class oilfield service companies.**

[**drillcorpresources.com**](https://www.drillcorpresources.com) &nbsp;·&nbsp; [Services](https://www.drillcorpresources.com/services/) &nbsp;·&nbsp; [Partner with DrillCorp](https://www.drillcorpresources.com/partnerships/)

<br>

<img src=".github/readme/hero.webp" alt="DrillCorp Resources home page with an oil rig at sunset" width="100%">

</div>

## End-to-end energy solutions

<img src=".github/readme/services.webp" alt="Six energy services, from drilling partnerships to fuel monitoring" width="100%">

DrillCorp helps international oilfield companies work in Ghana and West Africa, from drilling partnerships to fuel monitoring.

## Everything partners need on the ground

<img src=".github/readme/partners.webp" alt="What DrillCorp offers its partners" width="100%">

Companies new to Ghana can see what DrillCorp handles for them.

## Sharp on every screen

<img src=".github/readme/phones.webp" alt="DrillCorp Resources on a phone" width="100%">

**Built with** Astro.

<br>

<details>
<summary><b>Under the hood</b> (for developers)</summary>

<br>

Built with **Astro** as a static site, with no runtime JavaScript framework.

## Pages

| Route | Page |
|-------|------|
| `/` | Home — hero, value strip, about preview, services, Voltaian Basin, why partner |
| `/about/` | About — overview, mission, vision, partnership model |
| `/services/` | Services — 6 detailed service sections |
| `/voltaian-basin/` | Voltaian Basin opportunity (GNPC Explorco) |
| `/partnerships/` | Partnership support & ideal partners |
| `/contact/` | Contact details + enquiry form |

## Develop

```bash
npm install
npm run dev        # http://localhost:4321
npm run build      # static output to ./dist
npm run preview    # preview the production build
```

## Contact form

Uses **Web3Forms** (no backend). Copy `.env.example` → `.env`, add `PUBLIC_WEB3FORMS_KEY`,
rebuild. Without a key the form gracefully falls back to a `mailto:` link. See
`.env.example` for the one-time setup.

## Content

All brand, contact, navigation, and service content lives in
[`src/config/site.ts`](src/config/site.ts) — edit there to update copy site-wide.

## Images

The hero currently uses a polished SVG/CSS rig composition as a stand-in. To use real
photography, drop optimized images into `src/assets/` and swap the background in
`src/components/HeroVisual.astro` / service media blocks.

## Deploy

Static `dist/` served via nginx on the production box; domain `drillcorpresources.com`
with certbot SSL. See the project plan for the full go-live checklist.

</details>
