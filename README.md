# Northfield Supply Co. — Shopify build demo

A complete demo storefront for a fictional coffee gear brand, built on Shopify's **Horizon** theme. Northfield Supply Co. is made up; every product, photo and price here is sample data.

**Demo page:** `docs/index.html` (served by GitHub Pages from `/docs`)
**Demo by [Stan Felix](https://stanleyfelix.com)**

## What's inside

| Folder | What it is |
| --- | --- |
| `theme/sections/` | Four custom Online Store 2.0 sections: `nf-hero` (Journal hero), `nf-collection-panels`, `nf-featured-product` (Featured kettle), `nf-brew-guide` |
| `theme/snippets/nf-free-shipping-bar.liquid` | Free-shipping progress bar, rendered inside the featured product section |
| `theme/assets/` | `nf-free-shipping-bar.js` (Ajax Cart API + Horizon cart events), `nf-featured-product.css`, `nf-journal.css` |
| `theme/templates/index.json` | Excerpt of the home template showing the section order and settings |
| `theme/config/` | Excerpts of `settings_data.json` (palette, fonts, buttons) and the footer credit block |
| `theme/DESIGN.md` | The "Field journal" design contract: colors, type, spacing, components |
| `catalog/` | 20-product, 43-variant CSV in Shopify's product import format, the 33 product images, and `build_catalog.py` that generates both |
| `standalone-preview/` | A single-file HTML preview of the featured product section, no store needed |
| `docs/` | The demo page and screenshots |

## Highlights

- **Ajax add-to-cart without a page reload.** The featured section posts to `/cart/add.js`, then fires Horizon's `CartLinesUpdateEvent` from `@shopify/events`, so the theme's cart drawer and cart count update on their own.
- **Free-shipping bar** that reads the live cart total from `/cart.js` and fills toward a threshold set in the theme editor.
- **Merchant-editable everything.** Every section has a schema with blocks and presets, so headings, images, colors and products are changed in the theme editor, not in code.
- **Real catalog data.** Products carry Shopify Standard Product Taxonomy categories, barcodes, cost per item, SEO and Google Shopping fields, and unit pricing for coffee.
- **Smart collections** by product type: Kettles, Brewers, Grinders, Accessories, Drinkware, Coffee.

## Installing into a Horizon theme

1. Duplicate your Horizon theme (Online Store > Themes > … > Duplicate) and work on the copy.
2. Copy `theme/sections/*`, `theme/snippets/*` and `theme/assets/*` into the theme (Edit code, or `shopify theme push` with the Shopify CLI).
3. In the theme editor, add **Journal hero**, **Collection panels**, **Featured kettle** and **Brew guide** to the home page. `theme/templates/index.json` shows the order used in the demo.
4. Apply the palette and fonts from `theme/config/settings_data.excerpt.json` under Theme settings.

Notes:
- Horizon already ships `sections/featured-product.liquid`, which is why everything here is prefixed `nf-`.
- Section and preset names must be 25 characters or fewer, or the theme refuses to save.
- The footer credit is a text block in Horizon's `footer-utilities` section. That section allows 3 blocks by default and no text block, so `{"type": "text"}` was added to its schema `blocks` and `max_blocks` was raised to 4. The block itself is in `theme/config/footer-credit.json`.

## Importing the catalog

1. Upload the images in `catalog/images/` under **Content > Files** in Shopify admin.
2. Copy any one file's URL and keep the part up to and including `/files/`.
3. Rebuild the CSV with that base so the `Image Src` column points at your files:
   ```
   pip install cairosvg
   python3 catalog/build_catalog.py https://cdn.shopify.com/s/files/…/files/
   ```
4. Import `catalog/northfield-products.csv` under **Products > Import**.
5. Create smart collections by product type (Kettles, Brewers, Grinders, Accessories, Drinkware, Coffee).

## Credits

Designed and built by [Stan Felix](https://stanleyfelix.com) ([@sferawebnyc](https://github.com/sferawebnyc)). Built on Shopify Horizon. Product names, images and copy are fictional.
