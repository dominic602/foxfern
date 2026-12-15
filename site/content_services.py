"""In-depth content for the service pages: the homeowner's guide, options, hiring questions, care tips and FAQs.

build.py merges EXTRA into SERVICES by slug. Text may use [link text](page.html) and **bold**; nothing else is markup.
Keep it plain: short sentences, everyday words, and only claims we can stand behind.
"""

FIN_FAQ = ("Do you offer financing?",
           "Yes. We offer 0% financing for 24 months, with approved credit. Ask about it at your free inspection, "
           "and we'll explain the terms before you sign anything.")

EXTRA = {
# ------------------------------------------------------------------ CHIMNEY
"chimney-restoration": {
  "tool": "brick",
  "related": ["brick-repointing", "indoor-stone-fireplaces", "historic-lime-repointing"],
  "glance": [("Typical cost", "Crowns $1,800–$3,500"), ("Time on site", "Usually 1–3 days"),
             ("Built right, it lasts", "Decades"), ("Best season", "Spring to fall")],
  "intro": "Most chimney damage starts small at the top, where you can't see it from the yard. Here's what's going on up there, "
           "what your options are, and what to ask before you hire anyone.",
  "learn": [
    {"id": "how-chimneys-fail", "h": "How a chimney breaks down",
     "p": ["A chimney stands out in the weather on every side, with nothing to shelter it. Rain soaks into the crown, the mortar and the brick.",
           "In winter that water freezes and expands. Each freeze pushes the brick and mortar apart a little more. Southeastern Pennsylvania "
           "winters bounce above and below freezing again and again, so the damage adds up fast.",
           "That's why the top few feet usually go first. By the time you see a stain on the ceiling, water has often been getting in for a while."]},
    {"id": "crown-vs-cap", "h": "Crown or cap: what's the difference?",
     "p": ["People mix these up all the time, and they do different jobs.",
           "**The crown** is the slab of concrete or mortar that covers the top of the chimney, around the flue. It's the chimney's roof.",
           "**The cap** is the metal hood with a screen that sits over the flue opening. It keeps rain, leaves and animals out of the flue.",
           "Many crowns are just a thin layer of mortar smeared on top. Those crack within a few years. A crown built to last:"],
     "list": ["Is thick and solid, and slopes away from the flue so water runs off",
              "Hangs past the brick by about 2 inches, with a drip edge underneath so water falls clear instead of running down the face",
              "Has a small gap around the flue tile, so the flue can expand when it heats up without cracking the crown"]},
    {"id": "warning-signs", "h": "Warning signs, in plain English",
     "terms": [("Spalling", "Brick faces that flake, crumble or pop off. Water got inside the brick and froze."),
               ("Efflorescence", "White, chalky powder on the brick. It's salt left behind as water dries out, so it tells you water is moving through the chimney."),
               ("Flashing", "The metal that seals the gap where the chimney meets the roof. Good flashing has two parts: pieces woven into the shingles, "
                            "and counter-flashing set into the mortar joints and folded down over them. Tar or caulk alone is a short-term patch."),
               ("Open joints", "Gaps where mortar has washed out. Water goes straight into the chimney through them."),
               ("Leaning", "A chimney that tilts or pulls away from the house. Stop using the fireplace and have it looked at soon.")]},
    {"id": "mason-or-sweep", "h": "Mason or chimney sweep: who does what?",
     "p": ["We're masons. We repair the outside of the chimney: the crown, brick, mortar and the masonry side of the flashing. We don't sweep "
           "chimneys or install liners.",
           "Your chimney sweep cleans the flue, checks the inside and handles liners, dampers and caps. The national fire safety standard "
           "for chimneys (NFPA 211) calls for a yearly inspection, and a more detailed one when a home is sold.",
           "The two trades work best together. If your sweep's report flags the crown or brick, send it to us and we'll price the masonry. "
           "[Sweeps and inspectors can send jobs here](trade-partners.html)."]},
  ],
  "tip": "Before you call anyone, look at the top of your chimney with binoculars or your phone's zoom. Cracks in the crown, missing mortar and white stains are easy to spot.",
  "options": [
    ("Repair", "The chimney is mostly sound, with a few problems caught early.",
     "Seal small crown cracks, repoint the worst joints and redo the masonry side of the flashing."),
    ("Restore", "The brick is solid, but the mortar is worn and the crown is failing.",
     "A new crown that hangs past the brick, the whole chimney above the roof repointed, and new counter-flashing. This is the most common job on older homes."),
    ("Rebuild", "Bricks are loose, flaking badly, or the chimney leans.",
     "We take it down to solid brick, usually at the roofline, and lay it back up with new brick or the best of the old, then add a new crown."),
  ],
  "cost_drivers": ["How tall the chimney is and how steep the roof is", "How many bricks need replacing",
                   "Whether the flashing needs replacing at the same time"],
  "ask": ["Will the new crown hang past the brick, with a drip edge?", "Will you replace the counter-flashing, or just seal it?",
          "What mortar will you use, and will it match the color?", "Will you go up on the roof before you give me a price?",
          "Will I get photos of the finished work up top?"],
  "flags": ["A thin layer of mortar troweled over the old crown", "Roof tar or caulk smeared over cracks and flashing",
            "A shiny sealer that traps water in the brick", "A price given from the driveway, without going up"],
  "care": ["Have your chimney sweep inspect it once a year.", "Keep a cap with a screen on the flue.",
           "After big storms, check the top with binoculars.", "Watch the ceiling and attic near the chimney after heavy rain.",
           "Keep tree branches well away from the chimney.", "If you want a water repellent, use a breathable one made for masonry, and only after repairs have cured."],
  "faqs_more": [
    ("Why is my chimney leaking?", "Leaks usually come from one of four places: a cracked crown, failed flashing, worn mortar or soft brick "
     "soaking up water, or a missing cap. We find which one it is before we price anything, so you only pay to fix the real cause."),
    ("How long does chimney repair take?", "Most crowns and repointing jobs take one to three days on site. Rebuilds take longer. Rain and cold "
     "can add a day or two, because fresh mortar has to cure properly."),
    ("Can you repair a chimney in winter?", "Small repairs, yes, on mild days. Mortar needs to stay above about 40°F while it cures, so bigger "
     "rebuilds are best done from spring to fall."),
    ("Does homeowners insurance cover chimney repair?", "Sometimes, when the damage is sudden, like a storm, a lightning strike or a fallen "
     "tree. Normal wear usually isn't covered. We give you photos and a written description you can share with your insurer."),
    ("Is a leaning chimney dangerous?", "It can be. A leaning chimney can keep moving, and loose brick can fall. Stop using the fireplace, "
     "keep people away from that side of the house, and have it looked at soon."),
  ],
},
# ------------------------------------------------------------------ REPOINTING
"brick-repointing": {
  "related": ["chimney-restoration", "historic-lime-repointing", "lintel-repair"],
  "tool": "jointer",
  "glance": [("Typical cost", "$10–$18 per sq ft"), ("Done right, it lasts", "Often 30 years or more"),
             ("Time on site", "Days to a few weeks"), ("Best season", "Spring to fall")],
  "intro": "Repointing is one of the best things you can do for a brick house, and one of the easiest to get wrong. "
           "This guide explains how it works, so you can tell a good job from a quick one.",
  "learn": [
    {"id": "why-mortar-wears", "h": "Why mortar wears out (and why that's a good thing)",
     "p": ["Mortar is meant to be the weak link in a brick wall. It's softer than the brick on purpose, so water and movement work through "
           "the joints instead of the bricks.",
           "Over the years, rain and frost wear the mortar back. Once the joints sink in, water sits on the little ledges they leave and soaks "
           "into the wall.",
           "Repointing means cutting out the worn mortar and packing in new. Mortar is cheap to replace. Brick isn't, and old brick can be "
           "almost impossible to match. Repointing on time protects the part of the wall you want to keep."]},
    {"id": "terms", "h": "Repointing, tuckpointing, parging: what the words mean",
     "terms": [("Repointing", "Removing worn mortar from the joints and replacing it. This is what most brick homes need."),
               ("Tuckpointing", "Strictly, an old decorative finish: mortar colored to match the brick, with a thin raised line of a contrasting color "
                                "to make the joints look very fine. Today most people say tuckpointing when they mean repointing."),
               ("Pointing", "The same as repointing, the word many British and older American sources use."),
               ("Parging", "A thin coat of mortar spread over a foundation wall. It isn't repointing."),
               ("Smear or slurry jobs", "Mortar wiped over the joints and the brick faces. It looks messy, traps water and falls off. Avoid it.")]},
    {"id": "how-deep", "h": "How deep is deep enough?",
     "p": ["This is where a lot of repointing jobs fail. The National Park Service's guide to repointing (Preservation Brief 2) recommends "
           "raking the joints out to two to two-and-a-half times their width. On a typical 3/8-inch joint, that's about 3/4 of an inch "
           "to an inch, or deeper if the mortar behind is still loose.",
           "A thin skim of new mortar over old, crumbly mortar pops out within a few winters.",
           "Deep joints are filled in layers about 1/4 inch thick. Each layer firms up before the next goes in, so the whole joint cures solid "
           "with no hollow spots."]},
    {"id": "mortar-types", "h": "Mortar types, explained",
     "p": ["Mortar comes in standard types, named M, S, N and O, from hardest to softest. Harder isn't better. The rule masons follow is simple: "
           "**new mortar should never be harder than the brick, or harder than the mortar that was there before.**",
           "Most homes with modern brick do well with Type N. Type S is stronger and is mainly for walls below ground or carrying heavy loads. "
           "Homes built before about 1940 usually need a softer lime mortar. See [lime mortar for older homes](historic-lime-repointing.html)."]},
    {"id": "matching", "h": "Matching color and joint shape",
     "p": ["Mortar color comes mostly from the sand, plus the lime or cement in the mix. We make test batches and let them dry on your wall, "
           "because wet mortar always looks darker than it will once it dries.",
           "Joint shape matters as much as color. Common shapes are concave (a rounded groove), flush, weathered (sloped to shed water), and "
           "raked (set back from the face). We match the shape on the rest of your house, so the repair blends in."]},
  ],
  "tip": "Try the key test: scratch a joint with a house key. If it turns to sand easily, or the joints sit back more than about 1/4 inch from the brick face, it's time to look at repointing.",
  "options": [
    ("Spot repoint", "Most of the wall is solid, with trouble in a few areas.",
     "We repoint the worst spots: often under windows, near downspouts and at the tops of walls, with mortar matched to the rest."),
    ("Full wall", "Wear is spread across one side of the house.",
     "One wall is repointed top to bottom, so the joints match and weather evenly."),
    ("Whole house", "Mortar is worn all over, and some bricks are damaged.",
     "Every wall repointed, with cracked or flaking bricks swapped for matching ones."),
  ],
  "cost_drivers": ["How much of the wall needs work, and how high it goes", "How hard the old mortar is to remove",
                   "Matching an unusual color or joint shape"],
  "ask": ["How deep will you rake out the joints?", "Which mortar type will you use, and why that one?", "Can I see a dried test patch before you start?",
          "How will you match the shape of my joints?", "How will you keep the new mortar damp while it cures?"],
  "flags": ["Mortar smeared over the joints and onto the brick faces", "Grinder cuts that widen the joints or chip brick edges",
            "Hard Type S mortar on every house, no matter its age", "Caulk or sealant squeezed into the joints",
            "High-pressure washing of old brick"],
  "care": ["Keep gutters clear and downspouts connected. Overflowing gutters wash out mortar fast.",
           "Keep soil and mulch below the bottom row of brick, so the wall can dry out.", "Point sprinklers away from brick walls.",
           "Don't paint or seal brick with coatings that trap moisture.", "Check the joints every few years, especially high up and near the chimney."],
  "faqs_more": [
    ("How do I know if my brick needs repointing?", "Look for joints sitting back from the brick face, mortar that crumbles when you scratch it, "
     "gaps you can see light or dirt through, loose bricks, and damp patches on inside walls."),
    ("Can you repoint just part of a wall?", "Yes. If the damage is in one area, we repoint that area and match it to the rest. If most of the wall "
     "is worn, doing the whole wall looks better and lasts longer."),
    ("Will the new mortar look different at first?", "A little brighter for the first few months, until it weathers. We choose the match for "
     "how it will look once it's dry and settled in."),
    ("Will repointing fix the cracks above my windows?", "Not if a rusting steel lintel is causing them. Rust swells and pushes the brick up, "
     "so the joints crack again. Those openings need [lintel repair](lintel-repair.html) first, then the joints can be repointed."),
    ("Is repointing messy?", "Cutting out the old mortar is dusty. We cover windows, plants and walkways, and clean up at the end of every day."),
    ("Do you repoint stone foundations?", "Yes, inside and out. Most old fieldstone foundations here were built with lime mortar, so we repoint "
     "them with lime too. See [lime mortar for older homes](historic-lime-repointing.html)."),
  ],
},
# ------------------------------------------------------------------ LIME
"historic-lime-repointing": {
  "related": ["brick-repointing", "lintel-repair", "chimney-restoration"],
  "tool": "lime",
  "glance": [("Typical cost", "$18–$30 per sq ft"), ("Right for", "Homes built before about 1940"),
             ("Built right, it lasts", "Decades, and it can always be redone"), ("Best season", "Late spring to early fall")],
  "intro": "Old brick and fieldstone homes were built with lime mortar, and they need it to stay healthy. "
           "Here's why, and how to tell if your house is one of them.",
  "learn": [
    {"id": "why-lime", "h": "Why old houses were built with lime",
     "p": ["Before modern cement became common in the early 1900s, mortar was made of lime and sand. It sets slowly, stays a little flexible, "
           "and lets moisture dry out through the joints.",
           "Old brick was fired at lower temperatures, so it's softer and more porous than brick made today. These walls were designed to work "
           "as a team: the soft mortar takes the wear, and the brick lasts."]},
    {"id": "cement-damage", "h": "What hard cement does to old brick",
     "p": ["Modern cement mortar is harder than old brick, and it doesn't let water out as easily. When it's used to repoint an old wall, "
           "two things happen:"],
     "list": ["Moisture can't escape through the joints, so it leaves through the faces of the bricks. Salt and frost go with it, and the faces flake off.",
              "When the wall moves with the seasons, the hard mortar doesn't give, so the brick cracks instead."],
     "p2": ["You can see it on houses all over Southeastern Pennsylvania: gray patch jobs with crumbling brick right next to them. "
            "The damage can take years to show, which is why it keeps happening."]},
    {"id": "nhl-vs-putty", "h": "The two main kinds of lime mortar",
     "terms": [("Natural hydraulic lime (NHL)", "Lime that sets partly by reacting with water, so it cures more reliably in our damp climate. "
                                                 "It comes in grades (NHL 2, 3.5 and 5) that get stronger as the number goes up."),
               ("Lime putty", "Lime that hardens only by slowly taking in carbon dioxide from the air. It's the softest and slowest option, and suits very soft brick "
                              "and some indoor work."),
               ("Which one?", "We choose based on how soft your brick is, how exposed the wall is, and what the original mortar was made of.")]},
    {"id": "fieldstone", "h": "Fieldstone homes and stone foundations",
     "p": ["Many old Pennsylvania farmhouses and foundations are built of fieldstone, with wide, uneven joints. Repointing them in cement traps "
           "water inside the wall, and in a basement that can mean damp walls that never dry.",
           "Lime lets the wall breathe. We finish the joints flush with the stone or slightly back, and brush them to show the sand, "
           "the way they were done originally. Raised, ribbon-style joints look out of place and hold water, so we don't use them."]},
    {"id": "historic-districts", "h": "Homes in historic districts",
     "p": ["Some boroughs, including Doylestown, have historic review boards that look at exterior changes visible from the street. "
           "Repairs that match the original materials are usually what they want to see.",
           "Check with your borough before work starts. We can provide mortar details, photos and a written description for your application."]},
  ],
  "tip": "Not sure when your house was built? Your county's property records usually list the year. If it says before 1940, or the walls are fieldstone, plan on lime.",
  "options": [
    ("Repair", "Old cement patches are damaging the brick in a few spots.",
     "We carefully cut out the hard patches and repoint those areas in matching lime mortar."),
    ("Restore", "Mortar is worn across a wall or the whole house.",
     "Full lime repointing, with badly damaged bricks or stones replaced by matching salvaged ones."),
    ("Rebuild", "A section is bulging, loose or falling apart.",
     "We take the section down and rebuild it in lime, reusing the original brick or stone wherever it's sound."),
  ],
  "cost_drivers": ["How much hard cement has to come out first", "Whether the wall is brick or fieldstone",
                   "How much protection the curing mortar needs from sun and weather"],
  "ask": ["What was my original mortar made of, and how did you check?", "Which lime will you use, and why?",
          "How will you remove cement patches without damaging the brick?", "How will you protect the new mortar from sun, rain and frost?",
          "Can I see a cured test patch first?"],
  "flags": ["\"Lime is too weak, Type S is better\" for a house built before 1940", "Power grinders run along soft old brick",
            "Raised ribbon joints on a fieldstone wall", "Waterproof sealers on old masonry", "Lime work started late in the fall with no frost protection"],
  "care": ["Keep gutters and downspouts working. Splashing water is old masonry's worst enemy.", "Slope the soil away from the house, and keep mulch off the stone.",
           "Skip paint and sealers on old masonry. If it's painted already, use breathable limewash or mineral paint next time.",
           "Expect a little wear in the most exposed spots over the years, and touch it up early.", "Never pressure wash old brick or stone."],
  "faqs_more": [
    ("How long does lime mortar take to cure?", "It firms up over a few days, but it keeps hardening for months. We keep it damp and shaded for "
     "the first several days, and protect it from frost."),
    ("Does lime repointing cost more?", "Usually, yes. It's slower handwork, and the curing takes care. But it protects old brick and stone that "
     "can't be replaced."),
    ("Can lime mortar be used on newer homes?", "It can, but modern brick usually pairs best with a modern mortar. We match the mortar to the "
     "brick and the age of the house."),
    ("What color will the mortar be?", "Lime mortar gets its color from the sand. Old mortar around here is often a warm buff or cream. "
     "We match it to what's on your house."),
    ("Will my borough need to approve the work?", "Only in some historic districts. Ask your borough office. We can provide what they need."),
  ],
},
# ------------------------------------------------------------------ STONE VENEER
"stone-veneer": {
  "tool": "stone",
  "glance": [("Typical cost", "$22–$40 per sq ft"), ("Kinds", "Natural, thin natural and manufactured"),
             ("The key", "Drainage and flashing behind the stone"), ("Best season", "Spring to fall outside, indoors any time")],
  "intro": "Stone veneer can make a house. Installed without drainage, it can also rot the wall behind it. "
           "Here's what separates a stone wall that lasts from one that fails a moisture test ten years later.",
  "learn": [
    {"id": "kinds-of-stone", "h": "Natural, thin or manufactured stone?",
     "terms": [("Full natural stone", "Real stone, usually 3 to 5 inches thick. It's heavy, so it sits on a ledge or footing and is tied to the house. "
                                      "The most authentic look, and it lasts as long as the stone does."),
               ("Thin natural stone", "Real stone sawn to about an inch thick. It's light enough to be stuck to the wall, like manufactured stone, "
                                      "with the look of the real thing."),
               ("Manufactured stone", "Concrete cast and colored to look like stone. It's the lightest and usually the least expensive. Quality varies "
                                      "a lot between brands.")],
     "p2": ["All three need the same thing behind them: a way for water to get out."]},
    {"id": "behind-the-stone", "h": "What's behind the stone matters most",
     "p": ["Stone and mortar aren't waterproof. Some water always gets behind veneer. A wall built right gives that water a way out. "
           "Here are the layers, from the house out:"],
     "list": ["**Two layers of weather barrier**, overlapped like shingles so water runs down and out. The building code calls for the "
              "equivalent of two layers behind adhered stone on wood sheathing.",
              "**A drainage gap or mat**, so water has a path down instead of soaking into the barrier",
              "**Metal lath** fastened through to the framing, to hold the mortar",
              "**A scratch coat** of mortar, then each stone set in a full bed of mortar",
              "**A weep screed** at the bottom, a metal strip that lets water out. It belongs at least 4 inches above soil and 2 inches above paving.",
              "**Flashing** above windows and doors, and kick-out flashing where a roof edge meets the wall"]},
    {"id": "why-tests-fail", "h": "Why so many homes here fail moisture tests",
     "p": ["A lot of homes built in our area since the 1990s got manufactured stone without a drainage gap, a weep screed or kick-out flashing. "
           "Water gets in, can't get out, and the wood sheathing behind the stone slowly rots.",
           "That's why moisture testing is common when homes with stone are sold here. If yours has already failed a test, see "
           "[stone veneer repair](stone-veneer-repair.html)."]},
    {"id": "indoor-stone", "h": "Fireplaces and indoor stone",
     "p": ["Indoor stone doesn't face the weather, but it still needs the right base, like cement board or lath on a solid wall, "
           "and a wall that can carry the weight.",
           "Around fireplaces, the stone has to keep the clearances the fireplace maker and the building code require. Indoor work is a good "
           "winter project, and often easier to schedule."]},
  ],
  "options_head": ("Three common projects", "Tell us what you have in mind, and we'll price it in writing, with photos of every hidden layer as we build."),
  "tip": "Walk around any house with stone and look at the bottom edge. If the stone runs right into the soil, mulch or patio, there's nowhere for water to get out.",
  "options": [
    ("Accent", "You want stone on part of the house.",
     "A stone base along the foundation, or around the front entry, often 2 to 4 feet high."),
    ("Full front", "You want the whole front of the house in stone.",
     "The full front wall, with flashing at every window, door and roofline."),
    ("Indoors", "You want a stone fireplace or feature wall.",
     "Natural or manufactured stone on a fireplace surround or an indoor wall."),
  ],
  "cost_drivers": ["Natural or manufactured stone", "How many windows, doors and corners the wall has",
                   "Whether old siding has to come off and the wall needs repairs first"],
  "ask": ["How many layers of weather barrier, and is there a drainage gap?", "Where will the weep screed go, and how high above the ground?",
          "Will you put kick-out flashing where roof edges meet the wall?", "Natural or manufactured stone: which suits my wall, and why?",
          "Will I get photos of every layer before the stone covers it?"],
  "flags": ["Stone running into soil, mulch or the patio", "No flashing where a roof edge meets the stone",
            "Stone butted tight against window frames, with no sealant joint", "Lath stapled only to the sheathing, not fastened into the framing",
            "One layer of paper behind the stone"],
  "care": ["Keep soil, mulch and pavers below the weep screed.", "Keep gutters clean and downspouts pointed away from the stone.",
           "Check the sealant around windows and doors every few years.", "Clean stone with a soft brush and water, never a pressure washer.",
           "Keep de-icing salt away from the bottom of stone walls."],
  "faqs_more": [
    ("Which is better, natural or manufactured stone?", "Neither is best for every house. Natural stone lasts as long as the stone and can be reused. "
     "Manufactured stone is lighter and costs less. Both need the same drainage behind them."),
    ("How long does a stone veneer job take?", "It depends on the size of the wall and the number of windows and corners. You get a schedule "
     "along with your written price."),
    ("Do I need a permit?", "Many townships require one for exterior wall work. Check with yours, and we'll give you the details they ask for."),
    ("Can stone go on a concrete or block foundation?", "Yes. Clean, unpainted concrete or block can take stone over a scratch coat. Painted or "
     "sealed walls need lath first, so the mortar has something to grip."),
    ("Can you match the stone already on my house?", "Often, yes, by finding the same stone or blending close matches. We'll bring samples to "
     "hold up against your wall."),
  ],
},
# ------------------------------------------------------------------ VENEER REPAIR
"stone-veneer-repair": {
  "related": ["stone-veneer", "lintel-repair", "brick-repointing"],
  "tool": "flashing",
  "glance": [("Typical cost", "$35–$60 per sq ft"), ("Written price", "We aim for 48 hours"),
             ("First step", "We start from your moisture report"), ("Best season", "Any time the weather allows")],
  "intro": "A failed moisture test is stressful, especially in the middle of a home sale. It's also fixable. "
           "Here's what the test means, where the water is coming from, and how the repair works.",
  "learn": [
    {"id": "moisture-test", "h": "What a moisture test actually measures",
     "p": ["Most tests here are probe tests. The tester drills small holes through the stone or mortar joints into the wood sheathing behind it. "
           "Probes measure how wet the wood is and whether it has gone soft. The holes are sealed afterward.",
           "The report shows a reading for each hole, often on a photo or a sketch of the house. High readings mean wet wood. Notes about "
           "soft wood mean decay has started. Handheld scanners that don't drill can only hint at surface moisture, and can't tell you what "
           "is happening behind the stone."]},
    {"id": "where-water-gets-in", "h": "Where the water gets in",
     "p": ["Wet readings usually cluster in the same handful of places:"],
     "list": ["**Where a roof edge meets the wall**, without kick-out flashing to send water into the gutter",
              "**Below windows**, especially at the lower corners, and above them where head flashing is missing",
              "**The bottom of the wall**, where stone runs into the soil or patio with no weep screed",
              "**Around decks**, where the deck attaches to the house",
              "**Around pipes, vents, lights and hose taps** that pass through the wall"]},
    {"id": "targeted-or-full", "h": "Targeted repair or full remediation?",
     "p": ["If the wet readings are in a few spots, like under one roofline, we can usually open just those areas. We replace the wet wood, "
           "rebuild the layers properly, tie them into the old ones, and put the stone back.",
           "If high readings are spread across whole walls, taking all the stone off and rebuilding it is often the more reliable fix. "
           "Either way, you should see the readings and photos before anyone decides."]},
    {"id": "opening-the-wall", "h": "What happens when we open the wall",
     "p": ["We photograph every stage. Wet or soft sheathing is cut out and replaced. If we find damage to the framing, we stop and show you before going further.",
           "Then the wall gets built the way it should have been: two layers of weather barrier, a drainage gap, flashing, a weep screed, "
           "lath and a scratch coat. Then the stone goes back on.",
           "After the repair, it's smart to have your moisture tester check the area again, so you have proof it's dry."]},
    {"id": "home-sales", "h": "Buying or selling with a failed test",
     "p": ["Timing matters in a sale. We aim to get you a written price within 48 hours of seeing the house, so buyer and seller have a real "
           "number to negotiate with. We're used to working with home inspectors, moisture testers and realtors. "
           "[See how we work with the trades](trade-partners.html)."]},
  ],
  "options_head": ("How big is the repair?", "The readings decide it. You'll see the numbers and photos with your written options before anything is chosen."),
  "tip": "Ask your moisture tester for the full report, with photos showing where each hole was drilled. It saves time and helps us give you an accurate price.",
  "options": [
    ("Targeted repair", "Wet readings are in a few spots.",
     "We open those areas only, fix the cause, replace wet wood and rebuild them properly."),
    ("One wall", "One side of the house has most of the high readings.",
     "That wall comes down to the sheathing and is rebuilt with drainage and flashing."),
    ("Full remediation", "High readings are spread around the house.",
     "All the stone comes off, damaged wood is replaced, and every wall is rebuilt the right way."),
  ],
  "cost_drivers": ["How much wet wood is behind the stone", "Whether your stone can be reused or needs matching",
                   "How many windows, rooflines and decks are involved"],
  "ask": ["Will you work from my moisture report?", "What happens if the sheathing or framing is rotted?",
          "Will you add kick-out flashing, a weep screed and a drainage gap?", "Can my stone be reused?",
          "Will I get photos of every area you open?", "Should we have it tested again afterward?"],
  "flags": ["Sealing or caulking the bottom of the stone to \"keep water out\". That traps it in.",
            "Patching the test holes without opening the wall", "No photos of what was found behind the stone",
            "Spraying a sealer over the stone as the fix"],
  "care": ["Keep soil and mulch below the bottom edge of the stone.", "Keep gutters and downspouts flowing, especially near rooflines.",
           "Check the sealant around windows every few years.", "Think about a follow-up moisture test a year or two after the repair."],
  "faqs_more": [
    ("What do the numbers on my moisture report mean?", "Each tester uses their own scale, and the report should explain it. In general, higher "
     "numbers mean wetter wood, and notes about soft wood mean decay has started. We'll go through it with you."),
    ("Is wet sheathing an emergency?", "Not usually overnight, but it gets worse with time. Wet wood can rot and grow mold, so the sooner it's "
     "fixed, the smaller the repair."),
    ("Can I just seal the stone?", "No. Sealers don't fix missing flashing or a blocked bottom edge, and they can trap even more water behind the stone."),
    ("Does homeowners insurance cover it?", "Usually not, because it comes from how the wall was built and from slow, long-term leaks. "
     "Check your own policy to be sure."),
  ],
},
# ------------------------------------------------------------------ STEPS
"steps-stoops-walls": {
  "tool": "level",
  "glance": [("Typical cost", "$500–$1,000 per step"), ("The key", "A footing below the frost line"),
             ("Built right, it lasts", "Decades"), ("Best season", "Spring to fall")],
  "intro": "Front steps take more abuse than any other masonry on your house: frost, salt, water and every footstep. "
           "Here's why they crack, and what makes a set of steps last.",
  "learn": [
    {"id": "why-steps-crack", "h": "Why steps crack and pull away from the house",
     "p": ["The usual cause is frost. Water in the soil under the steps freezes, expands and lifts them a little. When it thaws, they settle back, "
           "but never quite where they were. Winter after winter, cracks open and the steps tilt.",
           "Many older stoops were built on a thin slab or just on fill. Steps can also pull away from the house because they sit on their own "
           "base, separate from the house foundation.",
           "The fix is a footing that goes below the frost line, where the ground doesn't freeze. Around here that's often about three feet deep. "
           "Your township sets the exact depth."]},
    {"id": "water-and-salt", "h": "Water and salt: the slow damage",
     "p": ["Treads should tilt forward very slightly, about 1/8 inch per foot, so rain runs off. Flat treads hold puddles that freeze. "
           "Treads that tilt back send water toward your house.",
           "Rock salt and many ice melts eat away at mortar, brick and concrete. For traction, use sand. If you need to melt ice, a calcium "
           "magnesium acetate (CMA) product is much gentler on masonry."]},
    {"id": "materials", "h": "Choosing brick or stone for steps",
     "terms": [("Paver brick", "Brick made to be walked on and to survive freezing when wet. Ordinary wall brick on a tread will flake apart."),
               ("Pennsylvania bluestone", "A dense local stone that makes durable treads. A textured finish gives better grip when wet."),
               ("Fieldstone and flagstone", "Natural stone for a rustic look, set on a solid base."),
               ("Matching your house", "We match the brick or stone to your home, and reuse good brick from the old steps when we can.")]},
    {"id": "safety", "h": "Safe steps",
     "p": ["Steps should have even risers, so no step catches a foot. Under the residential building code, a run of four or more risers needs a "
           "handrail. Your township sets the exact rules, and we build to them."]},
    {"id": "walls", "h": "Garden and retaining walls",
     "p": ["A retaining wall holds back soil, and wet soil is heavy. Without drainage behind it, water pressure builds up and pushes the wall out.",
           "A wall that lasts has gravel behind it, a drain pipe at the bottom, and a way for water to get out. Freestanding garden walls need "
           "footings below the frost line and a cap that sheds water.",
           "Walls holding back more than about four feet of soil usually need an engineer's design. Check with your township before planning a tall wall."]},
  ],
  "tip": "Lay a level across a tread after rain. If water pools, or runs toward the house, the step will keep getting damaged until the pitch is fixed.",
  "options": [
    ("Repair", "The base is solid, but bricks or treads are loose.",
     "We reset loose brick or stone, repoint the joints and replace damaged pieces."),
    ("Restore", "The core of the steps is sound, but the surface is worn out.",
     "New treads and facing over the sound base, pitched so water runs off."),
    ("Rebuild", "The steps have sunk, cracked through or pulled away from the house.",
     "We take them out to the ground and rebuild on a new footing below the frost line."),
  ],
  "cost_drivers": ["How many steps, and how wide", "Brick, bluestone or fieldstone",
                   "Whether the old steps have to be broken out and a new footing poured"],
  "ask": ["How deep will the footing go?", "Is the brick or stone made for treads?", "How will water drain off the steps?",
          "Will the risers be even, and is a handrail needed?", "How long before we can use the steps?"],
  "flags": ["New brick laid over a cracked base that's still moving", "Treads that are flat or tilt toward the house",
            "Ordinary wall brick used on treads", "A retaining wall with no drainage behind it"],
  "care": ["Use sand for grip, or a CMA ice melt, instead of rock salt.", "Shovel with a plastic-edged shovel.",
           "Don't let downspouts empty onto the steps.", "Fill open joints early, before water gets in and freezes."],
  "faqs_more": [
    ("Why do my steps keep cracking every winter?", "Almost always it's water and frost. Either the base isn't below the frost line, or water "
     "is soaking in through open joints and freezing. We fix the cause, not just the cracks."),
    ("Can you fix my steps without replacing them?", "Often, if the base underneath is solid. We check that first. If the base is moving, a "
     "surface repair won't last."),
    ("How soon can we use new steps?", "Usually light foot traffic after a few days. Mortar keeps getting stronger for weeks, and we'll tell you "
     "exactly when it's safe."),
    ("Do I need a permit to rebuild my steps?", "Some townships require one. Check with yours. We build to the code either way."),
  ],
},
# ------------------------------------------------------------------ INDOOR STONE FIREPLACES
"indoor-stone-fireplaces": {
  "tool": "fireplace",
  "related": ["chimney-restoration", "stone-veneer", "historic-lime-repointing"],
  "glance": [("Typical cost", "Surrounds $2,500–$10,000"), ("Time on site", "Usually 2–4 days"),
             ("Built right, it lasts", "Decades"), ("Best season", "Any time: it's indoors")],
  "intro": "A stone fireplace is the one piece of masonry you look at every day. Here's what goes into a good one, the safety rules "
           "that apply, and how to choose between natural and manufactured stone.",
  "learn": [
    {"id": "what-goes-behind", "h": "What goes behind the stone",
     "p": ["Stone is heavy, so what it's stuck to matters as much as the stone itself.",
           "**Bare brick or block** that's clean and unpainted can take stone directly. The mortar grips the rough surface.",
           "**Painted, sealed or smooth surfaces** need metal lath fastened over them and a scratch coat of mortar first. Manufactured stone "
           "makers call for a clean surface the mortar can bond to, and the lath and scratch coat give the stone one.",
           "**Framed walls** around the fireplace need a backing rated for the weight. Full-size natural stone is heavy enough that it may "
           "need a ledge or footing to sit on. We check all of this before we price the job."]},
    {"id": "heat-and-clearances", "h": "Heat, the hearth, and how close wood can be",
     "p": ["A fireplace has to be safe before it's pretty. Pennsylvania's building code is based on the International Residential Code, "
           "and it sets a few rules for masonry fireplaces:"],
     "list": ["**The hearth extension** in front of the opening has to reach at least 16 inches out and 8 inches past each side. "
              "If the opening is 6 square feet or bigger, that grows to 20 inches out and 12 inches to each side.",
              "**Wood trim and other things that can burn** must stay at least 6 inches from the opening. Within 12 inches, trim can stick "
              "out no more than 1/8 inch for every inch it is from the opening.",
              "**The firebox** is lined with firebrick, laid in refractory mortar made for high heat. Ordinary mortar breaks down in a firebox."],
     "p2": ["Factory-built fireboxes, gas inserts and stoves follow their maker's own clearance rules instead. Your township has the final "
            "word on permits and inspections, so we check with them before we start."]},
    {"id": "natural-or-manufactured", "h": "Natural or manufactured stone?",
     "p": ["Both can look great. The differences are weight, cost and how the stone is made."],
     "terms": [("Natural thin stone", "Real stone, sawn to about 1 to 1½ inches thick so it can go on a wall. Every piece is one of a kind, and it costs more."),
               ("Full-size natural stone", "Whole stones, 4 inches or more deep. The classic old Pennsylvania look. It's heavy and needs solid support underneath."),
               ("Manufactured stone", "Cast concrete, colored to look like stone. Lighter, less costly, and made in many shapes and colors. A deep chip can show the plain concrete underneath."),
               ("Grout joints or dry-stack", "Stone can be set with mortar joints you can see, or fitted tight with almost none showing. "
                                             "Dry-stack looks clean and modern, but it costs more because each stone is cut to fit.")]},
    {"id": "older-fireplaces", "h": "Old stone fireplaces in older homes",
     "p": ["Many farmhouses in Montgomery, Bucks and Berks County have big stone fireplaces from the 1700s and 1800s. Some were built "
           "as cooking hearths, wide enough to walk into.",
           "These were laid in soft lime mortar. Patching them with hard cement mortar can damage soft old stone and brick, so we repair "
           "them the way they were built. Our [lime repointing guide](historic-lime-repointing.html) explains why.",
           "Before anyone lights a fire in an old fireplace that hasn't been used in years, have a chimney sweep inspect the flue. "
           "The stone can look fine while the flue needs work. If the chimney itself needs masonry work, see [chimney repair](chimney-restoration.html)."]},
  ],
  "tip": "Measure your hearth. If it reaches less than 16 inches out in front of the opening, it's shorter than today's code asks for, "
         "and that's worth fixing while the stone is being redone.",
  "options_head": ("Three kinds of fireplace projects", "Tell us what you have in mind. You'll get a firm written price, with stone samples to see in your own room."),
  "options": [
    ("Repair", "The stone is sound, with a few loose stones, cracked joints or a damaged hearth.",
     "Reset the loose stones, repoint the joints in a matching mortar, and repair or replace the hearth."),
    ("Reface", "The fireplace works fine, but the brick looks dated or has been painted.",
     "Cover the old surround with natural or manufactured stone, with lath where it's needed, and add a new hearth or mantel ledge if you like."),
    ("Build new", "You're adding an insert, stove or factory-built firebox, or opening up an old fireplace.",
     "Build the stone surround, hearth and wall around it, to code and to the maker's clearances."),
  ],
  "cost_drivers": ["How many square feet of stone, and how high it goes", "Natural or manufactured stone, and grout joints or dry-stack",
                   "Whether the wall needs lath or new backing first", "A new hearth, raised hearth or stone mantel ledge"],
  "ask": ["What will the stone be attached to, and will it need lath?", "Will the hearth meet code for my opening size?",
          "How will you protect my floors and keep the dust down?", "Can I see samples of the stone and the mortar color?",
          "Who handles the insert, gas line or liner, and how will you work around them?"],
  "flags": ["Stone stuck straight onto painted brick", "A wood mantel or trim set right at the edge of the opening",
            "Ordinary mortar used inside the firebox", "No mention of permits for a new fireplace, insert or stove"],
  "care": ["Have your chimney sweep inspect the fireplace and flue once a year.", "Burn dry, seasoned wood. Wet wood makes more soot and creosote.",
           "Clean the stone with water and a soft brush. Skip acid cleaners and wire brushes.", "Keep the screen or doors closed while a fire burns.",
           "Ask before hanging a TV or heavy decor on the stone. It needs the right anchors, away from the heat.",
           "Watch for loose stones or cracked joints near the opening, where the heat is highest."],
  "faqs_more": [
    ("How much does a stone fireplace cost?", "Most stone surrounds land between $2,500 and $10,000, depending on the size, the stone you pick and "
     "what's behind it. A small refacing with manufactured stone is at the low end, and floor-to-ceiling natural stone is at the high end. "
     "The free inspection gets you a firm written price."),
    ("Can you put stone over painted brick?", "Yes, with the right prep. Paint stops mortar from gripping, so we fasten metal lath over the brick "
     "and put on a scratch coat of mortar. The stone goes on that."),
    ("Can you build a stone surround for a gas insert?", "Yes. Your hearth dealer installs the insert and gas line. We build the stone around it, "
     "keeping to the insert maker's clearances."),
    ("Do I need a permit?", "It depends on the job and your township. A new fireplace, insert or stove usually needs one. We check with your "
     "township before we start."),
    ("Can you match the stone on the outside of my house?", "Often, yes. Many homes around here have fieldstone, and we can find natural or "
     "manufactured stone that's a close match. We'll bring samples."),
    ("Will it be messy?", "Cutting stone makes dust, so we cut outside when we can, cover your floors and furniture, and clean up at the end of each day."),
  ],
},
# ------------------------------------------------------------------ LINTELS (search-only page, not in the menu)
"lintel-repair": {
  "tool": "lintel",
  "glance": [("Typical cost", "$1,000–$3,000 per opening"), ("Time on site", "Usually 1–3 days"),
             ("Built right, it lasts", "Decades"), ("Best season", "Spring to fall")],
  "intro": "Cracks in the brick above windows and doors are one of the most common problems on brick homes, and a rusting steel lintel is "
           "often the cause. Here's how to tell, and what a lasting fix looks like.",
  "learn": [
    {"id": "what-is-a-lintel", "h": "What a lintel does",
     "p": ["Every window and door in a brick wall has something holding up the brick above it. That's the lintel.",
           "In many brick homes it's a steel angle: an L-shaped piece of steel tucked into the wall, with its bottom edge showing as a thin "
           "strip above the window. Older homes may have stone lintels or brick arches instead.",
           "Each end of the lintel rests on the brick beside the opening. The building code calls for at least 4 inches of bearing on each "
           "end, so the weight spreads into solid wall."]},
    {"id": "why-lintels-fail", "h": "Why lintels fail",
     "p": ["Steel rusts when it stays wet. Water reaches a lintel through cracked mortar, missing flashing, or blocked weep holes that "
           "should let it drain out.",
           "Rust takes up far more room than the steel it came from. As it builds up, it pushes the brick above it up and out. Masons call "
           "this **rust jacking**. It cracks the mortar joints, which lets in more water, which makes more rust.",
           "Other times the lintel was too small for the opening from the start, or the wall around it has settled. Those cracks look "
           "different, which is why we find the cause before we price anything."]},
    {"id": "reading-the-cracks", "h": "Reading the cracks",
     "terms": [("Stair-step cracks", "Cracks that zig-zag up through the mortar joints from the top corners of a window or door. The classic sign of a lintel problem."),
               ("Rust jacking", "The row of brick just above the lintel lifted or pushed out, often with a gap opening between the steel and the brick."),
               ("Sagging", "Brick above the opening that dips in the middle. The lintel may be bending, or too small for the opening."),
               ("Rust stains", "Orange streaks running down the brick from the lintel. The steel is wet and rusting."),
               ("Settlement cracks", "Cracks that start lower down, near the foundation, and run upward. They point to a different problem, and a new lintel alone won't fix them.")]},
    {"id": "the-right-fix", "h": "What a proper replacement looks like",
     "p": ["Painting over rust or filling the cracks with caulk hides the problem for a season or two. A lasting fix replaces the steel "
           "and gives water a way out:"],
     "list": ["A new **galvanized steel** lintel, sized for the opening and the brick above it",
              "At least **4 inches of bearing** on each end, set on solid brick",
              "**Flashing** over the lintel, with the ends turned up so water can't run off the sides into the wall",
              "**Weep holes** left open just above the lintel, so water that gets behind the brick can drain out",
              "Brick relaid and the joints **matched** to the rest of the wall. If the joints around it are worn too, [repointing](brick-repointing.html) finishes the job."],
     "p2": ["One thing not to do: caulk shut the mortar joint sitting right on top of the lintel. That's where the water is meant to drain out. "
            "Sealing it traps water against the steel."]},
  ],
  "tip": "Stand back and look at the brick above each window and door. Cracks that start at the top corners and climb at an angle are worth a closer look.",
  "options_head": ("Repair, replace or rebuild?", "Your inspection comes with written options like these, so you can choose what fits your house and your budget."),
  "options": [
    ("Repair", "The rust is light and the steel is still full thickness.",
     "Clean and paint the steel you can see, open the weep holes, and repoint the cracked joints."),
    ("Replace", "The steel has swollen, flaked or bent, or the brick above has moved.",
     "Shore the wall, take out the brick above, set a new galvanized lintel with flashing, and relay the brick."),
    ("Rebuild an arch or stone lintel", "An older home with a brick arch or stone lintel that has cracked or dropped.",
     "Rebuild the arch or reset the stone in a mortar that suits the old wall, keeping the original look."),
  ],
  "cost_drivers": ["How wide the opening is, and how much brick sits above it", "How high up it is, and whether we need scaffolding",
                   "How many openings need work", "Whether the old brick can be reused or new brick has to be matched"],
  "ask": ["What's causing the cracks: rust, settling or a lintel that's too small?", "Will the new lintel be galvanized, and how much bearing will it have?",
          "Will you add flashing and keep the weep holes open?", "How will you support the wall while the lintel is out?",
          "Can you reuse my brick, or match it?"],
  "flags": ["Caulk or patching mortar smeared over the cracks", "Paint brushed over swollen, flaking steel",
            "No mention of flashing or weep holes", "A price given without looking at the cracks up close"],
  "care": ["Look at the brick above your windows and doors once a year.", "Keep gutters clear, so water doesn't pour down the wall over the openings.",
           "Repaint exposed lintel steel at the first sign of rust, before it starts to flake.", "Keep weep holes open. Don't caulk or paint them shut.",
           "Have cracked joints above openings repointed before water gets to the steel."],
  "faqs_more": [
    ("How much does lintel replacement cost?", "Most single openings land between $1,000 and $3,000, depending on the width, how high up it is "
     "and how much brick has to come out. Doing several openings at once often lowers the cost of each. The free inspection gets you a firm written price."),
    ("Why is the brick cracking above my windows?", "Most often a rusting steel lintel is pushing the brick up. It can also be a lintel that's "
     "too small, or the house settling. The pattern of the cracks usually tells us which."),
    ("Is a cracked lintel dangerous?", "Usually it's a slow problem. But if brick above an opening is loose, bulging or has dropped, keep people "
     "away from it and have it looked at soon."),
    ("Does homeowners insurance cover lintel replacement?", "Rust and wear usually aren't covered. Sudden damage sometimes is. We give you photos "
     "and a written description you can share with your insurer."),
    ("Do you replace lintels near me?", "Yes. We're based in Linfield and replace lintels across Montgomery County, and in Bucks, Lehigh and Berks County too."),
  ],
},
}
