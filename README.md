# DrillCorp Resources — Website

Premium corporate website for **DrillCorp Resources**, a Ghanaian oil & gas consultancy
partnering with world-class oilfield service companies across Ghana and West Africa.

Built with **Astro** (static, no runtime JS framework) — black & gold "dark luxury energy
brand" direction, fully responsive, SEO-ready.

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
