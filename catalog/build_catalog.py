import csv, os, sys, zipfile, cairosvg

OUT = '/mnt/project-files/northfield-catalog/'
IMG = OUT + 'images/'
os.makedirs(IMG, exist_ok=True)
BASE = sys.argv[1] if len(sys.argv) > 1 else 'REPLACE_WITH_FILES_BASE_URL/'

INK = '#2a2c2b'
FIN = {'Matte black': ('#1d1f1e', '#3d403e'), 'Brushed steel': ('#b9bfbd', '#e6eae8'), 'Sage': ('#8fa58c', '#bccdb8'),
       'Copper': ('#b8734a', '#e0a47c'), 'Chalk': ('#ece8df', '#ffffff'), 'Charcoal': ('#3b3d3c', '#5c5f5d'),
       'Clay': ('#c47f5e', '#e3a98d'), 'Ocean': ('#3f6a80', '#6c97ab'), 'Forest': ('#1f3d2b', '#3d6149')}
BG = {'Kettles': '#e9ede6', 'Brewers': '#efe9e1', 'Grinders': '#e6e8ec', 'Accessories': '#ecebe6', 'Drinkware': '#e8eeec', 'Coffee': '#efe6dc'}

def shadow(w=150): return f'<ellipse cx="200" cy="338" rx="{w}" ry="14" fill="rgba(0,0,0,.14)"/>'
def kettle(c, h): return shadow() + f'''<rect x="70" y="300" width="260" height="26" rx="10" fill="{INK}"/><rect x="180" y="306" width="40" height="6" rx="3" fill="#e0592a"/>
<path d="M110 300 L120 150 Q122 120 150 118 L250 118 Q278 120 280 150 L290 300 Z" fill="{c}"/><path d="M135 290 L143 160 Q145 138 165 136 L175 136 L166 290 Z" fill="{h}" opacity=".55"/>
<path d="M118 200 C60 200 40 150 20 105 L34 98 C56 140 74 178 118 178" fill="{c}"/><path d="M280 160 C345 160 350 260 285 268" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>
<rect x="150" y="100" width="100" height="22" rx="8" fill="{c}"/><circle cx="200" cy="92" r="12" fill="{INK}"/>'''
def stovetop(c, h): return shadow(120) + f'''<path d="M120 325 L130 190 Q135 160 200 158 Q265 160 270 190 L280 325 Z" fill="{c}"/><path d="M140 318 L148 196 Q152 176 170 172 L160 318Z" fill="{h}" opacity=".6"/>
<path d="M128 250 C80 250 55 190 35 130 L48 124 C70 180 90 228 128 228" fill="{c}"/><path d="M270 200 C330 205 330 290 272 300" fill="none" stroke="#7a5a3a" stroke-width="16" stroke-linecap="round"/>
<ellipse cx="200" cy="158" rx="55" ry="10" fill="{h}"/><circle cx="200" cy="146" r="10" fill="#7a5a3a"/>'''
def dripper(c, h): return shadow(110) + f'''<rect x="110" y="300" width="180" height="26" rx="6" fill="{c}"/><path d="M95 130 L305 130 L245 300 L155 300 Z" fill="{c}"/>
<path d="M115 140 L150 140 L175 290 L162 290 Z" fill="{h}" opacity=".6"/><path d="M305 160 C350 160 350 230 290 230" fill="none" stroke="{c}" stroke-width="18"/>
<ellipse cx="200" cy="130" rx="105" ry="14" fill="{h}"/><ellipse cx="200" cy="132" rx="88" ry="9" fill="rgba(0,0,0,.18)"/>'''
def carafe(): return shadow(100) + '''<path d="M150 110 L250 110 L248 150 Q300 210 290 280 Q285 330 200 330 Q115 330 110 280 Q100 210 152 150 Z" fill="rgba(255,255,255,.55)" stroke="#9fb3b5" stroke-width="4"/>
<path d="M116 260 Q110 320 200 322 Q290 320 284 260 Z" fill="#6b4a33"/><rect x="146" y="148" width="108" height="20" rx="6" fill="#c19a6b"/><path d="M140 125 L130 112" stroke="#9fb3b5" stroke-width="6"/>
<path d="M135 190 Q130 250 140 290" stroke="#fff" stroke-width="8" fill="none" opacity=".7" stroke-linecap="round"/>'''
def pourset(): return f'<g transform="translate(-70 30) scale(.85)">{carafe()}</g><g transform="translate(120 70) scale(.75)">{dripper(*FIN["Chalk"])}</g>'
def press(c, h): return shadow(110) + f'''<rect x="135" y="120" width="130" height="200" rx="10" fill="rgba(255,255,255,.5)" stroke="#9fb3b5" stroke-width="4"/>
<rect x="138" y="200" width="124" height="117" rx="6" fill="#5a3d2a"/><path d="M130 110 L270 110 L270 320 L130 320" fill="none" stroke="{c}" stroke-width="12"/>
<rect x="120" y="96" width="160" height="22" rx="8" fill="{c}"/><rect x="194" y="60" width="12" height="40" fill="{INK}"/><circle cx="200" cy="56" r="14" fill="{INK}"/>
<path d="M270 150 C330 150 330 270 270 270" fill="none" stroke="{c}" stroke-width="18"/><rect x="128" y="318" width="144" height="14" rx="4" fill="{c}"/><rect x="148" y="130" width="10" height="170" rx="5" fill="{h}" opacity=".6"/>'''
def jar(): return shadow(100) + '''<rect x="125" y="110" width="150" height="220" rx="24" fill="rgba(255,255,255,.55)" stroke="#9fb3b5" stroke-width="4"/>
<rect x="129" y="170" width="142" height="156" rx="20" fill="#3c2618"/><rect x="170" y="120" width="60" height="190" rx="10" fill="#c9b79a" opacity=".85"/>
<rect x="118" y="88" width="164" height="30" rx="8" fill="#1f3d2b"/><rect x="140" y="125" width="10" height="160" rx="5" fill="#fff" opacity=".6"/>'''
def handgrinder(): return shadow(90) + f'''<rect x="150" y="150" width="100" height="180" rx="14" fill="#b9bfbd"/><rect x="162" y="160" width="14" height="160" rx="7" fill="#e6eae8"/>
<rect x="146" y="230" width="108" height="16" fill="#8a6a4a"/><rect x="144" y="132" width="112" height="24" rx="8" fill="{INK}"/><rect x="194" y="96" width="12" height="40" fill="{INK}"/>
<path d="M200 100 L300 70" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="304" cy="68" r="16" fill="#8a6a4a"/>'''
def burr(): return shadow(110) + f'''<path d="M150 70 L250 70 L235 150 L165 150 Z" fill="rgba(255,255,255,.6)" stroke="#9fb3b5" stroke-width="4"/><path d="M160 105 L240 105 L235 150 L165 150 Z" fill="#5a3d2a"/>
<rect x="120" y="150" width="160" height="180" rx="16" fill="{INK}"/><rect x="150" y="250" width="100" height="70" rx="8" fill="#3d403e"/><circle cx="200" cy="200" r="20" fill="#b9bfbd"/><circle cx="200" cy="200" r="6" fill="#e0592a"/>'''
def filters(): return shadow(120) + '''<rect x="100" y="150" width="200" height="180" rx="8" fill="#f4efe6" stroke="#d8cfbf" stroke-width="3"/><rect x="100" y="150" width="200" height="40" fill="#1f3d2b"/>
<path d="M140 230 L260 230 L235 300 L165 300 Z" fill="#fff" stroke="#d8cfbf" stroke-width="3"/><path d="M150 120 L250 120 L228 175 L172 175Z" fill="#fff" stroke="#d8cfbf" stroke-width="3"/>'''
def scale(): return shadow(150) + f'''<rect x="70" y="250" width="260" height="70" rx="16" fill="{INK}"/><rect x="85" y="240" width="230" height="20" rx="8" fill="#3d403e"/>
<rect x="150" y="275" width="100" height="30" rx="4" fill="#9fd1a8"/><circle cx="110" cy="290" r="8" fill="#b9bfbd"/><circle cx="290" cy="290" r="8" fill="#b9bfbd"/>'''
def thermo(): return shadow(60) + f'''<rect x="194" y="150" width="12" height="180" rx="6" fill="#b9bfbd"/><circle cx="200" cy="130" r="46" fill="#e6eae8" stroke="{INK}" stroke-width="8"/>
<path d="M200 130 L224 108" stroke="#e0592a" stroke-width="5" stroke-linecap="round"/><circle cx="200" cy="130" r="5" fill="{INK}"/><rect x="214" y="170" width="10" height="44" rx="4" fill="#3d403e"/>'''
def canister(c, h): return shadow(100) + f'''<rect x="130" y="140" width="140" height="190" rx="12" fill="{c}"/><rect x="146" y="150" width="16" height="170" rx="8" fill="{h}" opacity=".6"/>
<rect x="122" y="112" width="156" height="34" rx="10" fill="{c}"/><ellipse cx="200" cy="112" rx="40" ry="6" fill="{h}"/><rect x="188" y="96" width="24" height="16" rx="4" fill="{INK}"/>'''
def brush(): return shadow(120) + '''<rect x="80" y="210" width="190" height="30" rx="15" fill="#c19a6b"/><rect x="262" y="190" width="70" height="70" rx="8" fill="#3d403e"/>
<g stroke="#2a2c2b" stroke-width="3">''' + ''.join(f'<line x1="{x}" y1="196" x2="{x}" y2="168"/>' for x in range(268, 330, 7)) + '</g>'
def mug(c, h): return shadow(100) + f'''<path d="M130 160 L270 160 L262 320 Q260 332 248 332 L152 332 Q140 332 138 320 Z" fill="{c}"/><path d="M148 172 L162 172 L166 318 L154 318 Z" fill="{h}" opacity=".6"/>
<path d="M268 190 C330 190 330 280 262 285" fill="none" stroke="{c}" stroke-width="20"/><ellipse cx="200" cy="160" rx="70" ry="10" fill="#4a2f1f"/>'''
def glasses(): return shadow(140) + ''.join(f'''<g transform="translate({dx} 0)"><rect x="0" y="170" width="100" height="160" rx="18" fill="rgba(255,255,255,.55)" stroke="#9fb3b5" stroke-width="4"/>
<rect x="12" y="215" width="76" height="104" rx="12" fill="#6b4a33"/><rect x="14" y="200" width="76" height="20" rx="8" fill="#e8d9c4"/><rect x="16" y="180" width="8" height="130" rx="4" fill="#fff" opacity=".7"/></g>''' for dx in (85, 215))
def tumbler(c, h): return shadow(80) + f'''<path d="M150 120 L250 120 L238 330 L162 330 Z" fill="{c}"/><path d="M162 132 L176 132 L180 318 L170 318Z" fill="{h}" opacity=".55"/>
<rect x="142" y="94" width="116" height="32" rx="10" fill="{INK}"/><rect x="214" y="98" width="26" height="8" rx="4" fill="#3d403e"/>'''
def bag(c, label): return shadow(110) + f'''<path d="M120 120 L280 120 L295 330 L105 330 Z" fill="{c}"/><path d="M120 120 L130 95 L270 95 L280 120Z" fill="{c}" opacity=".85"/>
<rect x="145" y="180" width="110" height="110" rx="6" fill="#f4efe6"/><circle cx="200" cy="225" r="26" fill="{label}"/><rect x="165" y="262" width="70" height="8" rx="4" fill="{label}" opacity=".6"/>
<path d="M130 110 L270 110" stroke="rgba(0,0,0,.25)" stroke-width="4" stroke-dasharray="6 6"/>'''

def render(name, body, coll):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="1600" height="1600"><rect width="400" height="400" fill="{BG[coll]}"/>{body}</svg>'
    cairosvg.svg2png(bytestring=svg.encode(), write_to=IMG + name, output_width=1600, output_height=1600)
    return name

# Catalog: (handle, title, type, tags, desc, options[name], variants[(values, price, compare, sku, qty, grams, img_fn_or_None)], main_img_fn)
P = []
def add(handle, title, typ, tags, desc, opts, variants, main):
    P.append(dict(handle=handle, title=title, type=typ, tags=tags, desc=desc, opts=opts, variants=variants, main=main))

ks = []
for f in ('Matte black', 'Brushed steel', 'Sage'):
    for cap, pr, cmp in (('0.9 L', 129, 159), ('1.2 L', 149, 179)):
        ks.append(((f, cap), pr, cmp, 0 if (f == 'Sage' and cap == '1.2 L') else 24, 1300 if cap == '0.9 L' else 1500, lambda f=f: kettle(*FIN[f])))
add('field-kettle', 'The Field Kettle', 'Kettles', 'kettles, electric, bestseller, featured',
    '<p>Gooseneck pour, a 1 °C temperature hold and a matte steel body that lives on the counter. Boils in under four minutes and keeps your water at temperature for an hour.</p><ul><li>Precise flow spout for pour-over</li><li>Hold mode from 40 to 100 °C</li><li>360° base with a soft-touch dial</li></ul>',
    ['Finish', 'Capacity'], ks, lambda: kettle(*FIN['Matte black']))
add('stovetop-gooseneck', 'Stovetop Gooseneck Kettle', 'Kettles', 'kettles, stovetop, gas, induction',
    '<p>A no-plug gooseneck that works on gas, electric and induction. Built-in thermometer port and a walnut handle that stays cool.</p>',
    ['Finish'], [((f,), 64, None, 30, 900, lambda f=f: stovetop(*FIN[f])) for f in ('Brushed steel', 'Copper')], lambda: stovetop(*FIN['Brushed steel']))
add('ceramic-dripper', 'Ceramic Pour-Over Dripper', 'Brewers', 'brewers, pour-over, ceramic',
    '<p>Hand-glazed stoneware dripper with spiral ribs for an even draw. Fits #02 cone filters and brews one to two cups.</p>',
    ['Color'], [((c,), 32, None, 40, 450, lambda c=c: dripper(*FIN[c])) for c in ('Chalk', 'Charcoal', 'Sage')], lambda: dripper(*FIN['Chalk']))
add('glass-carafe', 'Glass Server Carafe, 600 ml', 'Brewers', 'brewers, glass, pour-over',
    '<p>Heat-resistant borosilicate server with a cork collar and a drip-free lip. Holds up to four cups.</p>',
    [], [((), 28, None, 35, 380, None)], carafe)
add('pour-over-set', 'Pour-Over Starter Set', 'Brewers', 'brewers, pour-over, gift, bundle, featured',
    '<p>Everything to start brewing better coffee: our ceramic dripper in Chalk, the 600 ml glass carafe and 100 #02 paper filters.</p>',
    [], [((), 58, 72, 20, 1000, None)], pourset)
add('french-press', 'Steel-Frame French Press, 1 L', 'Brewers', 'brewers, immersion, french press',
    '<p>A four-stage steel filter, a borosilicate beaker and a frame that protects it. Makes eight cups of full-bodied coffee.</p>',
    ['Finish'], [((f,), 48, None, 25, 850, lambda f=f: press(*FIN[f])) for f in ('Brushed steel', 'Matte black')], lambda: press(*FIN['Brushed steel']))
add('cold-brew-jar', 'Cold Brew Jar, 1.5 L', 'Brewers', 'brewers, cold brew, summer',
    '<p>Steep overnight in the fine-mesh filter and pour smooth cold brew straight from the fridge for a week.</p>',
    [], [((), 36, None, 30, 1100, None)], jar)
add('hand-grinder', 'Trail Hand Grinder', 'Grinders', 'grinders, manual, travel',
    '<p>Stainless conical burrs with 40 click settings, from espresso to cold brew. Grinds 20 g in under a minute and packs into a carry-on.</p>',
    [], [((), 79, None, 18, 600, None)], handgrinder)
add('burr-grinder', 'Counter Burr Grinder', 'Grinders', 'grinders, electric, featured',
    '<p>Flat 54 mm burrs, a stepless dial and a static-free cup. Quiet enough for early mornings.</p>',
    [], [((), 189, 219, 10, 3200, None)], burr)
add('paper-filters', 'Paper Cone Filters, 100 Pack', 'Accessories', 'accessories, filters, consumables',
    '<p>Unbleached, oxygen-whitened paper for a clean cup with no papery taste.</p>',
    ['Size'], [((s,), p, None, 200, 150, None) for s, p in (('#01', 8), ('#02', 9))], filters)
add('brew-scale', 'Brew Scale with Timer', 'Accessories', 'accessories, scale, featured',
    '<p>Weighs to 0.1 g with a built-in timer, auto-tare and a silicone mat. USB-C rechargeable.</p>',
    [], [((), 54, None, 30, 500, None)], scale)
add('clip-thermometer', 'Kettle Clip Thermometer', 'Accessories', 'accessories, stovetop',
    '<p>An analog dial that clips into any stovetop kettle and reads from 0 to 110 °C.</p>',
    [], [((), 16, None, 60, 60, None)], thermo)
add('bean-canister', 'Vacuum Bean Canister, 1 lb', 'Accessories', 'accessories, storage',
    '<p>A one-way valve releases CO2 and keeps air out, so whole beans stay fresh for weeks longer.</p>',
    ['Color'], [((c,), 34, None, 30, 400, lambda c=c: canister(*FIN[c])) for c in ('Brushed steel', 'Matte black', 'Sage')], lambda: canister(*FIN['Brushed steel']))
add('grinder-brush', 'Grinder Cleaning Brush', 'Accessories', 'accessories, cleaning',
    '<p>A beech handle with soft boar bristles for clearing burrs and chutes.</p>',
    [], [((), 12, None, 80, 40, None)], brush)
add('stoneware-mug', 'Stoneware Mug, 12 oz', 'Drinkware', 'drinkware, mugs, bestseller',
    '<p>Wheel-thrown stoneware with a thick wall that keeps coffee hot. Dishwasher and microwave safe.</p>',
    ['Color'], [((c,), 22, None, 50, 420, lambda c=c: mug(*FIN[c])) for c in ('Chalk', 'Charcoal', 'Clay', 'Ocean')], lambda: mug(*FIN['Chalk']))
add('double-wall-glasses', 'Double-Wall Glasses, Set of 2', 'Drinkware', 'drinkware, glass, gift',
    '<p>Insulated borosilicate glasses that keep drinks hot or cold with no condensation. 8 oz each.</p>',
    [], [((), 30, None, 40, 400, None)], glasses)
add('travel-tumbler', 'Travel Tumbler, 16 oz', 'Drinkware', 'drinkware, travel',
    '<p>Vacuum-insulated steel with a leakproof slide lid. Keeps coffee hot for six hours and fits standard cup holders.</p>',
    ['Color'], [((c,), 32, None, 45, 350, lambda c=c: tumbler(*FIN[c])) for c in ('Forest', 'Matte black', 'Brushed steel')], lambda: tumbler(*FIN['Forest']))
for handle, title, price, c, label, desc in (
    ('house-blend', 'House Blend Coffee, 12 oz', 18, '#1f3d2b', '#e0592a', '<p>Our everyday blend of Colombian and Brazilian beans. Notes of milk chocolate, toasted almond and caramel. Medium roast.</p>'),
    ('ethiopia-guji', 'Ethiopia Guji Single Origin, 12 oz', 22, '#e0592a', '#1f3d2b', '<p>A washed heirloom coffee from Guji with notes of bergamot, peach and black tea. Light roast, perfect for pour-over.</p>'),
    ('decaf-blend', 'Swiss Water Decaf, 12 oz', 19, '#3f6a80', '#e0592a', '<p>Chemical-free decaf with notes of cocoa and dried cherry. Medium roast.</p>')):
    add(handle, title, 'Coffee', 'coffee, beans, subscription-eligible', desc, ['Grind'],
        [((g,), price, None, 100, 340, None) for g in ('Whole bean', 'Drip', 'Espresso')], lambda c=c, label=label: bag(c, label))

CATS = {
 'field-kettle': 'Home & Garden > Kitchen & Dining > Kitchen Appliances > Electric Kettles',
 'stovetop-gooseneck': 'Home & Garden > Kitchen & Dining > Cookware & Bakeware > Cookware > Stovetop Kettles',
 'ceramic-dripper': 'Home & Garden > Kitchen & Dining > Kitchen Appliances > Coffee Makers & Espresso Machines > Pour Over Coffee Makers',
 'glass-carafe': 'Home & Garden > Kitchen & Dining > Kitchen Appliance Accessories > Coffee Maker & Espresso Machine Accessories > Coffee Decanters',
 'pour-over-set': 'Home & Garden > Kitchen & Dining > Kitchen Appliances > Coffee Makers & Espresso Machines > Pour Over Coffee Makers',
 'french-press': 'Home & Garden > Kitchen & Dining > Kitchen Appliances > Coffee Makers & Espresso Machines > French Presses',
 'cold-brew-jar': 'Home & Garden > Kitchen & Dining > Kitchen Appliances > Coffee Makers & Espresso Machines > Cold Brew Coffee Makers',
 'hand-grinder': 'Home & Garden > Kitchen & Dining > Kitchen Appliance Accessories > Coffee Maker & Espresso Machine Accessories > Coffee Grinders',
 'burr-grinder': 'Home & Garden > Kitchen & Dining > Kitchen Appliance Accessories > Coffee Maker & Espresso Machine Accessories > Coffee Grinders',
 'paper-filters': 'Home & Garden > Kitchen & Dining > Kitchen Appliance Accessories > Coffee Maker & Espresso Machine Accessories > Coffee Filters',
 'brew-scale': 'Home & Garden > Kitchen & Dining > Kitchen Appliance Accessories > Coffee Maker & Espresso Machine Accessories > Coffee Scales',
 'clip-thermometer': 'Home & Garden > Kitchen & Dining > Kitchen Tools & Utensils > Cooking Thermometers',
 'bean-canister': 'Home & Garden > Kitchen & Dining > Food Storage > Food Storage Containers',
 'grinder-brush': 'Home & Garden > Kitchen & Dining > Kitchen Appliance Accessories > Coffee Maker & Espresso Machine Accessories > Coffee Grinder Accessories',
 'stoneware-mug': 'Home & Garden > Kitchen & Dining > Tableware > Drinkware > Mugs',
 'double-wall-glasses': 'Home & Garden > Kitchen & Dining > Tableware > Drinkware > Drinkware Sets',
 'travel-tumbler': 'Home & Garden > Kitchen & Dining > Food & Beverage Carriers > Travel Mugs',
 'house-blend': 'Food, Beverages & Tobacco > Beverages > Coffee > Coffee Beans & Ground Coffee',
 'ethiopia-guji': 'Food, Beverages & Tobacco > Beverages > Coffee > Coffee Beans & Ground Coffee',
 'decaf-blend': 'Food, Beverages & Tobacco > Beverages > Coffee > Coffee Beans & Ground Coffee',
}
HEAD = ['Handle', 'Title', 'Body (HTML)', 'Vendor', 'Product Category', 'Type', 'Tags', 'Published',
        'Option1 Name', 'Option1 Value', 'Option2 Name', 'Option2 Value',
        'Variant SKU', 'Variant Grams', 'Variant Inventory Tracker', 'Variant Inventory Qty', 'Variant Inventory Policy', 'Variant Fulfillment Service',
        'Variant Price', 'Variant Compare At Price', 'Variant Requires Shipping', 'Variant Taxable',
        'Unit Price Total Measure', 'Unit Price Total Measure Unit', 'Unit Price Base Measure', 'Unit Price Base Measure Unit',
        'Variant Barcode', 'Image Src', 'Image Position', 'Image Alt Text', 'Gift Card', 'SEO Title', 'SEO Description',
        'Google Shopping / Google Product Category', 'Google Shopping / Gender', 'Google Shopping / Age Group', 'Google Shopping / MPN',
        'Google Shopping / Condition', 'Google Shopping / Custom Product', 'Google Shopping / Custom Label 0', 'Google Shopping / Custom Label 1',
        'Google Shopping / Custom Label 2', 'Google Shopping / Custom Label 3', 'Google Shopping / Custom Label 4',
        'Variant Image', 'Variant Weight Unit', 'Cost per item', 'Status']
_bc = [0]
def barcode():
    # EAN-13 in the 20-29 "restricted circulation" range: valid for internal use, never a real retail GTIN
    _bc[0] += 1
    d = '20' + f'{_bc[0]:010d}'
    chk = (10 - sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(d)) % 10) % 10
    return d + str(chk)
rows, files = [], []
def slug(s): return ''.join(ch if ch.isalnum() else '-' for ch in s.lower()).strip('-').replace('--', '-')
for p in P:
    coll = p['type']
    mainbody = p['main']()
    imgs = [render(f"nf-{p['handle']}.png", mainbody, coll)]
    seen = {mainbody: imgs[0]}
    vimgs = []
    for vals, *_rest in p['variants']:
        fn = _rest[-1]
        if fn:
            body = fn()
            name = seen.get(body) or f"nf-{p['handle']}-{slug(vals[0])}.png"
            if name not in imgs: imgs.append(render(name, body, coll)); seen[body] = name
            vimgs.append(name)
        else:
            vimgs.append('')
    files += imgs
    n = max(len(p['variants']), len(imgs))
    for i in range(n):
        r = dict.fromkeys(HEAD, '')
        r['Handle'] = p['handle']
        if i == 0:
            plain = p['desc'].replace('<li>', ' ').split('</p>')[0].replace('<p>', '')
            r.update({'Title': p['title'], 'Body (HTML)': p['desc'], 'Vendor': 'Northfield Supply Co.', 'Product Category': CATS[p['handle']], 'Type': p['type'], 'Tags': p['tags'],
                      'Published': 'TRUE', 'Status': 'active', 'SEO Title': f"{p['title']} | Northfield Supply Co.", 'SEO Description': plain[:155]})
            r['Option1 Name'] = p['opts'][0] if p['opts'] else 'Title'
            if len(p['opts']) > 1: r['Option2 Name'] = p['opts'][1]
        if i < len(p['variants']):
            vals, price, cmp, qty, grams, _ = p['variants'][i]
            r['Option1 Value'] = vals[0] if vals else 'Default Title'
            if len(vals) > 1: r['Option2 Value'] = vals[1]
            r.update({'Variant SKU': 'NF-' + slug(p['handle'] + ('-' + '-'.join(vals) if vals else '')).upper().replace('-', '')[:18] + f'-{i+1:02d}',
                      'Variant Grams': grams, 'Variant Inventory Tracker': 'shopify', 'Variant Inventory Qty': qty, 'Variant Inventory Policy': 'deny',
                      'Variant Fulfillment Service': 'manual', 'Variant Price': f'{price:.2f}', 'Variant Compare At Price': f'{cmp:.2f}' if cmp else '',
                      'Variant Requires Shipping': 'TRUE', 'Variant Taxable': 'TRUE', 'Variant Weight Unit': 'g',
                      'Variant Image': BASE + (vimgs[i] or imgs[0])})
        if i < len(imgs):
            r['Image Src'] = BASE + imgs[i]; r['Image Position'] = i + 1
            r['Image Alt Text'] = p['title'] + ('' if i == 0 else ' in ' + imgs[i][len(f"nf-{p['handle']}-"):-4].replace('-', ' '))
        if i == 0:
            price0 = p['variants'][0][1]
            r.update({'Gift Card': 'FALSE', 'Google Shopping / Google Product Category': CATS[p['handle']],
                      'Google Shopping / Gender': 'unisex', 'Google Shopping / Age Group': 'adult', 'Google Shopping / Condition': 'new',
                      'Google Shopping / Custom Product': 'TRUE', 'Google Shopping / MPN': 'NF-' + p['handle'].upper(),
                      'Google Shopping / Custom Label 0': p['type'],
                      'Google Shopping / Custom Label 1': 'under-25' if price0 < 25 else '25-75' if price0 <= 75 else 'over-75',
                      'Google Shopping / Custom Label 2': 'bestseller' if 'bestseller' in p['tags'] else 'core',
                      'Google Shopping / Custom Label 3': 'on-sale' if any(v[2] for v in p['variants']) else 'full-price',
                      'Google Shopping / Custom Label 4': 'giftable' if ('gift' in p['tags'] or price0 >= 50) else 'everyday'})
        if i < len(p['variants']):
            price = p['variants'][i][1]
            r.update({'Variant Barcode': barcode(), 'Cost per item': f'{price * 0.42:.2f}'})
            if p['type'] == 'Coffee':
                r.update({'Unit Price Total Measure': '340', 'Unit Price Total Measure Unit': 'g', 'Unit Price Base Measure': '100', 'Unit Price Base Measure Unit': 'g'})
        rows.append(r)

with open(OUT + 'northfield-products.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=HEAD); w.writeheader(); w.writerows(rows)
with zipfile.ZipFile(OUT + 'northfield-images.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for fn in files: z.write(IMG + fn, fn)
print(len(P), 'products', sum(len(p['variants']) for p in P), 'variants', len(files), 'images', len(rows), 'rows')
