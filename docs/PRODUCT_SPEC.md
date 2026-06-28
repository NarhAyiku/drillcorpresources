# DrillCorp Resources — Product & Technical Specification

> Merged from the original **PRD** and **SRS**. Reconciled with the **as-built**
> implementation. The project was originally scoped for **Squarespace (no code)** but was
> built as a **custom Astro static site** so it can be code-managed and self-hosted on the
> user's own server. Sections describing Squarespace have been updated to reflect Astro.

- **Status:** Built & verified locally · not yet deployed
- **Repo path:** `/root/home/drillcorpresources`
- **Target domain:** `https://www.drillcorpresources.com`
- **Last updated:** 2026-06-28

---

## 1. Product Summary

DrillCorp Resources is a Ghanaian oil & gas consultancy, technical-partnership, and energy
solutions company serving Ghana and West Africa. The website positions DrillCorp as a
credible local partner for international oilfield service providers, supports the Voltaian
Basin opportunity, and presents downstream fuel-technology and mining fuel-management
solutions.

**Core message:** *Partnering with World-Class Oilfield Service Companies.*

**Primary goal:** a credible, premium, conversion-focused site that attracts international
service companies, drilling providers, fuel-marking & tank-gauging vendors, mining
companies, government stakeholders, operators, and downstream petroleum companies.

---

## 2. Audience

**Primary:** international service companies seeking a local partner in Ghana / West Africa.

**Secondary:** operators · drilling contractors · government & regulators · fuel marketers ·
mining companies · depot operators · technology providers · investors & strategic partners.

---

## 3. Brand & Visual Direction

| Token | Value |
|-------|-------|
| Black | `#111111` |
| Gold | `#C9A227` |
| White | `#FFFFFF` |
| Dark gray | `#1A1A1A` |
| Light gray | `#F5F5F5` |

- **Direction:** premium "dark luxury energy brand" — black + gold, strong drilling/energy
  imagery, clean white content sections, minimal and professional.
- **Type:** heavy condensed uppercase display (Oswald) for headings; clean sans (Inter) for
  body; bold, clear buttons.
- **Imagery (target):** onshore rigs, wireline trucks, mud-logging units, solids-control
  equipment, cementing trucks, tank farms, fuel depots, mining operations, control centres.
  **Avoid:** generic handshakes, low-quality barrel photos, overcrowded layouts, excessive
  animation.
- **As-built note:** hero & service visuals currently use polished **SVG/CSS stand-ins**
  (rig silhouette, Ghana outline, gradient panels). Real licensed/AI photography is a
  pending upgrade (see TODO).

---

## 4. Site Map & Page Requirements

Navigation (sticky, desktop): Home · About · Services · Voltaian Basin · Partnerships ·
Contact + right-side **Partner With Us** CTA. Mobile: hamburger with stacked links.

### 4.1 Home (`/`) — FR-001
Header nav · hero (headline, subheadline, CTA buttons) · value strip
(Local Expertise / Strategic Partnerships / Technical Excellence / Regional Focus) ·
about preview · 6-service overview grid · Voltaian Basin highlight ·
Why-Partner-With-DrillCorp · contact CTA · footer.

- Hero headline: **Partnering with World-Class Oilfield Service Companies**
- Subheadline: *Supporting Ghana's energy future through strategic partnerships, technical
  expertise, consultancy services, and local market knowledge.*

### 4.2 About (`/about/`) — FR-004
Company overview · mission · vision · local expertise · partnership model.

### 4.3 Services (`/services/`) — FR-005
Six services, each with summary + capability bullets:
Oil & Gas Consultancy · Drilling Services Partnerships · Fuel Marking & Authentication ·
Fuel Supply Chain Monitoring · Automatic Tank Gauging · Mining Fuel Management.
Bottom CTA: *Contact DrillCorp*.

### 4.4 Voltaian Basin (`/voltaian-basin/`) — FR-006
GNPC Explorco-led opportunity · Ghana's first modern onshore exploration well ·
priority partnership areas (Mud Logging · Wireline Logging · Conventional Coring ·
Solids Control · Cementing Services & Accessories) · CTA for international providers.

### 4.5 Partnerships (`/partnerships/`) — FR-007
Local representation · market intelligence · stakeholder engagement · local content support ·
logistics coordination · tender monitoring · ideal-partners list · CTA.

### 4.6 Contact (`/contact/`) — FR-008 / FR-009
Company details + contact form.

---

## 5. Functional Requirements (FR)

| ID | Requirement | As-built |
|----|-------------|----------|
| FR-001 | Home page with all sections | ✅ `src/pages/index.astro` |
| FR-002 | Site-wide navigation | ✅ `Header.astro` |
| FR-003 | Mobile hamburger nav | ✅ `Header.astro` (inline JS, aria) |
| FR-004 | About page | ✅ `about.astro` |
| FR-005 | Services page (6 services) | ✅ `services.astro` + `config/site.ts` |
| FR-006 | Voltaian Basin page | ✅ `voltaian-basin.astro` |
| FR-007 | Partnerships page | ✅ `partnerships.astro` |
| FR-008 | Contact page w/ details | ✅ `contact.astro` |
| FR-009 | Contact form (6 fields, 8 service options) | ✅ `ContactForm.astro` — delivery via Web3Forms **pending key** (mailto fallback live) |
| FR-010 | Footer on all pages | ✅ `Footer.astro` |
| FR-011 | CTA buttons throughout | ✅ `Button.astro` / `CTASection.astro` |
| FR-012 | Approved black-and-gold logo | ⚠️ Custom **SVG recreation** in `Logo.astro` — replace if an official asset exists |
| FR-013 | Published on www.drillcorpresources.com | ⛔ Not deployed yet |

**FR-009 contact form fields:** Name*, Company, Email*, Phone, Service of Interest, Message*.
**Service-of-interest options:** Oil & Gas Consultancy · Drilling Services Partnerships ·
Fuel Marking & Authentication · Fuel Supply Chain Monitoring · Automatic Tank Gauging ·
Mining Fuel Management · Voltaian Basin Opportunity · Strategic Partnership.

**Footer (FR-010):** logo · tagline *"Partnering with Global Expertise. Delivering Local
Value."* · quick links · services list · contact details · `© 2026 DrillCorp Resources.`

**Primary CTAs (FR-011):** Partner With Us · Contact Us · Explore the Opportunity ·
Schedule a Consultation · Request a Partnership Discussion.

---

## 6. Non-Functional Requirements (NFR)

| ID | Requirement | As-built |
|----|-------------|----------|
| NFR-001 | Responsive (desktop/tablet/mobile) | ✅ verified 390 / 1440 |
| NFR-002 | Performance, compressed images | ✅ static + SVG/CSS (real photos must be compressed) |
| NFR-003 | Accessibility (contrast, readable, visible links) | ◑ semantic HTML, focus states, aria, reduced-motion — **add skip-link + contrast audit** |
| NFR-004 | Maintainable without deep coding | ✅ all content in `src/config/site.ts` |
| NFR-005 | Premium professional appearance | ✅ |
| NFR-006 | SEO readiness (title, meta, headings, keywords) | ✅ per-page + JSON-LD + sitemap + robots |
| NFR-007 | SSL | ⛔ pending certbot at deploy |
| NFR-008 | Contact form deliverability to inbox | ⚠️ pending Web3Forms key |

### SEO keywords to weave in
Oil and gas consultancy Ghana · Drilling services Ghana · Voltaian Basin · GNPC Explorco ·
Mud logging Ghana · Wireline logging Ghana · Solids control Ghana · Cementing services Ghana ·
Fuel marking West Africa · Automatic tank gauging Ghana · Mining fuel management ·
Local content support Ghana · Energy partnerships West Africa.

---

## 7. Contact Details (source of truth)

- **Company:** DrillCorp Resources
- **Location:** Accra, Ghana
- **Phone:** +233 550 888 888
- **General email:** drillcorp.resources@drillcorpresources.com
- **Partnerships email:** partnerships@drillcorpresources.com
- **Website:** www.drillcorpresources.com

> All of the above live in `src/config/site.ts`. Edit there to update site-wide.

---

## 8. Technical Architecture (as-built — supersedes original Squarespace plan)

- **Framework:** Astro v5 (static output), TypeScript.
- **Styling:** plain CSS with design tokens (`src/styles/global.css`); component-scoped
  styles. No CSS framework (deliberate, to avoid template look).
- **No backend / DB / auth** (brochure site). Contact form via Web3Forms (3rd-party,
  no server) with `mailto:` fallback.
- **SEO:** `@astrojs/sitemap`, per-page meta + OG/Twitter, canonical URLs, Organization
  JSON-LD, `robots.txt`, SVG favicon + OG image.
- **Hosting (planned):** static `dist/` served by **nginx** on the user's box
  (IPv4 `72.62.179.186`), TLS via **certbot**. DNS A records `@` + `www` → box (registrar
  = Squarespace/Google Domains; user-managed).
- **Build:** `npm run build` → `dist/`. Dev: `npm run dev`. Preview: `npm run preview`.

---

## 9. Constraints & Assumptions

- DrillCorp owns `drillcorpresources.com` (registered; DNS user-controlled). ✅ confirmed
- Google Workspace email active (assumed).
- Content-based site, not an application. ✅
- Easy for owner to update — copy centralized in one config file. ✅

---

## 10. Out of Scope (v1)

Online payments · customer login portal · live chat · CRM integration · blog automation ·
multilingual pages · custom web-application development.

## 11. Future Enhancements

Downloadable company profile & capability statement · Voltaian Basin partnership brief ·
fuel-marking & mining-fuel briefs · dedicated per-service pages · blog/news · partner login ·
case studies · project updates.
