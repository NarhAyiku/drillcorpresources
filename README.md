<img src=".github/readme/hero.webp" alt="DrillCorp Resources home page with an oil rig at sunset" width="100%">

<h1 align="center">DrillCorp Resources</h1>

<p align="center"><b>Your trusted local partner in Ghana's energy sector.</b><br>
<a href="https://www.drillcorpresources.com">drillcorpresources.com</a></p>

<table>
<tr>
<td align="center" width="33%"><h3>104,000 km²</h3>Voltaian Basin exploration footprint</td>
<td align="center" width="33%"><h3>1st</h3>modern onshore exploration well in Ghana</td>
<td align="center" width="33%"><h3>6</h3>service and technology focus areas</td>
</tr>
</table>

## What DrillCorp does

DrillCorp Resources connects international oilfield service companies with projects in Ghana and West Africa, and handles what they need on the ground.

<img src=".github/readme/services.webp" alt="DrillCorp's six energy services" width="100%">

| | |
|:--|:--|
| **Oil & gas consultancy** | **Drilling services partnerships** |
| **Fuel marking & authentication** | **Fuel supply chain monitoring** |
| **Automatic tank gauging** | **Mining fuel management** |

## For partners new to Ghana

<img src=".github/readme/partners.webp" alt="What DrillCorp offers its partners" width="100%">

<img src=".github/readme/phone.webp" alt="DrillCorp Resources on a phone" width="220" align="left">

### Sharp on every screen

Black and gold, fast to load, and easy to read on a phone at the wellsite.

**[Partner with DrillCorp →](https://www.drillcorpresources.com/partnerships/)**

<br clear="left">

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
