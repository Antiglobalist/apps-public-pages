# App Web Pages Hub

This repository hosts public GitHub Pages content for multiple mobile apps.

## Games

All games in one list, a page for each game, one privacy policy, in Russian and English.

- List: `apps/index.html`, `apps/index-en.html`
- Game: `apps/<slug>/index.html`, `apps/<slug>/index-en.html`, pictures in `apps/<slug>/assets/`
- Policy: `apps/privacy.html`, `apps/privacy-en.html`, texts in `tools/privacy-*.html`
- Styles: `apps/games.css`, font Nunito (OFL) in `apps/fonts/`
- Moved: `apps/glowmoss/` only redirects to `apps/lampimoss/`, edited by hand

These pages and their part of `sitemap.xml` are generated. Edit `tools/games.json`, then run:

```bash
python3 -I tools/build_games.py
```

When a game is released, set `play` or `rustore` to `true`: "Coming soon" turns into an install link.

## Candy Crush

### Page Files
- `apps/candy-crush/index.html` - RU landing page (`Candy Crush - Сочный матч`)
- `apps/candy-crush/privacy.html` - RU privacy policy
- `apps/candy-crush/index-en.html` - EN landing page (`Candy Crush - Juicy`)
- `apps/candy-crush/privacy-en.html` - EN privacy policy

### Public URLs
- RU landing: https://antiglobalist.github.io/apps-public-pages/apps/candy-crush/
- RU privacy: https://antiglobalist.github.io/apps-public-pages/apps/candy-crush/privacy.html
- EN landing: https://antiglobalist.github.io/apps-public-pages/apps/candy-crush/index-en.html
- EN privacy: https://antiglobalist.github.io/apps-public-pages/apps/candy-crush/privacy-en.html

### Styles and Assets
- `apps/candy-crush/styles.css`
- `apps/candy-crush/assets/icon_store.png`
- `apps/candy-crush/assets/feature_graph.png`

### Pre-Publish Checklist
- Replace placeholder RuStore URL in `apps/candy-crush/index.html`

## Developer Profile Page

### Page Files
- `about-dev/index.html` - EN profile landing page
- `about-dev/ru/index.html` - RU profile landing page
- `about-dev/styles.css` - Styles for the profile page
- `about-dev/assets/profile-placeholder.svg` - Fallback avatar image
- `about-dev/assets/profile.jpg` - Optional custom photo (add this file to replace fallback)

### Public URLs
- [Antik Apps in English](https://antiglobalist.github.io/apps-public-pages/about-dev/)
- [Antik Apps на русском](https://antiglobalist.github.io/apps-public-pages/about-dev/ru/)

## Honey Store — Пасека «Золотая Сота»

Static website for organic honey sales with product catalog, order forms, and delivery info.

### Page Files
- `honey/index.html` - Main page (hero, benefits, products, reviews)
- `honey/catalog.html` - Product catalog with prices and FAQ
- `honey/about.html` - About the apiary
- `honey/order.html` - Order page (WhatsApp/Telegram + Formspree form)
- `honey/delivery.html` - Delivery and payment info
- `honey/privacy.html` - Privacy policy
- `honey/404.html` - Custom 404 page

### Public URLs
- Main: https://antiglobalist.github.io/apps-public-pages/honey/
- Catalog: https://antiglobalist.github.io/apps-public-pages/honey/catalog.html
- About: https://antiglobalist.github.io/apps-public-pages/honey/about.html
- Order: https://antiglobalist.github.io/apps-public-pages/honey/order.html
- Delivery: https://antiglobalist.github.io/apps-public-pages/honey/delivery.html

### Styles and Assets
- `honey/css/style.css`
- `honey/js/main.js`
- `honey/images/` - Product and apiary photos (Pexels)

### Pre-Publish Checklist
- Replace `YOUR_FORM_ID` in `honey/order.html` with real Formspree form ID
- Replace placeholder phone `+7 999 123-45-67` and Telegram `@zolotayasota` with real contacts
- Replace `order@zolotayasota.ru` with real email
- Add Yandex.Metrika and GA4 tracking codes to all pages
