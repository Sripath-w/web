# All site content lives here. Edit text in this file, then run: python src/build.py
SITE = 'https://www.sripathfoods.com'
EMAIL = 'enquiry@sripathfoods.com'
PHONE = '+91 99944 02911'
TEL = '+919994402911'
WHATSAPP = '919994402911'  # country code and number, digits only. Leave empty to take WhatsApp off the site.
ADDRESS = ['2nd Floor, CCAT Building', 'Site No. 34, 3rd Street Hindustan Avenue', 'Nava India, Coimbatore', 'Tamil Nadu 641028, India']
SOCIAL = [('Instagram', 'https://www.instagram.com/sripathfoods/'), ('LinkedIn', 'https://www.linkedin.com/company/sripath-foods'),
          ('Facebook', 'https://www.facebook.com/Sripath-Foods-100911289119153'), ('Pinterest', 'https://www.pinterest.com/sripathfoods/')]

# ---------------------------------------------------------------- casings
CERT = 'GFSI recognised food safety, ISO 9001, Kosher, Halal, EU and US food-contact compliance'
CASINGS = [
 dict(slug='collagen-casing', name='Collagen casing', short='Collagen', brand='Nippi and Fibran', pos='50% 55%',
  line='The one you can eat. Fresh, smoked and dry sausages, and snack sticks.',
  title='Collagen Casing Supplier in India | Edible & Non-Edible',
  desc='Edible Nippi and non-edible Fibran collagen casings from 16.5 mm to 140 mm, supplied across India from Coimbatore. Free 50 g sample, minimum order 1 box.',
  lead='Uniform tubes of collagen, made edible for sausages eaten whole and non-edible for larger cured and smoked products.',
  body='Collagen is a natural fibrous protein. It is broken down into a solution, then extruded into tubes of even thickness and diameter. The result is a strong, consistent skin that runs well on automatic linkers.',
  types=[('Nippi R-type','Multi-purpose edible casing for processed, smoked, semi-dried and dried sausage. Extra strong for high-speed stuffing, tender after cooking.'),
         ('Nippi K-type and CK-type','A different bite from R-type. Used for snack sticks, Chinese sausages and cupping pepperoni, up to 38 mm.'),
         ('Nippi F-type','For fresh sausage that will be deep-fried, grilled or pan-fried. Low shrinkage and little breakage in linking.'),
         ('Nippi NF','For fully cooked fresh or frozen links such as breakfast sausage, andouille and chorizo.'),
         ('Fibran S1','Non-edible, straight and round, 19 to 140 mm, for smoked and cooked sausages and salami-type products.'),
         ('Fibran NF','Highly permeable, for cooked and cured products that need long cooking, such as salami, cured loin and fuet.'),
         ('Fibran TER, SET and COLEX','Tender edible options for frankfurter-type sausage, large calibres from 38 mm, and cooked dinner sausage.')],
  uses=['Fresh and breakfast links','Snack sticks','Chinese sausage','Cupping pepperoni','Andouille and chorizo','Salami and fuet'],
  spec=[('Material','Collagen: edible Nippi, non-edible Fibran'),('Diameter','About 16.5 to 38 mm (Nippi), 19 to 140 mm (Fibran, by type)'),('Colour','Clear, tinted and several processed colours by type'),
        ('Supplied as','Reels, bundles, shirred strands, caddie boxes, ready-to-use options'),('Storage','Cool and dry, about 2 to 15 °C by type. Do not freeze. Keep out of direct light'),('Certification',CERT),('Minimum order','1 box, with a free 50 g sample first')],
  faq=[('What is the difference between edible and non-edible collagen casing?','Edible collagen (Nippi) is eaten with the sausage and suits fresh, smoked and cooked sausages such as breakfast links and snack sticks. Non-edible collagen (Fibran) is peeled off and is used for larger cooked, smoked and cured products such as salami.'),
       ('Which collagen casing should I use for snack sticks or pepperoni?','Nippi K-type or CK-type. Both are made for snack sticks, Chinese sausages and cupping pepperoni, and bite differently from the standard R-type.'),
       ('How should collagen casing be stored?','Keep it cool and dry, generally between 2 and 15 °C depending on type, away from direct light. Do not freeze it, and reseal opened boxes quickly so the casing does not dry out and break during stuffing.')]),
 dict(slug='cellulose-casing', name='Cellulose casing', short='Cellulose', brand='Wienie-Pak', pos='50% 70%',
  line='Peels away clean. Skinless frankfurters, hot dogs and mini salamis.',
  title='Cellulose Casing for Hot Dogs in India',
  desc='ViskoTeepak Wienie-Pak cellulose casings for skinless frankfurters and hot dogs: Rapid Peel, D-Tech, Window and printed. Supplied across India from Coimbatore.',
  lead='A strong, small-calibre casing that shapes a skinless sausage, lets the smoke in, then peels away.',
  body='Wienie-Pak is made from regenerated cellulose. It shrinks back tightly after stuffing, which gives well-defined shoulders and needs fewer twists per link. Smoke, air and moisture pass through it, so colour and skin form evenly.',
  types=[('Rapid Peel','Treated for fast, easy peeling at high line speeds. Kosher-for-Passover and non-mineral-oil versions are available.'),
         ('D-Tech','Shows up under UV light, so automated systems can find and remove stray casing.'),
         ('Window','About 80% coloured and 20% clear. You can check that peeling is complete and still see colour form during cooking.'),
         ('Multicolor and Printed','Up to six colours on one or both sides, for logos and branding.'),
         ('Colored and Long-Shirred','Solid colours and stripes in long strands for high-speed automatic stuffing.')],
  uses=['Frankfurters','Hot dogs','Beer sausages','Mini salamis','Skinless sausages'],
  spec=[('Material','Regenerated cellulose'),('Range','Rapid Peel, D-Tech, Window, Multicolor, Printed, Colored, Long-Shirred'),('Colour','Clear, coloured, striped, or printed in up to 6 colours per side'),
        ('Permeability','Permeable to smoke, air and moisture'),('Supplied as','Shirred strands and reels, with strand length and end closure on request'),('Certification',CERT),('Minimum order','1 box, with a free 50 g sample first')],
  faq=[('Which sausages is cellulose casing used for?','Skinless sausages such as frankfurters, hot dogs, beer sausages and mini salamis. The casing is peeled off after smoking and cooking.'),
       ('What is the difference between D-Tech and Window casing?','D-Tech is transparent but reflects strongly under UV light, so machines can detect it. Window is about 80% pigmented with a 20% clear strip, so people can see whether peeling is complete.'),
       ('Can cellulose casing be printed with our logo?','Yes. Wienie-Pak can be printed in up to six colours on one or both sides.')]),
 dict(slug='fibrous-casing', name='Fibrous casing', short='Fibrous', brand='Fibrous ST, Max and more', pos='50% 60%',
  line='Holds its diameter under load. Salami, pepperoni and sliced meats.',
  title='Fibrous Casing Supplier in India | Salami & Pepperoni',
  desc='ViskoTeepak fibrous casing in over 80 calibres and 20+ colours for salami, pepperoni and sliced meats. Supplied across India from Coimbatore, free 50 g sample.',
  lead='Cellulose reinforced with abaca fibre paper, so a large salami keeps the same diameter from end to end.',
  body='Long abaca (manila hemp) fibres give this casing very high tensile strength. It stays stable through stuffing, smoking and drying, which matters most when the product is sliced and sold by count.',
  types=[('Fibrous ST','The standard, in the widest range of calibres. Cooked, smoked, semi-dry and dry sausage, ham and smoked cheese.'),
         ('Fibrous Max','Pre-stretched, so a larger stuffing horn fits. Faster stuffing, better yield and less machine wear.'),
         ('Fibrous Super Protect','Made for white-mould salami, where mould enzymes would attack standard casing.'),
         ('Glide, Xtreme, XL and Brilliant','Easier running, tougher duty, extra-large diameters, and a glossy finish.'),
         ('FLX, CRF and Preserve','Flexible, controlled-release and longer mould-protection versions.')],
  uses=['Salami','Pepperoni','Luncheon and deli meats','Ham','Smoked cheese','Dry and semi-dry sausage'],
  spec=[('Material','Cellulose (viscose) reinforced with long-fibre abaca paper'),('Construction','SVC: coated outside, glossier, strong meat cling. DVC: coated both sides, matte, runs better at speed'),('Calibre','Over 80 diameters'),('Colour','20+ standard and custom colours'),
        ('Permeability','Permeable to smoke and gases'),('Supplied as','Reels, bundles, cut pieces, shirred strands, dry or ready-to-use'),('Certification',CERT),('Minimum order','1 box, with a free 50 g sample first')],
  faq=[('What is fibrous casing made of?','Cellulose reinforced with natural long-fibre abaca paper, which gives it high tensile strength and a stable diameter.'),
       ('What is the difference between SVC and DVC?','SVC is viscose-coated on the outside only, for a glossier look and strong meat cling. DVC is coated on both sides, for a matte finish, closer adhesion control and better high-speed running.'),
       ('Can fibrous casing be used for white-mould salami?','Use Fibrous Super Protect. Standard fibrous casing can be attacked by the cellulase enzymes that white mould produces while the salami ripens.')]),
 dict(slug='plastic-casing', name='Plastic casing', short='Plastic', brand='Nova', pos='35% 60%',
  line='Locks moisture in. Cooked ham, pâté, mortadella, cheese and butter.',
  title='Plastic Casing Supplier in India | ViskoTeepak Nova',
  desc='ViskoTeepak Nova plastic casings for cooked ham, liver sausage, pâté, cheese and butter. Seven shrink levels, 30 to 60 micron. Supplied across India.',
  lead='Multi-layer casing with a strong barrier, for products where weight loss is money lost.',
  body='Nova is extruded from one or several layers of food-grade resin. Many types are stretched to set their shrink, then annealed so they stay stable. Layers are combined to balance strength, barrier, adhesion and easy peeling.',
  types=[('Core Series','Round products: mortadella, chorizo, liver sausage, pâté, butter and cheese.'),
         ('Shape Series','Moulded and D-shaped ham, poultry, vegan and cheese, with controlled shrink and good print quality.'),
         ('Industrial and Automation Series','High-volume whole muscle, frozen rolls, hot-fill soups and high-temperature cooking.'),
         ('True Series','Closer calibre control for products that hang during processing.'),
         ('Permeable Series','Lets salami, pepperoni and smoked ham cure and smoke inside plastic casing.'),
         ('Mini Series','Small diameters such as hot dogs, frankfurters and mini salamis.'),
         ('Pet, Eco and Film Series','Pet food, recyclable formats, and raw or cooked retail packs.')],
  uses=['Cooked ham','Liver sausage and pâté','Mortadella','Cheese and butter','Poultry rolls','Soups and gravies'],
  spec=[('Material','Single or multi-layer food-grade plastic resins'),('Shrink','0, 5, 8, 10, 12, 15 or 20%, by series'),('Thickness','30, 38, 43, 45, 48, 50, 55 or 60 micron'),('Meat adhesion','Standard, AP, HA, HA+ and VHA'),
        ('Storage','Sealed in its bag, cool, dry, out of direct sunlight. Heat can reduce flat width'),('Certification',CERT),('Minimum order','1 box, with a free 50 g sample first')],
  faq=[('What is Nova plastic casing used for?','Meat, poultry, dairy and vegan products, including cooked ham, liver sausage, pâté, mortadella, cheese, butter, hot dogs and hot-filled soups.'),
       ('Can plastic casing be smoked?','Standard Nova is a barrier, so smoke does not pass through. The Nova Permeable Series is made for smoked, cured and fermented products such as salami and pepperoni.'),
       ('How should plastic casing be stored?','Keep it sealed in its plastic bag at room temperature, somewhere cool and dry, away from dust, moisture and direct sunlight. High temperatures can reduce its flat width and change the final shrink.')]),
]

# finder: product -> (casing slug, type, reason) for peeled / eaten skin
FINDER = [
 ('Frankfurters', ('cellulose-casing','Wienie-Pak','It sets the diameter, lets smoke through, then peels off cleanly at line speed.'), ('collagen-casing','Fibran TER','A tender edible skin made for frankfurter-type sausage, so nothing needs peeling.')),
 ('Fresh links', ('collagen-casing','Nippi F-type','Fresh links are normally sold with the skin on. F-type is made for frying and grilling.'), ('collagen-casing','Nippi F-type','Made for sausage that will be fried or grilled, with low shrinkage and little breakage.')),
 ('Salami', ('fibrous-casing','Fibrous ST','It holds one diameter through stuffing and drying, so slices stay the same size.'), ('collagen-casing','Fibran SET','For large smoked and cooked sausages from 38 mm where the skin stays on. For a dried salami, a peeled fibrous casing is still the usual choice.')),
 ('White-mould salami', ('fibrous-casing','Fibrous Super Protect','White mould releases enzymes that break down ordinary fibrous casing. This one resists them.'), None),
 ('Snack sticks', ('cellulose-casing','Wienie-Pak','Works for skinless mini salamis that are peeled before packing.'), ('collagen-casing','Nippi K-type or CK-type','Made for sticks, with a different bite from standard edible collagen.')),
 ('Cooked ham', ('plastic-casing','Nova Shape Series','A barrier casing for moulded and D-shaped ham, with controlled shrink and low weight loss.'), None),
 ('Pâté and liver sausage', ('plastic-casing','Nova Core Series','Keeps moisture in through cooking and chilling, and gives a high yield.'), None),
 ('Cheese and butter', ('plastic-casing','Nova Core Series','A moisture and oxygen barrier in a neat round shape.'), None),
]

# ---------------------------------------------------------------- Chemital
PROBLEMS = [
 ('It loses weight in the cooker','Water that is not bound leaves as cook-out. Proteins, fibres and phosphates help hold it.',
  [('ARTIFOS','Phosphates that improve protein binding and water retention in meat.'),('ARTIFIBRA','Fibres and collagen blends for juiciness and yield, without changing flavour or colour.'),('CHEMITAL P','Pork, beef and poultry collagen proteins that cut processing losses.')]),
 ('It spoils before its date','Preservation systems are matched to the product, process and label you need.',
  [('INBAC','Preservative blends that help control microorganisms.'),('FLAVINBAC','Vinegar-based preservation with other functional ingredients.'),('YEASTOP','A clear surface film that protects cured meat from mould and yeast while it dries.')]),
 ('The slice crumbles or weeps','Hydrocolloids and proteins set a firmer, more even bite.',
  [('CHEMGEL','Blends of gums, carrageenans and hydrocolloids that thicken and gel.'),('ARTISOY','Soya proteins for water retention, texture and stability.'),('ARTISANTE','Pea-protein formulations, an alternative to soya and other allergens.')]),
 ('The colour or fat turns','Oxidation dulls colour and makes fat taste stale. Antioxidants slow it.',
  [('ARTINOX','Antioxidants that protect colour, aroma and flavour in storage.'),('SINOX','Protects fats, especially in food cooked at high heat.'),('NITRAL','Nitrifying preparations in powder form for cured meat colour, shelf life and flavour.')]),
 ('It needs less salt, fat or MSG','Reformulate without losing the taste people buy it for.',
  [('ARTISALT','Alternative salts with yeast extract, to cut sodium.'),('ARTIGRAS','Replaces fat in cooked emulsions and diced bacon.'),('ARTIGLUT','Yeast extracts used in place of monosodium glutamate.')]),
]
CHEM_MORE = [('SEASONINGS','Spice, herb and extract blends with functional ingredients, tailored to each market.'),('FLAVOURINGS','Flavour profiles for meat and processed food that stay stable through shelf life.'),('SPICE EXTRACT','Essential oils and plant extracts for even flavour at any stage.'),
 ('COLOREAT','Natural and synthetic colours, and colouring foods.'),('ARTEMIX','Complete preparations that simplify production.'),('ARTINAT','Complete preparations made from natural ingredients.'),('VEGAMIX','Plant proteins, hydrocolloids and fibres for plant-based products.'),('ARTIFISH','Water retention and texture for fish products.'),('ARTELAC','Milk and whey proteins for creaminess and stability.'),('ARTICOAT','Edible coatings that protect the food surface.')]

# ---------------------------------------------------------------- ingredients: name | photo (optional)
def L(s): return [tuple((x.split('|')+[None])[:2]) for x in s.strip().split('\n')]
INGREDIENTS = [
 ('vegetables','Vegetables','Dehydrated vegetables','Flakes and powders in several mesh sizes, for premixes, soups, and ready-to-eat and ready-to-cook food.', L('''Garlic flakes|dried-garlic-flakes
Garlic powder|dried-garlic-powder
Red onion flakes|dehydrated-red-onion-flakes
Red onion powder|dried-red-onion-powder
White onion flakes|dried-white-onion-flakes
White onion powder|dried-white-onion-powder
Tomato flakes|dehydrated-tomato-flakes-5-5mm
Carrot flakes|dehydrated-carrot-flakes-bulk-supplier
Carrot powder|dried-carrot-powder
Red bell pepper flakes|dried-red-bell-pepper-flakes
Cabbage flakes|dehydrated-cabbage-flakes
French beans flakes|dried-french-beans-flakes
Green chilli flakes|dried-green-chilli-flakes
Potato flakes|dried-potato-flakes
Raw mango powder|dried-raw-mango-powder
Tamarind powder|dehydrated-tamarind-powder
Ginger
Beetroot
Lemon
Drumstick powder
Green peas
Mixed vegetables
Desiccated coconut
Bitter gourd
Bottle gourd
Okra flakes
Mushroom
Cauliflower
Soya powder''')),
 ('leaves','Leaves and herbs','Dried leaves and herbs','Whole or powdered. Drying concentrates the flavour, so a little goes further than fresh.', L('''Curry leaves|dried-curry-leaves
Coriander leaves|dried-coriander-leaves
Mint leaves|dried-mint-leaves
Kasuri methi|dried-kasurimethi-leaves
Moringa leaf powder|dried-moringa-leaves-powder
Parsley|dried-parsley-leaves
Chives|dehydrated-chives-flakes
Spinach
Tulsi
Lemongrass
Amla powder
Neem
Dill weed
Oregano
Thyme
Rosemary
Marjoram
Peppermint
Spearmint
Sage
Stevia leaf powder
Papaya leaf
Mudakathan
Spirulina
Pomegranate seed
Grape seed
Arrowroot powder
Rose petals
Kachari
Basil''')),
 ('spices','Spices','Spices, whole and ground','Whole, crushed or powdered, from everyday chilli and turmeric to mace and star anise.', L('''Red chilli powder|red-chilli-powder
Red chilli flakes|red-chilli-flakes
Cinnamon|cinnamon
Cinnamon powder|cinnamon-powder
Coriander seed powder|coriander-seed-powder
Nutmeg powder|nutmeg-powder
Red chilli, whole
Turmeric powder
Turmeric finger and bulb
Coriander seed, whole or split
Black pepper, whole or powder
White pepper, whole or powder
Nutmeg, whole
Poppy seeds
Cumin, whole or powder
Fenugreek, whole or powder
Fennel, whole or powder
Yellow mustard seeds
Bay leaves
Star anise
Clove
Paprika
Mace
Cardamom, whole or powder''')),
 ('fruit-powders','Fruit powders','Spray dried fruit powders','Fine, free-flowing powders for drinks, desserts, dairy, bakery and seasoning.', L('''Strawberry|spray-dried-strawberry-powder
Tomato|spray-dried-tomato-powder
Tamarind|spray-dried-tamarind-powder
Dates|spray-dried-dates-powder
Honey|spray-dried-honey-powder
Pomegranate
Guava
Black grape
Cheese
Curd
Tender coconut water
Apple
Orange
Mango
Watermelon
Pineapple
Custard apple
Papaya
Banana
Chickoo
Cucumber
Beetroot
Lemon
Ginger
Carrot
Lychee
Caramel
Vanilla
Fig
Gooseberry
Soya sauce
Rose
Cocoa''')),
]

FAQ = [
 ('What is the minimum order?','One box for sausage casings, and 10 kg per product for dehydrated vegetables, herbs, spices and spray dried powders.'),
 ('Can I test a casing before I buy?','Yes. We send a free 50 g sample of any casing type so you can run it on your own line first.'),
 ('How long does delivery take?','Usually 1 to 8 days within India, depending on where you are. We book the goods through locally available transport.'),
 ('What is the shelf life of dried ingredients?','12 months for all dried and spray dried products.'),
 ('How are ingredients packed?','In 10 to 25 kg polypropylene bags with an inner lining.'),
 ('Are the casings Halal certified?','Yes. The ViskoTeepak casing ranges we supply carry Halal, Kosher, ISO 9001 and GFSI recognised food safety certification, with EU and US food-contact compliance.'),
 ('Does Sripath Foods make the casings?','No. ViskoTeepak makes them. We are its exclusive importer and distributor in India.'),
]

# ---------------------------------------------------------------- new articles
POSTS = [
 dict(slug='sausage-casing-problems-solutions', date='2026-12-23', cat='Casings', img='collagen-casing', short='Why sausages burst, wrinkle or weep',
  h1='Why sausages burst, wrinkle or weep, and what to check first',
  title='Sausage Casing Problems: Bursting, Wrinkling, Jelly Pockets',
  desc='Sausages bursting, wrinkling or leaving jelly under the skin? A line-side checklist of causes, from stuffing pressure and storage to shrink and adhesion.',
  html='''<p>When a batch goes wrong, the casing gets the blame because it is the part you can see. Sometimes that is fair. Often the cause sits one step earlier, in storage, stuffing or cooking. This guide works through the four faults processors ask us about most, starting with the quickest checks.</p>
<h2>Bursting during stuffing or linking</h2>
<p>A casing that splits before cooking is either being asked to stretch too far or has lost its flexibility.</p>
<ul><li><strong>Check the storage first.</strong> Collagen dries out when a box is left open. Dry collagen turns brittle and breaks on the horn. Reseal opened boxes and keep them cool.</li>
<li><strong>Measure the stuffed diameter.</strong> Compare it with the recommended stuffing diameter for that calibre. Overstuffing leaves no room for the meat to expand in the cooker.</li>
<li><strong>Look at the horn.</strong> A burr or a horn that is too large will nick the casing at the same point every time.</li>
<li><strong>Check soaking.</strong> Dry fibrous casing needs soaking as its specification sheet describes. Ready-to-use casing does not, and extra water can cause trouble of its own.</li></ul>
<h2>Bursting in the cooker</h2>
<p>If links survive stuffing and split later, heat is the likely cause. Meat and trapped steam expand faster than the casing can. Raise the temperature in stages instead of going straight to the final setting, and check for trapped air from the filler.</p>
<h2>Wrinkling after chilling</h2>
<p>Meat shrinks as it cools. A casing that cannot shrink with it will wrinkle. Three things to check:</p>
<ul><li><strong>Shrink level.</strong> Nova plastic casing comes in shrink levels from 0 to 20%. A cooked ham or roll with a loose skin often needs a higher one.</li>
<li><strong>Understuffing.</strong> A casing that was never tight will always look loose.</li>
<li><strong>Moisture loss.</strong> In permeable casings, long drying or very dry chill-room air pulls water out and leaves the skin behind.</li></ul>
<h2>Jelly or water under the skin</h2>
<p>These pockets are water and dissolved protein that left the meat during cooking. Two causes tend to act together.</p>
<ul><li><strong>The emulsion is not holding its water.</strong> Look at mixing time and temperature, salt, and whether the recipe needs help from phosphate, fibre or protein. Our guide to <a href="{{u:blog/functional-ingredients-meat-processing}}">functional ingredients for meat</a> covers these.</li>
<li><strong>The casing is not gripping the meat.</strong> If adhesion is too low, liquid collects in the gap. Plastic and fibrous casings are both offered with different adhesion levels.</li></ul>
<h2>Casing that will not peel</h2>
<p>For skinless frankfurters, peeling usually fails when the surface skin is weak or dry. Check that the smoke and cook cycle forms a proper skin, chill fully before peeling, and keep some humidity at the peeler. If the line is fast, ask about a casing treated for easy peeling, such as Wienie-Pak Rapid Peel.</p>
<h2>What to send us with a problem</h2>
<table><thead><tr><th>Tell us</th><th>Why it helps</th></tr></thead><tbody><tr><td>Product and meat type</td><td>Chicken, pork and beef hold water differently</td></tr><tr><td>Casing type, calibre and lot number</td><td>Lets us check the specification</td></tr><tr><td>Stuffed diameter</td><td>Shows over or understuffing at once</td></tr><tr><td>Cooking and chilling steps</td><td>Most late faults start here</td></tr><tr><td>A clear photo of the fault</td><td>Bursts, wrinkles and pockets each leave a different mark</td></tr></tbody></table>
<p>Change one thing at a time and keep a few links from each trial. Two changes at once will fix the batch without telling you why.</p>'''),
 dict(slug='functional-ingredients-meat-processing', date='2026-12-22', cat='Formulation', img='plastic-casing', short='What phosphates, fibres and proteins do',
  h1='What phosphates, fibres and proteins actually do in a sausage',
  title='Functional Ingredients for Meat Processing: A Plain Guide',
  desc='How phosphates, fibres, proteins, hydrocolloids and antioxidants work in sausages and ham, when to use each, and what to check before a trial in India.',
  html='''<p>Lean meat is roughly three-quarters water. Much of a processor's margin depends on how much of that water, and any added brine, is still there after cooking. Functional ingredients help hold it. They do it in different ways, so choosing one starts with knowing what is going wrong.</p>
<h2>Salt comes first</h2>
<p>Salt draws out the meat proteins that bind water and fat and set into a gel when cooked. No other ingredient fully replaces that step. If mixing is too short or the meat gets too warm, an additive will only hide part of the problem.</p>
<h2>Phosphates help the meat hold its own water</h2>
<p>Phosphates open up the meat protein structure so it can take in and keep more water. They work at low doses, are regulated, and have legal limits. In Chemital's range this is ARTIFOS.</p>
<h2>Fibres soak up and trap water</h2>
<p>Fibres hold water physically. They suit recipes where phosphate is restricted, or where a softer, juicier bite is wanted. ARTIFIBRA combines pure fibres and collagen blends for this job, without changing flavour, colour or smell.</p>
<h2>Proteins add structure</h2>
<p>Added proteins bind water and fat, and firm up the cooked product.</p>
<ul><li><strong>Soya protein</strong> is widely used, but soya is an allergen and must be declared.</li><li><strong>Pea protein</strong> is an option where soya has to be avoided.</li><li><strong>Collagen protein</strong> adds bite and reduces cooking loss. The animal source matters for Halal and for your label, so always ask for it in writing.</li></ul>
<h2>Hydrocolloids set the gel</h2>
<p>Carrageenan and similar gums thicken or gel as the product heats and cools. They are common in cooked ham and high-moisture products, where they improve slicing and reduce weeping in the pack. Too much gives a rubbery slice.</p>
<h2>Antioxidants slow staling</h2>
<p>Fat reacts with oxygen. The result is a dull colour and a stale smell. Antioxidants slow the reaction. They do not reverse it, so they need to go in early, with fresh raw material.</p>
<h2>Match the ingredient to the fault</h2>
<table><thead><tr><th>What you see</th><th>Look at</th></tr></thead><tbody><tr><td>High cooking loss</td><td>Phosphate, fibre, collagen protein</td></tr><tr><td>Soft or crumbly slice</td><td>Protein, hydrocolloid, mixing time</td></tr><tr><td>Liquid in the pack</td><td>Hydrocolloid, fibre, casing adhesion</td></tr><tr><td>Colour fading</td><td>Antioxidant, packaging barrier, light in the display</td></tr></tbody></table>
<h2>Before you run a trial</h2>
<ul><li>Check that every additive is permitted for your product category, and at what level, under current FSSAI regulations.</li><li>Run a control batch with no change, on the same day and with the same meat.</li><li>Weigh before cooking, after cooking and after chilling.</li><li>Keep samples to the end of shelf life. Some faults only appear in week three.</li></ul>
<p>The casing is part of the same system. A well-bound emulsion still weeps if the casing does not grip it, so it is worth testing both together. See <a href="{{u:products/chemital-formulations}}">Chemital formulations</a> for the range by problem.</p>'''),
 dict(slug='dehydrated-onion-garlic-flakes-or-powder', date='2026-12-19', cat='Ingredients', img='dehydrated-red-onion-flakes', short='Onion and garlic: flakes or powder?',
  h1='Dehydrated onion and garlic: when to use flakes and when to use powder',
  title='Dehydrated Onion & Garlic: Flakes or Powder?',
  desc='Flakes or powder? How to choose dehydrated onion and garlic for sausages, soups, premixes and snacks, with notes on mesh size, rehydration and storage.',
  html='''<p>Flakes and powder can come from the same onion and still behave like two different ingredients. One gives you pieces to see and bite. The other gives you even flavour with nothing visible. Picking the wrong form is a common reason a premix tastes right in the lab and wrong in the pack.</p>
<h2>Use flakes when you want to see it</h2>
<p>Flakes take up water and swell back into recognisable pieces. They suit:</p><ul><li>instant soups, noodles and gravies</li><li>ready-to-cook mixes such as upma, poha and biryani</li><li>coarse sausages and burger patties</li><li>toppings for breads and snacks</li></ul>
<h2>Use powder when you want it even</h2>
<p>Powder spreads through the whole product and releases flavour quickly. It suits:</p><ul><li>fine emulsion sausages such as frankfurters</li><li>snack seasonings that must cling to a surface</li><li>marinades, rubs and spice blends</li><li>sauces that should stay smooth</li></ul>
<h2>What mesh size tells you</h2>
<p>Mesh is the number of openings per inch in a sieve. A higher number means a finer powder. Fine powder disperses fast but also clumps fast in humid air. Coarser granules flow better through a filling machine. If you are blending several powders, choose similar particle sizes so they do not separate on the way to your customer.</p>
<h2>Allow for the water</h2>
<p>Dried vegetables take water from whatever surrounds them. In a sausage, that means the emulsion. Either soak flakes first or add extra water to the recipe, otherwise the pieces draw moisture from the meat and the bite turns dry.</p>
<h2>Red or white onion</h2>
<table><thead><tr><th></th><th>Red onion</th><th>White onion</th></tr></thead><tbody><tr><td>Colour in the pack</td><td>Pink to purple edges</td><td>Cream</td></tr><tr><td>Good for</td><td>Visible toppings, Indian gravies</td><td>Pale sauces, light seasonings, emulsion sausage</td></tr></tbody></table>
<h2>Storage</h2>
<p>Both forms pull moisture from the air. Keep bags closed with the inner lining folded over, off the floor, and away from steam and strong smells. Our dried products have a 12-month shelf life and come in 10 to 25 kg lined polypropylene bags.</p>
<h2>What to ask your supplier for</h2>
<ul><li>Cut size for flakes, or mesh for powder</li><li>Moisture specification</li><li>Microbiological results, which matter most in products with no further cooking</li><li>Whether anything has been added, such as an anti-caking agent</li></ul>
<p>We supply garlic, red onion and white onion in both forms, from 10 kg per product. Browse <a href="{{u:products/}}#vegetables">all dehydrated vegetables</a>.</p>'''),
 dict(slug='spray-dried-fruit-powder-guide', date='2026-12-16', cat='Ingredients', img='spray-dried-strawberry-powder', short='How to use spray dried fruit powder',
  h1='Spray dried fruit powder: how it is made, and how to stop it caking',
  title='Spray Dried Fruit Powder: Uses, Carriers and Caking',
  desc='How spray dried fruit powder is made, why carriers are used, where it works in drinks, dairy and bakery, and how to stop it caking in humid Indian weather.',
  html='''<p>Fresh strawberry is mostly water and lasts days. Strawberry powder ships dry, stores for months and dissolves in seconds. Spray drying makes that possible, and knowing how it works explains most of the questions buyers ask later.</p>
<h2>How it is made</h2>
<ol><li>Fruit is turned into juice or a smooth purée.</li><li>A carrier, often maltodextrin, is mixed in.</li><li>The liquid is sprayed as a fine mist into hot air.</li><li>Water leaves the droplets almost at once, and dry powder is collected at the bottom.</li></ol>
<p>The droplets are tiny, so they dry in seconds and the powder itself stays much cooler than the air around it.</p>
<h2>Why there is a carrier</h2>
<p>Fruit is rich in sugars and acids that turn sticky when warm. Without a carrier, the powder would coat the dryer wall instead of falling as powder. The carrier also helps it flow. Ask for the fruit-to-carrier ratio, because it affects flavour strength, colour, cost and what you put on the label.</p>
<h2>Where it works well</h2>
<table><thead><tr><th>Use</th><th>Why powder helps</th></tr></thead><tbody><tr><td>Instant drinks</td><td>Dissolves quickly, no cold chain</td></tr><tr><td>Ice cream and yoghurt</td><td>Adds flavour without adding water</td></tr><tr><td>Bakery creams and icing</td><td>Natural colour and taste in a dry mix</td></tr><tr><td>Snack seasoning</td><td>Tomato and tamarind powders bring sourness that clings</td></tr></tbody></table>
<h2>Why it cakes</h2>
<p>The powder is hungry for water. In humid air the surface turns sticky, particles join, and a free-flowing powder becomes a lump. Monsoon months are the hardest. To prevent it:</p>
<ul><li>Open a bag only when you are ready to use it, and reseal it straight away.</li><li>Do not open cold bags in a warm room. Let them reach room temperature first, or water will condense on the powder.</li><li>Keep it away from steam, wash-down areas and open doors.</li><li>Use dry scoops and dry blenders.</li></ul>
<h2>Mixing tips</h2>
<p>Blend the powder with sugar or another dry ingredient before adding liquid. That separates the particles and stops lumps. Add it late in any hot process, because long heating dulls fresh fruit notes.</p>
<h2>What to ask for in a sample</h2>
<ul><li>Carrier type and percentage</li><li>Moisture and solubility</li><li>Whether colour or flavour has been added</li><li>A trial in your own recipe, since acidity and heat both change the result</li></ul>
<p>We supply more than 30 spray dried powders, from strawberry and mango to tender coconut water, curd and honey. See <a href="{{u:products/}}#fruit-powders">the full list</a>.</p>'''),
]
LEGACY = {  # existing sripathfoods.com articles, moved across with the same addresses
 'best-sausage-casing-india':dict(title='Which Sausage Casing Is Best for Each Product?',short='Which casing for which sausage?',img='cellulose-casing',desc='Fresh, smoked, skinless, fermented or ready-to-eat: match cellulose, fibrous, collagen and plastic casing to the right sausage. Free samples in India.'),
 'chicken-sausage-casing-india':dict(title='Best Casing for Chicken Sausage in India',short='The right casing for chicken sausage',img='collagen-casing',desc='How to choose casing for chicken sausage, franks, salami and ham, with shrink and adhesion advice for high-moisture poultry emulsions.'),
 'plastic-casing-guide-india':dict(title='Plastic Casing in India: Complete Guide (2026)',short='Plastic casing, explained in full',img='plastic-casing',desc='Nova series, shrink levels, meat adhesion and gauge explained, with comparisons to fibrous, collagen and natural casing for Indian processors.'),
 'fibrous-casing-guide-india':dict(title='Fibrous Casing in India: Complete Guide (2026)',short='Fibrous casing, explained in full',img='fibrous-casing',desc='Everything meat processors need to know about fibrous casing: types, specifications, uses and how to choose a supplier in India.'),
 'sausage-casings-complete-guide':dict(title='Sausage Casings: The Complete Guide',short='All four casing families',img='hot-dogs',desc='How collagen, cellulose, fibrous and plastic sausage casings improve production efficiency, product quality and consistency for meat processors.'),
}

from posts_chemital import CHEMITAL_POSTS
POSTS = CHEMITAL_POSTS + POSTS
