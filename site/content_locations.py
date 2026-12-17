"""Local content for the town and county pages: history that shaped the houses, the kinds of homes we see,
local notes (permits, historic districts, footings) and town-specific FAQs.

build.py merges LOC into TOWNS by slug. Text may use [link text](page.html) and **bold**.
Facts here were checked against borough, township and county sources in December 2026. Keep claims to what we can stand behind.

homes: (title, era, what we see, [service slugs that usually fit])
"""
CH, RP, LM, SV, VR, ST = ("chimney-restoration", "brick-repointing", "historic-lime-repointing",
                          "stone-veneer", "stone-veneer-repair", "steps-stoops-walls")

FARMHOUSE = ("Fieldstone farmhouses", "1700s–1800s",
             "Thick stone walls laid in lime mortar. They need soft lime repointing, never cement, with joints matched to the original look.", [LM, RP])
VENEER_NEW = ("Newer homes with stone veneer", "1990s–today",
              "Manufactured stone over wood framing. Where drainage and flashing were skipped, trouble shows up at the bottom edge, under windows and below rooflines.", [VR, SV])

LOC = {
# ------------------------------------------------------------------ MONTGOMERY COUNTY
"masonry-contractor-montgomery-county-pa": {
  "local": ["Montgomery County was formed in 1784 from part of Philadelphia County, and its masonry tells the whole story since. "
            "Fieldstone farmhouses and bank barns from the 1700s and 1800s still stand along the Perkiomen and Skippack creeks and across the upper county.",
            "The railroads built the boroughs. Lansdale, Pottstown, Royersford, North Wales, Souderton and Ambler grew up around their stations "
            "and filled with brick twins, rowhomes and Victorians. After World War II came brick ranches and split-levels, and from the 1990s on, "
            "large neighborhoods finished in stone veneer, especially along the Route 422 corridor."],
  "homes": [FARMHOUSE,
            ("Borough brick: twins, rowhomes and Victorians", "1870s–1930s",
             "Soft brick, tall chimneys and front stoops at the sidewalk. Chimney tops and worn mortar are the usual repairs.", [CH, RP, ST]),
            VENEER_NEW],
  "notes": ["Many townships here set the footing depth for steps and walls at 36 inches, below the frost line. Your township has the final say.",
            "Rebuilding steps, a retaining wall or a whole chimney may need a permit. Ask your township or borough, and we'll give you the details they ask for.",
            "Homes built before about 1940 usually need lime mortar. We check the brick and the old mortar at every inspection.",
            "Selling a home? Inspection reports here often flag chimneys and stone veneer. We aim to get you a written price within 48 hours."],
  "faqs": [("Which parts of Montgomery County do you cover?", "All of it. We're based in Linfield and work across the county, from Pottstown, "
            "Limerick and Royersford to Collegeville, Lansdale, Souderton and Ambler."),
           ("Do older Montgomery County homes need lime mortar?", "Usually, if the house was built before about 1940 or has fieldstone walls. "
            "See [lime mortar for older homes](historic-lime-repointing.html).")],
},
# ------------------------------------------------------------------ LIMERICK
"masonry-contractor-limerick-pa": {
  "feature": "Limerick",
  "local": ["Linfield, our home base, is a village inside Limerick Township. So when you text or call us from Limerick, you're reaching a neighbor.",
            "The township dates to 1726. It once included Royersford, which split off as its own borough in 1879. Old stone farmhouses and the "
            "brick and stone buildings of Linfield village near the Schuylkill River sit alongside the neighborhoods that have grown up along Route 422 since the 1990s."],
  "homes": [FARMHOUSE,
            ("Linfield village homes", "1800s–early 1900s",
             "Older brick and stone homes near the river and the old rail line. Chimneys, repointing and front steps are the usual work.", [CH, RP, ST]),
            ("Neighborhoods along Route 422", "1990s–today",
             "Stone veneer fronts and stone skirts along the foundation. We check the bottom edge, rooflines and windows, where trapped water usually starts.", [VR, SV])],
  "notes": ["Our office is at 1153 Main St in Linfield, inside Limerick Township, so we're close by for estimates and follow-up visits.",
            "Limerick Township handles its own building permits. Ask the township about rebuilding steps, retaining walls or a chimney.",
            "Many Limerick neighborhoods have homeowners associations. If yours has rules about stone or brick, show us and we'll work to them.",
            "Homes from the 1990s and 2000s with stone veneer are the ones most often flagged in moisture tests during a sale."],
  "faqs": [("Are you really local to Limerick?", "Yes. We're based on Main Street in Linfield, which is part of Limerick Township."),
           ("My Limerick home failed a moisture test. Can you help?", "Yes. We start from your moisture report, find where the water is getting in, "
            "and repair it properly. See [stone veneer repair](stone-veneer-repair.html).")],
},
# ------------------------------------------------------------------ ROYERSFORD
"masonry-contractor-royersford-pa": {
  "feature": "Royersford",
  "local": ["Royersford grew up along the Schuylkill River after the Philadelphia & Reading Railroad arrived in the 1840s, and it became its own "
            "borough in 1879. Stove foundries were a big part of its industry, and the Continental Stove Works building is listed on the National Register of Historic Places.",
            "The brick twins and rowhomes built in those years still make up much of the borough's older housing, many on narrow lots with front steps at the sidewalk."],
  "homes": [("Brick twins and rowhomes", "late 1800s–1920s",
             "Party walls, shared chimneys and front stoops. Chimney tops and worn joints are the most common repairs.", [CH, RP, ST]),
            ("Larger brick singles", "late 1800s–1930s",
             "Brick homes with decorative chimneys and trim. Matching the brick and the mortar color matters most here.", [RP, CH]),
            ("Stone foundations", "1800s–early 1900s",
             "Many older homes sit on fieldstone foundations laid in lime. Repointing them in lime helps the walls dry out.", [LM])],
  "notes": ["Twins often share a chimney. We're happy to talk with both owners and price the work as one job.",
            "On narrow lots, we protect your neighbor's side of the house as well as yours.",
            "Front steps at the sidewalk take a beating from salt. Sand, or a gentle ice melt, makes them last much longer.",
            "If your home was built before about 1940, it was probably built with lime mortar. We check before we repoint."],
  "faqs": [("Can you fix just my half of a shared chimney?", "Sometimes, but a chimney shared by two homes works best when it's repaired as one. "
            "We can talk with both owners and price it either way."),
           ("Do you work in Spring City and Upper Providence too?", "Yes. We work all around Royersford, including Spring City, Upper Providence and Limerick.")],
},
# ------------------------------------------------------------------ POTTSTOWN
"masonry-contractor-pottstown-pa": {
  "feature": "Pottstown",
  "local": ["Pottstown began as Pottsgrove, the town ironmaster John Potts laid out in the 1750s. It took its present name when it became a borough "
            "in 1815. Pottsgrove Manor, Potts's house of sandstone and fieldstone from 1752, still stands and is open to visitors.",
            "Iron and industry made Pottstown grow, and the town filled with brick: Victorian twins and rowhomes, large houses on and around High Street, "
            "and brick churches and storefronts downtown."],
  "homes": [("Victorian twins and rowhomes", "1870s–1920s",
             "Soft brick, tall chimneys and stoops at the sidewalk. Chimney tops, worn mortar and front steps are the usual work.", [CH, RP, ST]),
            ("Large older brick homes", "late 1800s–1930s",
             "Big brick houses with decorative chimneys and stone foundations. They need mortar matched to soft old brick.", [LM, RP, CH]),
            ("The oldest stone buildings", "1700s–early 1800s",
             "Pottstown's earliest stone homes were laid in lime, and they should only ever be repointed in lime.", [LM])],
  "notes": ["Older Pottstown brick is often soft. We match the mortar to it, so the repair protects the brick instead of cracking it.",
            "Decorative chimney tops can be rebuilt to match, reusing the original brick wherever it's sound.",
            "Ask the borough whether your project needs a permit, especially steps along the sidewalk.",
            "Many older homes here sit on stone foundations. Lime repointing lets those walls dry out instead of trapping water."],
  "faqs": [("Do you work on Pottstown's older brick homes?", "Yes, it's a big part of our work. We match mortar to soft old brick so repairs protect it."),
           ("Do you work in Sanatoga, Stowe and the Pottsgroves?", "Yes. We work in Pottstown and all around it, including Lower and Upper Pottsgrove, "
            "Sanatoga and Stowe.")],
},
# ------------------------------------------------------------------ COLLEGEVILLE
"masonry-contractor-collegeville-pa": {
  "feature": "Collegeville",
  "local": ["Collegeville was once called Freeland, and it took its name from the colleges that grew up there. It became a borough in 1896, "
            "and Ursinus College, founded in 1869, sits at its center.",
            "The Perkiomen Creek valley around it is old farm country, with fieldstone farmhouses and barns. Since the 1990s, new neighborhoods "
            "finished in stone veneer have filled in around the borough and in nearby Trappe, Skippack and Upper Providence."],
  "homes": [FARMHOUSE,
            ("Older homes in the borough", "late 1800s–early 1900s",
             "Brick and stone homes along and near Main Street. Repointing, chimneys and front steps are the usual work.", [RP, CH, ST]),
            VENEER_NEW],
  "notes": ["On newer homes with stone, check the bottom of the walls and where roofs meet the siding. That's where trapped water usually starts.",
            "Fieldstone farmhouses near the Perkiomen were built with lime mortar. We repoint them in lime, with joints matched to the original look.",
            "Nearby townships such as Upper Providence and Skippack set footing depth at 36 inches. Steps and walls should go at least that deep.",
            "Selling? We aim to get you a written price within 48 hours of a failed moisture test."],
  "faqs": [("Do you work in Trappe, Skippack and Upper Providence too?", "Yes. We work all around Collegeville, including Trappe, Skippack, "
            "Upper Providence and Limerick."),
           ("Can you repoint an old fieldstone farmhouse?", "Yes. We use lime mortar and match the joints to the original look. "
            "See [lime mortar for older homes](historic-lime-repointing.html).")],
},
# ------------------------------------------------------------------ LANSDALE
"masonry-contractor-lansdale-pa": {
  "feature": "Lansdale",
  "local": ["Lansdale owes its existence to the railroad. In the 1850s, surveyor Philip Lansdale Fox chose the spot for a junction on the "
            "North Pennsylvania Railroad, with one line heading to Doylestown and one to Bethlehem. The town that grew around it became a borough in 1872.",
            "Most of the older homes near Main Street and the station are brick: twins, rowhomes and Victorians, many with their original chimneys. "
            "Beyond the old center, postwar brick homes and newer neighborhoods spread out toward Hatfield, Kulpsville and North Wales."],
  "homes": [("Brick twins and rowhomes", "1880s–1930s",
             "Shared chimneys, party walls and front stoops. Chimney tops and worn mortar are the most common repairs.", [CH, RP, ST]),
            ("Victorians and large singles", "1880s–1920s",
             "Decorative brick, tall chimneys and stone foundations. Matching mortar color and joint shape keeps repairs invisible.", [RP, LM, CH]),
            ("Postwar brick homes", "1940s–1960s",
             "Brick ranches, split-levels and colonials. Front steps that have sunk or cracked, and chimney crowns, are the usual work.", [ST, CH])],
  "notes": ["Many twins and rowhomes share a chimney. If yours needs work, we're happy to talk with both owners and price it as one job.",
            "Front steps on older homes often sit on shallow bases. Rebuilding them on a proper footing stops the cracking each winter.",
            "Neighboring Montgomery Township sets footing depth at 36 inches. Ask your municipality before rebuilding steps or walls.",
            "Use sand or a gentle ice melt on brick steps. Rock salt eats away at brick and mortar."],
  "faqs": [("Do you work in the townships around Lansdale?", "Yes, including Hatfield, Kulpsville, Towamencin, Montgomeryville and North Wales."),
           ("What's the most common repair on Lansdale homes?", "Chimneys and worn mortar on older brick homes, followed by front steps.")],
},
# ------------------------------------------------------------------ NORTH WALES
"masonry-contractor-north-wales-pa": {
  "feature": "North Wales",
  "local": ["North Wales is the oldest of the North Penn boroughs. It was incorporated in 1869 from land that had been part of Gwynedd Township, "
            "an area named by the Welsh settlers who arrived in the early 1700s.",
            "It grew up around its stop on the North Pennsylvania Railroad, and its tree-lined streets are still full of Victorian homes set close to "
            "the sidewalk, which puts front steps, stoops and chimneys on show."],
  "homes": [("Victorian brick homes", "1870s–1910s",
             "Soft brick, decorative chimneys and front stoops. Repointing in a mortar that suits the brick is the main job.", [RP, LM, CH]),
            ("Twins and smaller singles", "1890s–1930s",
             "Shared chimneys and front steps at the sidewalk. Chimney tops and steps are the usual repairs.", [CH, ST]),
            ("Postwar homes nearby", "1940s–1960s",
             "Brick and stone fronts in the neighborhoods around the borough. Steps and chimney crowns come up most.", [ST, CH])],
  "notes": ["Many older homes here were built with lime mortar. We check before repointing so the repair suits the brick.",
            "The borough is small and walkable, so front steps get a lot of use and a lot of salt. Sand or a gentle ice melt helps them last.",
            "On Victorian homes, joint shape matters as much as color. We match both, and test a patch first.",
            "Ask the borough whether your project needs a permit before rebuilding steps or a chimney."],
  "faqs": [("Do you work in Upper Gwynedd, Lower Gwynedd and Montgomeryville too?", "Yes. We work in North Wales and all the townships around it."),
           ("Will repointing change the look of my Victorian home?", "It shouldn't. We match the mortar color and joint shape, and let a test patch "
            "dry on your wall first.")],
},
# ------------------------------------------------------------------ AMBLER
"masonry-contractor-ambler-pa": {
  "feature": "Ambler",
  "local": ["Ambler's railroad station was called Wissahickon until 1869, when the railroad renamed it for Mary Ambler. She had nursed the injured "
            "after a deadly train wreck nearby in 1856. The town took the station's name and became a borough in the late 1880s.",
            "Its older streets mix brick and stone homes from the late 1800s and early 1900s. The townships around it, Lower Gwynedd, Upper Dublin and "
            "Whitpain, add everything from old stone houses to newer homes finished in stone veneer."],
  "homes": [("Historic brick and stone homes", "late 1800s–1930s",
             "Older homes in and around the borough, often built with lime mortar. Matching the original mortar is what makes a repair disappear.", [LM, RP]),
            ("Older stone houses", "1700s–1800s",
             "Stone homes in the surrounding townships. They need lime repointing and careful rebuilding of any loose sections.", [LM]),
            VENEER_NEW],
  "notes": ["For older stone homes, matching the original mortar is what makes a repair disappear.",
            "Around Ambler, many newer homes have stone veneer. If yours fails a moisture test, we start from the report and fix the cause.",
            "Chimneys on older homes take the most weather. A crown that hangs past the brick keeps water off the face.",
            "Ask your borough or township whether your project needs a permit."],
  "faqs": [("Do you work in Blue Bell, Fort Washington and Maple Glen?", "Yes. We work in Ambler and the townships around it."),
           ("Can you repair stone on an older Ambler home?", "Yes. We repoint in lime and rebuild loose sections with the original stone where it's sound.")],
},
# ------------------------------------------------------------------ SOUDERTON
"masonry-contractor-souderton-pa": {
  "feature": "Souderton",
  "local": ["Souderton takes its name from the Souder family. Henry O. Souder helped bring the railroad through town, and Souderton became a borough in 1887.",
            "Its brick homes date mostly from the railroad era onward. The farm country around it, toward Franconia and Harleysville, is full of "
            "fieldstone farmhouses and barns."],
  "homes": [("Brick homes in the borough", "1880s–1930s",
             "Brick twins and singles with chimneys and front steps. Chimney tops and worn mortar are the most common repairs.", [CH, RP, ST]),
            FARMHOUSE,
            ("Postwar and newer homes", "1950s–today",
             "Brick and stone fronts in the neighborhoods around town, some with stone veneer. Steps, chimney crowns and veneer checks come up most.", [ST, CH, VR])],
  "notes": ["Fieldstone farmhouses out toward Franconia are repointed in lime, with the joints matched to the original look.",
            "Brick in the older part of the borough is often soft. The mortar should never be harder than the brick.",
            "Telford is next door, so we're often working in both.",
            "Ask the borough or your township whether your project needs a permit."],
  "faqs": [("Do you work in Telford, Harleysville and Franconia?", "Yes. We work in Souderton and all around it."),
           ("Can you rebuild a stone wall on a farm property?", "We rebuild smaller garden and retaining walls. For very large walls, "
            "we can recommend a hardscaper we trust.")],
},
# ------------------------------------------------------------------ TELFORD
"masonry-contractor-telford-pa": {
  "feature": "Telford",
  "local": ["Telford sits in two counties. It began as two boroughs, Telford on the Bucks County "
            "side and West Telford in Montgomery County, which joined together in 1934.",
            "Its older center is brick, and newer neighborhoods have grown up around it on both sides of the county line."],
  "homes": [("Older brick homes", "1880s–1930s",
             "Brick homes near the old center, with chimneys and front steps. Chimney tops and repointing are the usual work.", [CH, RP, ST]),
            VENEER_NEW,
            ("Farmhouses nearby", "1700s–1800s",
             "Stone farmhouses in the townships around Telford. They need lime mortar and careful matching.", [LM])],
  "notes": ["Selling in Telford and the inspection flagged your chimney or stone? We can usually get you a written price within 48 hours.",
            "We work on both sides of the county line.",
            "Newer homes with stone should be checked at the bottom edge and below rooflines, where water most often gets trapped.",
            "Ask the borough whether your project needs a permit."],
  "faqs": [("Do you work on both sides of Telford?", "Yes, on the Montgomery County and Bucks County sides alike."),
           ("Do you work in Souderton, Sellersville and Perkasie too?", "Yes. They're all close by.")],
},
# ------------------------------------------------------------------ BUCKS COUNTY
"masonry-contractor-bucks-county-pa": {
  "local": ["Bucks County is one of Pennsylvania's three original counties, founded by William Penn in 1682. Its fieldstone farmhouses, barns "
            "and stone walls are a big part of its character.",
            "We work mostly in central and upper Bucks: Doylestown, Perkasie, Sellersville, Quakertown, Chalfont and the townships around them. "
            "That mix includes old stone, borough brick, and plenty of newer homes finished in stone veneer."],
  "homes": [FARMHOUSE,
            ("Borough brick", "1870s–1930s",
             "Brick homes in Doylestown, Perkasie, Sellersville and Quakertown, with chimneys and front steps. Repointing and chimney work are the usual jobs.", [RP, CH, ST]),
            VENEER_NEW],
  "notes": ["Some Bucks County boroughs have historic districts with review boards. Doylestown Borough's board looks at many exterior changes, so ask before work starts.",
            "Old stone in Bucks County was laid in lime. Repointing it in cement traps water and damages the stone.",
            "Stone veneer on newer homes is often checked with moisture tests when homes are sold here.",
            "We can provide mortar details, photos and a written description for any review or permit application."],
  "faqs": [("Which parts of Bucks County do you serve?", "Mostly central and upper Bucks County, including Doylestown, Perkasie, Sellersville, "
            "Quakertown, Chalfont and the townships around them."),
           ("Does masonry work in a Bucks County historic district need approval?", "Sometimes. Doylestown Borough, for example, has a Historic and "
            "Architectural Review Board. Ask your municipality before work starts. We can help with the details.")],
},
# ------------------------------------------------------------------ PERKASIE
"masonry-contractor-perkasie-pa": {
  "feature": "Perkasie",
  "local": ["Perkasie became a borough in 1879, when it had just 68 residents. It grew into a railroad town, and Menlo Park has had a carousel since the 1890s.",
            "In June 1988, a huge fire destroyed about 15 percent of the town, including many historic buildings. The borough still has several "
            "historic districts, and the stone homes in the hills around town are the kind of masonry that rewards careful work."],
  "homes": [("Borough brick homes", "1880s–1930s",
             "Brick twins and singles with chimneys and front porches or steps. Repointing and chimney repairs are the usual work.", [RP, CH, ST]),
            ("Stone homes in the hills", "1700s–1800s",
             "Fieldstone houses around town, laid in lime. They need lime repointing and matched joints.", [LM]),
            VENEER_NEW],
  "notes": ["We test mortar color on your wall before the full job, so the repair blends in.",
            "Perkasie has several historic districts. If your home is in one, ask the borough whether exterior work needs review.",
            "Older brick in the borough is often soft. The new mortar should never be harder than the brick.",
            "Ask the borough whether your project needs a permit."],
  "faqs": [("Do you work in Sellersville, Dublin and Hilltown?", "Yes. We work in Perkasie and all around it."),
           ("Can you match the old brick on my Perkasie home?", "Usually, yes. We reuse sound brick from the same wall where we can, "
            "and find close matches for the rest.")],
},
# ------------------------------------------------------------------ DOYLESTOWN
"masonry-contractor-doylestown-pa": {
  "feature": "Doylestown",
  "local": ["Doylestown has been the Bucks County seat since the early 1800s. It's known for Henry Chapman Mercer's concrete castles, Fonthill and "
            "the Mercer Museum, built in the early 1900s and among the earliest buildings made almost entirely of reinforced concrete.",
            "Around them, the borough's historic district is full of brick and stone buildings from the 1700s and 1800s, and the farmland around town "
            "in Buckingham, Plumstead and Doylestown Township has some of the finest old stone in the region."],
  "homes": [("Historic brick and stone in the borough", "1700s–1800s",
             "Older homes in the historic district, built with lime mortar. Repairs need to match the original materials.", [LM, RP, CH]),
            FARMHOUSE,
            VENEER_NEW],
  "notes": ["Doylestown Borough's Historic and Architectural Review Board (HARB) reviews many exterior changes in the historic district, and Borough Council issues the approval.",
            "Doylestown Township has its own separate review board. Check which one covers your property.",
            "HARB meets monthly, so ask early if your project might need review.",
            "We can provide mortar details, photos and a written description for your application."],
  "faqs": [("Do I need HARB approval to repoint my house?", "It depends on the property and the work. Ask the borough or township before work starts. "
            "Repairs that match the original materials are usually what the board wants to see."),
           ("Do you work in Buckingham, Chalfont and Furlong?", "Yes. We work in Doylestown and the townships around it.")],
},
# ------------------------------------------------------------------ LEHIGH COUNTY
"masonry-contractor-lehigh-county-pa": {
  "local": ["Lehigh County was formed in 1812, and its towns grew with the iron, cement and railroad industries of the Lehigh Valley.",
            "Emmaus started as a Moravian village in 1759 and became a borough in 1859. Its older streets, along with Macungie and west Allentown's "
            "twins, are full of brick from the late 1800s and early 1900s."],
  "homes": [("Twins and rowhomes", "1880s–1930s",
             "Brick twins and rowhomes in west Allentown and the boroughs. Chimneys and worn mortar are the usual repairs.", [CH, RP]),
            ("Borough homes in Emmaus and Macungie", "1800s–1930s",
             "Brick and stone homes, many built with lime mortar. The mortar should never be harder than the brick.", [LM, RP]),
            FARMHOUSE],
  "notes": ["In Lehigh County we take on larger repointing and chimney projects.",
            "Front steps on older twins take a beating from salt. Sand or a gentle ice melt helps them last much longer.",
            "Twins often share a chimney. We're happy to price the work for both owners as one job.",
            "Ask your borough or township whether your project needs a permit."],
  "faqs": [("Which parts of Lehigh County do you serve?", "Mostly Emmaus, Macungie and west Allentown, and the townships around them."),
           ("Do you take small jobs in Lehigh County?", "Because of the drive, we focus on larger repointing and chimney projects there. "
            "Text or call us, and we'll tell you honestly whether we're the right fit.")],
},
# ------------------------------------------------------------------ BERKS COUNTY
"masonry-contractor-berks-county-pa": {
  "local": ["Berks County is Pennsylvania German country, and it shows in the stone. The whole of Oley Township is listed on the National Register "
            "of Historic Places for its stone farmhouses, barns and outbuildings.",
            "Closer to us, Boyertown, laid out in 1835 and a borough since 1866, is just up the road from Linfield. Reading's brick rowhomes and the "
            "early 1900s brick and stone homes of Wyomissing round out the county."],
  "homes": [("Pennsylvania German stone farmhouses", "1700s–1800s",
             "Thick fieldstone walls laid in lime. They need lime repointing, never cement, and careful rebuilding of any loose sections.", [LM]),
            ("Brick rowhomes and twins", "1870s–1930s",
             "Brick homes in Reading, Boyertown and the boroughs, with chimneys and front steps. Chimney tops and repointing are the usual work.", [CH, RP, ST]),
            ("Early 1900s brick and stone homes", "1900s–1930s",
             "Larger homes with stone trim and decorative chimneys. Matching mortar color and joint shape matters most.", [RP, CH])],
  "notes": ["Reading's older rowhomes often share chimneys and party walls. We're happy to price shared work for both owners as one job.",
            "Boyertown is just up the road from Linfield. Across the rest of Berks, we take on larger repointing and chimney projects.",
            "Stone farmhouses in the Oley Valley are historic, so repairs should match the original materials.",
            "Ask your borough or township whether your project needs a permit."],
  "faqs": [("Do you work on stone farmhouses in the Oley Valley?", "Yes. We repoint in lime and match the joints to the original look. "
            "See [lime mortar for older homes](historic-lime-repointing.html)."),
           ("How far into Berks County do you go?", "Boyertown is just up the road. Across the rest of Berks, we take on larger repointing and "
            "chimney projects.")],
},
}
