# Northfield Supply Co: design contract

## Brand overview
Northfield sells pour-over coffee gear (kettles, brewers, grinders, drinkware, beans) to home brewers who care about the ritual of a good morning cup. It should feel outdoorsy, capable and calm, like a well-kept field journal: practical, warm, a little rugged.

## Design thesis
A field journal for coffee: deep forest green pages, orange for the one thing to do next, and product shown like specimens on a table.

## Colors
| Name | Value | Token / setting | Role |
| --- | --- | --- | --- |
| Forest | #1f3d2b | color_palette.color1, hero background, panels | Dominant brand surface, footer, selected states |
| Ember | #e0592a | palette_primary_button_background, badges | Accent: primary buttons, sale badges, step figures. Punctuation only |
| Ink | #14110f | color_palette.foreground | Body text on light |
| Paper | #ffffff | color_palette.background | Main page surface |
| Moss wash | #e9ede6 | brew guide background | Secondary light surface |
| Mist | #e3e6e2 | color_palette.color2 | Borders, dividers |
| Panel accents | #2a2c2b, #3f6a80, #c47f5e | collection panel blocks | One colored panel per category |

White text on Forest and on Ember passes 4.5:1 at button size; never put Ember text on Forest.

## Typography
- Display: Archivo 700 (`archivo_n7`), fallback Helvetica Neue, Arial, sans-serif. Tight tracking (-0.02 to -0.035em), line-height 0.92 to 1.05, `text-wrap: balance`. Hero 52 to 136px, section heads 32 to 56px.
- Body: Inter 400 at 16px, line-height 1.55, measure under 70 characters. Subheading Inter 600.
- Figures (brew guide measures) use the display face in Ember.

## Spacing and composition
- Page max width 1400px, gutters clamp(20px, 4vw, 56px).
- Section padding clamp(56px, 8vw, 112px) top and bottom.
- Radius: buttons 6px, cards and panels 8 to 12px, variant pills fully round.
- No drop shadows; depth comes from color fields and a soft radial light wash on green.
- Layouts are asymmetric: hero headline spans 60% with copy aligned to its baseline; panel grid leads with a double-height first panel.

## Components
- Primary button: Ember fill, white text, 6px radius, 52px tall.
- Secondary button: 1px outline in current text color, transparent fill.
- Product card: Horizon card, 8px radius, product art on its own tinted square.
- Collection panel: full-color block, title top-left in display face, item count, product art bleeding off the bottom-right corner.
- Brew step: big Ember figure, Forest title, ruled 2-column grid.
- Header: white, text wordmark. Announcement bar: Forest with white text.
- Footer: Moss wash (#e9ede6) background, Ink text.
- Inputs: 1px Mist border, 4px radius.

## Dos and don'ts
- Do lead each page with one big idea and one Ember action.
- Do keep product art on its tinted square; never crop the product.
- Don't use Ember for large surfaces other than one panel.
- Don't add eyebrow labels, badges or decorative shapes.
- Don't use beige or cream page backgrounds.

## Motion philosophy
Quiet and physical: images ease 3 to 4px or scale 3% on hover over 0.5 to 0.6s with a soft out-curve. Nothing moves on load. All motion is off under prefers-reduced-motion.
