# DrillCorp Resources — TODO & Backlog

Status legend: ✅ done · ◑ partial · ⛔ not started · ⚠️ needs user input

> Reframed from the original 13-phase Squarespace checklist to reflect the **custom Astro
> build**. The original content/structure phases are largely **complete** — focus is now on
> polish, deployment, and content assets.

---

## ✅ Phase A — Build (COMPLETE)

- [x] Astro project scaffolded (TS, sitemap, plain-CSS tokens)
- [x] Brand colors + typography (Oswald/Inter) wired as tokens
- [x] Logo (SVG), Header (sticky + mobile menu), Footer, BaseLayout
- [x] Reusable components: Button, ServiceCard, Feature, Icon, SectionHeading, PageBanner, CTASection, HeroVisual
- [x] All 6 pages built with PRD/SRS copy
- [x] Contact form (6 fields, 8 service options) + mailto fallback
- [x] SEO: per-page meta, OG/Twitter, canonical, JSON-LD, sitemap, robots, favicon, OG image
- [x] Responsive verified (390 / 1440); build green

---

## ✅ Phase B — Fixes & Polish (COMPLETE)

- [x] **B1 Accessibility**: skip-to-content link; contrast fix — `--gold-deep` darker gold
      for small text on light backgrounds (eyebrows/asterisk), bright gold kept on dark
- [x] **B2 Social/favicons**: raster 1200×630 PNG OG image; `favicon-32.png` + `apple-touch-icon.png`
- [x] **B3 Pages**: real `privacy.astro` + `terms.astro` + custom `404.astro`; footer links fixed
- [x] **B4 Performance**: fonts now load non-render-blocking (preload + async swap + noscript)

---

## ✅ Phase C — Make it better (COMPLETE — done via 7 parallel agents)

- [x] **Real photography** — 9 brand-safe photos now on home (pumpjack), about (tank farm),
      services (gas plant, night rig, fuel pump, tanker, storage tanks, mining truck),
      Voltaian (Lake Volta). ⚠️ **PLACEHOLDER stock from Wikimedia Commons** — see
      `public/images/CREDITS.md`. **Replace with licensed or owned photography before final
      launch** and verify each license/attribution.
- [x] **Logo refined** — cleaner derrick-in-D mark (still swap if an official asset exists)
- [x] **Hero polish** — accurate Ghana map outline + Voltaian pin; reduced-motion-safe ambient glow
- [x] **Credibility content** — About page now has Registered Business Activities + values
- [x] **Page depth** — Services "How We Work" + FAQ; Voltaian timeline/geology/why-it-matters;
      Partnerships process + engagement models + FAQ; Home "Sectors We Serve" strip
- [x] **SEO+** — BreadcrumbList + WebSite + Service JSON-LD; robots/author meta; sitemap freq/priority
- [x] **Analytics** — Plausible component gated on `PUBLIC_ANALYTICS_DOMAIN` (set env to enable)

### Phase C — remaining (needs you)
- [ ] ⚠️ Replace placeholder stock photos with licensed/owned photography (`public/images/`)
- [ ] ⚠️ Provide official logo asset if one exists
- [ ] Set `PUBLIC_ANALYTICS_DOMAIN` in `.env` to turn analytics on

---

## 📨 Phase D — Contact form delivery

- [ ] ⚠️ Get a free **Web3Forms** access key (web3forms.com) targeting
      `drillcorp.resources@drillcorpresources.com`
- [ ] Put it in `.env` as `PUBLIC_WEB3FORMS_KEY=...`, rebuild
- [ ] Send a test submission; confirm it lands in the inbox (NFR-008)

---

## 🚀 Phase E — Deployment (go live)

- [ ] `npm run build`
- [ ] Create nginx vhost `drillcorpresources.com` → `root /root/home/drillcorpresources/dist`
- [ ] (Optional first) temp preview vhost `drillcorp.ikieguy.online` to click through live
- [ ] ⚠️ **User adds DNS**: `@` + `www` A records → `72.62.179.186` (Squarespace/Google dashboard)
- [ ] `certbot --nginx -d drillcorpresources.com -d www.drillcorpresources.com` (SSL, NFR-007)
- [ ] Verify: `https://www.drillcorpresources.com` 200 + valid cert; apex→www redirect
- [ ] Lighthouse pass (LCP < 2.5s)
- [ ] Decide: own git repo / GitHub remote (currently a subfolder of the `/root/home` workspace)

---

## 📄 Phase F — Post-launch collateral (future)

- [ ] PDF company profile · capability statement
- [ ] Voltaian Basin partnership brief · fuel-marking brief · mining fuel-management brief
- [ ] Add downloadable company profile to the site
- [ ] Begin outreach to service companies
