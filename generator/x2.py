# Extra days May 1 - Jul 31, 2027: Tue = Desk DIY, Thu = Desk Kitchen, Sat = Trend Saturday
from common import E

X = {
# May 1 Sat (Orthodox Holy Saturday / May Day)
"2027-05-01": E("POV: it's Holy Saturday and the whole house smells like tsoureki", 10,
  "A warm, relatable POV for Orthodox Easter weekend. You try to work while the kitchen smells amazing.",
  "You typing at the desk, trying to focus|Slowly turning your head toward the kitchen|Close-up of braided Easter bread on a tray|Closing the laptop and walking away",
  "Funny trending audio. Search \"pov\" or \"i'm coming\"",
  "No voiceover. Let the text and the audio tell the joke.",
  "POV: Holy Saturday at home 🍞|trying to work...|the tsoureki is ready|laptop closed ✨",
  "Kalo Pascha to everyone celebrating 🕯️ What's your family's must-have Easter food?",
  "#orthodoxeaster #pascha #wfhlife #pov"),

# May 4 Tue (May the 4th)
"2027-05-04": E("DIY glowing space keycap", 15,
  "For May the 4th: fill a clear keycap with tiny glitter stars and a drop of resin so it looks like a mini galaxy. No brands, just space vibes.",
  "Clear blank keycap on the desk|Dropping in dark blue glitter and tiny stars|Filling with a drop of UV resin|Curing it under a small UV lamp|Pressing it onto the keyboard and typing",
  "Space-y synth trending audio. Search \"space ambient\"",
  "May the fourth be with you. I made a tiny galaxy for my keyboard.",
  "I made a galaxy keycap ✨|glitter + stars|a drop of resin|may the 4th be with you 🌌",
  "May the 4th be with your keyboard 🌌 Would you put this on your esc key?",
  "#maythe4th #diykeycap #resinart #mechanicalkeyboard"),

# May 6 Thu (Teacher Appreciation Week)
"2027-05-06": E("Thank-you cookies for my coding students", 15,
  "Teacher Appreciation Week, flipped: you bake simple sugar cookies decorated with code brackets for your students.",
  "Mixing cookie dough in a bowl|Cutting cookies into square 'keycap' shapes|Piping { } and </> in pink icing|Cookies on a plate next to the keyboard|Taking one bite at the desk",
  "Sweet, upbeat baking audio. Search \"baking aesthetic\"",
  "It's Teacher Appreciation Week, but I made cookies for my students. They do the hard part.",
  "teacher appreciation week 🍎|but I baked for my students|{ cookies }|</> they earned it",
  "Teachers deserve love, but so do students who don't give up 🍪 Tag a teacher who changed your life.",
  "#teacherappreciationweek #codingtutor #bakingtime #cookiedecorating"),

# May 8 Sat
"2027-05-08": E('Teacher Appreciation Week: my favourite teacher', 12,
  'Teacher Appreciation Week. A short, warm reel about the teacher who got you into tech, and what you copy from them as a tutor now.',
  "Old school photo or notebook on the desk|You writing a thank-you note|Close-up of the note: 'thank you, Mr/Ms ___'|You tutoring on a call, smiling",
  'Soft piano. Search "emotional piano" or "thank you"',
  'One teacher made me believe I could do this. Now I try to be that person for my students.',
  'the teacher who got me into tech 💗|I still use her trick|now I pass it on',
  'Teacher Appreciation Week 🍎 Tag a teacher who changed things for you.',
  '#teacherappreciation #codingtutor #womenintech #thankyouteacher'),
# May 11 Tue
"2027-05-11": E('DIY tiered snack tray from thrifted plates', 12,
  'Glue two thrifted plates and a candle holder into a little tiered tray for snacks or desk bits.',
  'Two mismatched plates and a candle holder|Gluing the candle holder to the big plate|Adding the small plate on top|Filling it with snacks and keycaps|Tray on the desk',
  'Upbeat DIY audio. Search "thrift flip"',
  'Thrift store plates, one glue gun, and my desk has a snack tower.',
  'thrifted plates → snack tower 🍪|glue|stack|fill it',
  'Thrift flips are my favourite. Snacks or keycaps on yours? 🍪',
  '#thriftflip #diy #deskdecor #upcycle'),
# May 13 Thu
"2027-05-13": E('Iced brown sugar oat latte between calls', 12,
  'Shake espresso with brown sugar syrup and ice, top with oat milk. Made in the 10 minutes between two calls.',
  'Calendar on screen: 10-minute gap|Brown sugar syrup into a jar|Shaking espresso and ice|Oat milk pour (slow-mo)|Back at the desk as the call starts',
  'Upbeat lofi. Search "coffee lofi"',
  'I have ten minutes between calls, which is exactly enough for this.',
  '10 min between calls ⏱️|brown sugar|espresso + shake|oat milk 🤎|back on mute',
  'The between-calls latte. What do you make when you get a 10-minute break? ☕',
  '#icedlatte #coffeerecipe #wfhlife #coffeetime'),
# May 15 Sat
"2027-05-15": E("POV: your keyboard friend hears a new switch", 8,
  "A short POV that keyboard people will send to each other. Over-the-top reaction to one keypress.",
  "You working, headphones on|Someone off-camera presses a switch|Slowly removing your headphones|Dramatic zoom on your face",
  "Dramatic zoom audio. Search \"dramatic zoom\"",
  "No voiceover. The sound and the zoom do the joke.",
  "POV: a keyboard person hears a new switch 👂|wait.|what was THAT?",
  "Tag the friend who would do this 😂",
  "#keyboardmemes #mechanicalkeyboard #pov #keyboardasmr"),

# May 18 Tue
"2027-05-18": E("DIY cable clips from clay", 12,
  "Make little cloud and heart cable holders from air-dry clay to keep cables on the desk edge.",
  "Tangled cables falling behind the desk|Shaping clay into clouds and hearts|Pressing a groove for the cable|Painting them pastel pink|Cables neatly clipped on the desk edge",
  "Upbeat crafty audio. Search \"diy\"",
  "Cables kept falling behind my desk, so I made clay clips for them.",
  "DIY cable clips ☁️|air-dry clay|shape + paint|no more lost cables",
  "Small fix, big difference ☁️ What's the most annoying thing on your desk?",
  "#diydesk #airdryclay #cablemanagement #deskdecor"),

# May 20 Thu
"2027-05-20": E("The 5-minute desk salad jar", 12,
  "A layered salad in a jar you make once and eat at your desk. Dressing at the bottom, greens on top.",
  "Empty glass jar on the counter|Layering dressing, chickpeas, cucumber, tomato, greens|Lid on, into the fridge|At lunch: shaking the jar|Eating it at the desk",
  "Fresh upbeat audio. Search \"healthy lunch\"",
  "Dressing first, greens last, shake at lunch. Best five minutes of my morning.",
  "5-minute salad jar 🥗|dressing first|greens last|shake + eat at my desk",
  "Lunch is ready before my first meeting 🥗 Would you eat this at your desk?",
  "#saladjar #wfhlunch #mealprep #healthylunch"),

# May 22 Sat
"2027-05-22": E("Me explaining my job to my family", 10,
  "A trend where you explain what you do and the family nods without understanding. Easy text-only format.",
  "You talking with your hands to camera|Cut to a confused nodding shot (you playing the family)|Back to you, more excited|Final shot: 'so... you fix computers?'",
  "Trending confused audio. Search \"explaining my job\"",
  "No voiceover. Text tells the story.",
  "me explaining my job 💻|'I teach people to code'|'from home'|family: 'so you fix printers?'",
  "Every family dinner, every time 😂 What does your family think you do?",
  "#wfhlife #techjobs #relatable #codingtutor"),

# May 25 Tue
"2027-05-25": E('DIY scented drawer sachets', 12,
  'Fill small fabric bags with dried lavender and rice. Tuck them in your desk drawer so it smells nice every time you open it.',
  'Dried lavender and rice in a bowl|Spooning it into small fabric bags|Tying them with pink ribbon|Placing one in the desk drawer|Opening the drawer, taking a deep breath',
  'Soft acoustic. Search "soft acoustic"',
  'My desk drawer now smells like lavender. Small thing, big mood.',
  'desk drawer upgrade 💜|lavender + rice|tie it|open drawer, breathe in',
  'A tiny thing that makes WFH feel nicer. Which scent would you pick? 💜',
  '#diy #lavender #deskorganization #cozyhome'),
# May 27 Thu
"2027-05-27": E("Pink lemonade for a hot WFH afternoon", 12,
  "A simple homemade pink lemonade with raspberries. Bright and summery for the first warm days.",
  "Squeezing lemons into a jug|Mashing raspberries|Stirring in sugar and cold water|Pouring over ice|Glass sweating on the desk next to the keyboard",
  "Summery trending audio. Search \"summer vibes\"",
  "Lemons, raspberries, a little sugar and ice. Summer at my desk.",
  "pink lemonade at my desk 🍋|lemons|raspberries|ice ice ice 🧊",
  "First warm day = pink lemonade 🍋 What's your summer desk drink?",
  "#pinklemonade #summerdrinks #wfhlife #easyrecipe"),

# May 29 Sat
"2027-05-29": E("Long weekend: me vs my laptop", 8,
  "Memorial Day weekend trend. You try to ignore your laptop, but it keeps 'calling' you.",
  "You on the sofa, relaxed|Laptop on the desk in the background|Slow zoom on the laptop|You giving up and opening it",
  "Trending suspense audio. Search \"it's calling me\"",
  "No voiceover.",
  "long weekend: day 1 🌞|me: I'm not working|my laptop:|...ok just one email",
  "Who else can't fully switch off? 😅 Tell me how you rest this weekend.",
  "#longweekend #wfhproblems #relatable #worklifebalance"),

# Jun 1 Tue
"2027-06-01": E("DIY seashell keycap for summer", 15,
  "Start June with a summer DIY: glue a tiny seashell into a clear keycap with sand-colored resin.",
  "Tiny seashells on a tray|Dropping a pinch of sand and a shell into a clear keycap|Filling with resin|Curing it|Seashell keycap on the keyboard, typing",
  "Beachy trending audio. Search \"beach vibes\"",
  "Couldn't go to the beach, so I put the beach on my keyboard.",
  "DIY seashell keycap 🐚|sand + a tiny shell|resin|beach on my keyboard 🌊",
  "Summer has officially started on my desk 🐚 Which key would you put it on?",
  "#diykeycap #summerdiy #resinart #mechanicalkeyboard"),

# Jun 3 Thu
"2027-06-03": E("Baked mini donuts with pink glaze", 15,
  "For National Donut Day this week: easy oven-baked mini donuts with a strawberry glaze.",
  "Piping batter into a mini donut tray|Into the oven|Dipping warm donuts in pink glaze|Sprinkles on top|Donut next to the keyboard, one bite",
  "Sweet, bouncy trending audio. Search \"donut\"",
  "Mini donuts, baked not fried, with pink glaze. It's National Donut Day on Friday, so we're early.",
  "baked mini donuts 🍩|pipe|bake|pink glaze|donut day ready 💗",
  "Pink glaze or chocolate? 🍩 Save this for Donut Day.",
  "#nationaldonutday #bakeddonuts #bakingtime #pinkaesthetic"),

# Jun 5 Sat
"2027-06-05": E("Rating my desk snacks like a code review", 12,
  "A funny trend mixing your two worlds: you review snacks with code-review comments like 'LGTM' and 'needs changes'.",
  "Snacks lined up on the desk|Holding up each one to camera|Close-up of a bite|Text stamp: approved or rejected",
  "Trending game-show audio. Search \"rating\"",
  "No voiceover. Text stamps do the rating.",
  "code reviewing my snacks 🍪|cookies: LGTM ✅|carrot sticks: needs changes ❌|donut: merged 🍩",
  "Devs will get it 😂 What snack would pass your code review?",
  "#codinghumor #developerlife #snacktime #techtok"),

# Jun 8 Tue
"2027-06-08": E("DIY sunset lamp shade", 12,
  "Make a cheap lamp glow like a sunset with orange and pink tissue paper on the shade.",
  "Plain white lamp on the desk|Cutting tissue paper in pink and orange|Gluing it in strips around the shade|Switching it on in the evening|Warm sunset glow over the keyboard",
  "Golden-hour trending audio. Search \"golden hour\"",
  "Tissue paper and glue. Now I get golden hour at my desk all evening.",
  "DIY sunset lamp 🌅|tissue paper|glue|golden hour all night ✨",
  "Golden hour, but make it every evening 🌅 Would you try this?",
  "#diylamp #goldenhour #cozydesk #roomdecor"),

# Jun 10 Thu
"2027-06-10": E("Cold noodle bowl for a hot work day", 15,
  "A quick cold sesame noodle lunch you can eat at the desk on a hot day.",
  "Boiling noodles, then rinsing them cold|Mixing sesame, soy and a little honey|Tossing with cucumber and spring onion|Into a bowl with chopsticks|Eating at the desk with a fan on",
  "Chill lofi. Search \"cooking lofi\"",
  "Too hot to cook? Cold noodles, sesame sauce, cucumber. Ten minutes and no oven.",
  "cold noodles for hot days 🥢|cook + rinse cold|sesame sauce|10 min, no oven",
  "My go-to summer desk lunch 🥢 Save it for the next heatwave.",
  "#coldnoodles #wfhlunch #summerrecipes #easyrecipe"),

# Jun 12 Sat
"2027-06-12": E("Things that are just better when you work from home", 10,
  "A fast list-style trend: quick clips of small WFH joys.",
  "Pet sleeping on your lap|Making real coffee, not office coffee|Typing in fuzzy socks|Lunch in the sun on the balcony",
  "Upbeat trending audio. Search \"little things\"",
  "No voiceover.",
  "things that are better at home 🏡|pets on my lap|real coffee ☕|fuzzy socks 🧦|lunch in the sun",
  "What would you add to this list? 🏡",
  "#wfhlife #remotework #littlethings #cozydesk"),

# Jun 15 Tue
"2027-06-15": E("DIY keycap puller holder", 12,
  "Make a cute holder so your keycap puller and switch tester always have a home. Uses a small jar, clay and paint.",
  "Keycap puller lost under papers|Small jar with clay pressed on the lid|Shaping a tiny keycap on top|Painting it pink|Puller standing in the jar next to the keyboard",
  "Crafty upbeat audio. Search \"diy craft\"",
  "I kept losing my keycap puller, so I gave it its own little house.",
  "DIY keycap puller holder 🔧|small jar|clay keycap on top|never lost again",
  "Keyboard people, where does your keycap puller live? 😂",
  "#diydesk #mechanicalkeyboard #keyboardaccessories #crafting"),

# Jun 17 Thu
"2027-06-17": E("Frozen yogurt bark for desk snacking", 12,
  "Spread yogurt on a tray, top with berries and freeze. An easy cold snack for summer afternoons.",
  "Spreading yogurt on a lined tray|Scattering strawberries and blueberries|Into the freezer|Snapping it into pieces|Eating a piece at the desk",
  "Fresh pop trending audio. Search \"summer snack\"",
  "Yogurt, berries, freezer. Snap it into pieces and snack all afternoon.",
  "frozen yogurt bark 🍓|yogurt|berries|freeze + snap ❄️",
  "Healthy-ish and so pretty 🍓 Save this for a hot day.",
  "#yogurtbark #healthysnacks #summerrecipes #wfhsnacks"),

# Jun 19 Sat (Juneteenth)
"2027-06-19": E("Free coding resources by Black creators I recommend", 12,
  "A respectful Juneteenth post. Talk to camera and point to the types of free resources by Black educators and communities that you recommend, and ask viewers to share theirs. Check names and links yourself before posting.",
  "Talking to camera at your desk|Screen recording scrolling through resources you've checked|Close-up of writing notes|Back to camera for the question",
  "Soft, calm instrumental at low volume",
  "Today is Juneteenth. Here are free coding resources and communities by Black creators that I recommend to my students.",
  "free coding resources I recommend 💻|by Black educators and communities|share yours below 👇",
  "Celebrating Juneteenth by sharing creators who make tech more open. Who else should be on this list? 👇",
  "#juneteenth #blackintech #learntocode #techcommunity"),

# Jun 22 Tue
"2027-06-22": E("DIY sun catcher for the desk window", 15,
  "The day after the longest day: hang a homemade sun catcher of beads and a crystal so rainbows dance over the desk.",
  "Plain window above the desk|Threading pink beads onto fishing line|Adding a small glass crystal at the bottom|Hanging it in the window|Rainbows moving across the keyboard",
  "Dreamy trending audio. Search \"rainbow\"",
  "Beads, a crystal and some string. Now the sun throws rainbows on my keyboard.",
  "DIY sun catcher 🌈|beads + crystal|hang it up|rainbows on my desk ✨",
  "This made my whole week 🌈 Would you make one?",
  "#suncatcher #summerdiy #roomdecor #cozydesk"),

# Jun 24 Thu
"2027-06-24": E("Whipped coffee float", 12,
  "A summer twist: whipped coffee spooned over vanilla ice cream and cold milk.",
  "Whisking instant coffee, sugar and hot water until fluffy|Scoop of vanilla ice cream in a glass|Pouring cold milk|Spooning whipped coffee on top|Spoon dig at the desk",
  "Sweet cafe audio. Search \"cafe at home\"",
  "Whipped coffee, but make it dessert. Ice cream, milk, fluffy coffee on top.",
  "whipped coffee float ☕🍦|whip it|ice cream|milk|coffee cloud on top",
  "Is this a drink or dessert? You decide ☕🍦",
  "#whippedcoffee #coffeefloat #cafeathome #summerdrinks"),

# Jun 26 Sat
"2027-06-26": E("Coding tutor bingo", 10,
  "A save-and-share format: a bingo card of things that happen in every coding lesson. Viewers comment how many they got.",
  "Bingo card on screen (made in a design app)|You ticking squares with a pink pen on a tablet|Laughing at one square|Full bingo, confetti",
  "Trending celebration audio. Search \"bingo\"",
  "No voiceover.",
  "coding lesson bingo 🎯|missing semicolon ✅|'it worked yesterday' ✅|forgot to save ✅|BINGO 🎉",
  "Learners, how many did you get? 🎯 DM 'CODE' if you want to be in my lessons.",
  "#codinghumor #codingtutor #learntocode #programmerlife"),

# Jun 29 Tue
"2027-06-29": E("DIY fabric pin board for my desk wall", 15,
  "Cover a cork board in pastel fabric and add ribbon criss-crosses to hold photos and notes.",
  "Plain cork board|Wrapping it in pink gingham fabric|Stapling it on the back|Adding ribbon in criss-cross lines|Tucking in photos and sticky notes, hanging it up",
  "Upbeat DIY audio. Search \"room makeover\"",
  "A cork board, some fabric and ribbon. My desk wall finally looks put together.",
  "DIY pin board 📌|fabric wrap|ribbon criss-cross|memory wall ✨",
  "What would you pin on yours? 📌",
  "#diyroomdecor #pinboard #deskwall #pinkaesthetic"),

# Jul 1 Thu
"2027-07-01": E("Watermelon slushie in my blender", 10,
  "Three ingredients, one blender. Bright pink and perfect for July.",
  "Cutting watermelon into cubes|Into the blender with ice and lime|Blending|Pouring into a glass|Slushie next to the keyboard",
  "Juicy summer trending audio. Search \"watermelon\"",
  "Watermelon, ice and lime. That's it. It's July at my desk.",
  "watermelon slushie 🍉|watermelon|ice|lime|hello July",
  "Hello July 🍉 What's your favorite summer fruit?",
  "#watermelon #slushie #summerdrinks #hellojuly"),

# Jul 3 Sat
"2027-07-03": E("POV: holiday weekend and you're the only one online", 8,
  "A US holiday-weekend relatable POV: the team chat is silent and you're still at your desk.",
  "Typing at the desk|Looking at a silent chat window|Slow look at the camera|Closing the laptop with a smile",
  "Trending 'awkward silence' audio. Search \"crickets\"",
  "No voiceover.",
  "POV: long weekend and I'm still online 🦗|nobody is replying|...|ok I'm leaving too 🎆",
  "Log off this weekend, you deserve it 🎆 Are you working or off?",
  "#longweekend #wfhproblems #pov #relatable"),

# Jul 6 Tue
"2027-07-06": E("DIY mini desk fan cover", 12,
  "Dress up a plain little desk fan with a pastel ribbon wrap and tiny stickers so it fits the pink desk.",
  "Plain black mini fan|Wrapping the base and stand in pink ribbon|Adding star stickers|Switching it on|Hair blowing as you type",
  "Breezy summer trending audio. Search \"summer breeze\"",
  "My fan was ugly, so it got a pink makeover. Heatwave approved.",
  "desk fan glow-up 🌀|ribbon wrap|cute stickers|heatwave ready",
  "Even the fan has to match 😂 What's your heatwave essential?",
  "#deskmakeover #diydecor #summerdesk #pinkdesk"),

# Jul 8 Thu
"2027-07-08": E("Chocolate-dipped strawberries for World Chocolate Day", 12,
  "World Chocolate Day was yesterday, so treat yourself today. Pink and white chocolate dipped strawberries.",
  "Melting white chocolate tinted pink|Dipping strawberries|Drizzling dark chocolate lines|Setting them on a tray|Eating one at the desk",
  "Sweet, slow trending audio. Search \"chocolate\"",
  "World Chocolate Day was yesterday, so I'm a day late with pink chocolate strawberries.",
  "chocolate strawberries 🍓🍫|pink white chocolate|dark drizzle|desk treat",
  "Late to World Chocolate Day but worth it 🍫 Dark, milk or white?",
  "#worldchocolateday #chocolatestrawberries #desserttime #pinkaesthetic"),

# Jul 10 Sat
"2027-07-10": E("How I look vs how I feel on calls in July", 8,
  "A split-screen relatable trend: calm on camera, melting off camera.",
  "Top half: you smiling, nodding, put together|Bottom half: feet in a bowl of ice water|Fan blowing straight at you|Ice cube on the neck",
  "Trending 'how it started' audio. Search \"expectation vs reality\"",
  "No voiceover.",
  "how I look on calls in July 😊|how I actually feel 🫠|feet in ice water",
  "Heatwave WFH is a sport 🫠 Where's my summer crew?",
  "#heatwave #wfhlife #expectationvsreality #relatable"),

# Jul 13 Tue
"2027-07-13": E("DIY keyboard dust cover", 15,
  "Sew or fold a simple fabric cover to keep dust off your keyboard. No sewing machine needed with fabric glue.",
  "Dust on keycaps under the light|Measuring fabric around the keyboard|Gluing the edges with fabric glue|Adding a bow on top|Lifting it off in the morning: clean keys",
  "Cozy crafting audio. Search \"crafting\"",
  "Fabric, glue and a bow. My keyboard sleeps under a blanket now.",
  "DIY keyboard cover 🎀|measure|glue|my keyboard has a blanket",
  "Does your keyboard need a blanket too? 🎀",
  "#diykeyboard #mechanicalkeyboard #sewingproject #cozydesk"),

# Jul 15 Thu
"2027-07-15": E("Wrap lunch in 7 minutes", 12,
  "A quick hummus and veggie wrap rolled and toasted, cut in half so the inside shows.",
  "Spreading hummus on a tortilla|Adding spinach, peppers and feta|Rolling it tight|Toasting it in a pan|Cutting it in half, desk lunch",
  "Upbeat cooking audio. Search \"quick lunch\"",
  "Hummus, veggies, feta, roll and toast. Seven minutes and back to work.",
  "7-minute desk lunch 🌯|hummus|veggies + feta|roll + toast",
  "Fast enough for a 30-minute lunch break 🌯 What's your go-to?",
  "#wfhlunch #wraprecipe #quicklunch #easyrecipe"),

# Jul 17 Sat (World Emoji Day)
"2027-07-17": E("Describing my job in emojis", 8,
  "For World Emoji Day: you act out each emoji in quick cuts at your desk.",
  "☕ sipping coffee|💻 typing fast|🤯 student's code breaks|🎉 it finally runs|💗 pink keyboard close-up",
  "Trending fast-cut audio. Search \"emoji\"",
  "No voiceover.",
  "my job in emojis 💻|☕|💻|🤯|🎉|💗",
  "Happy World Emoji Day 🎉 Describe YOUR job in 3 emojis 👇",
  "#worldemojiday #codingtutor #wfhlife #trend"),

# Jul 20 Tue
"2027-07-20": E("DIY painted plant pots", 12,
  "Paint plain terracotta pots with pink, checkered and wavy designs for the desk plants.",
  "Plain terracotta pots in a row|Painting a pink base coat|Adding checkered and wavy patterns|Planting small succulents|Pots lined up next to the keyboard",
  "Soft indie trending audio. Search \"plant aesthetic\"",
  "Plain pots, a little paint, and my desk plants got new outfits.",
  "DIY painted pots 🪴|base coat|checkers + waves|desk plants glow-up",
  "Which pattern is your favorite? 🪴",
  "#paintedpots #plantdecor #diycrafts #deskplants"),

# Jul 22 Thu
"2027-07-22": E("Peach iced tea from scratch", 12,
  "Brew tea, add a quick peach syrup, pour over ice. Cozy summer desk drink.",
  "Brewing black tea|Simmering sliced peaches with a little sugar|Mixing tea and peach syrup|Pouring over ice with a peach slice|Sipping it while typing",
  "Lazy summer trending audio. Search \"summer afternoon\"",
  "Brewed tea, homemade peach syrup, lots of ice. Afternoon fixed.",
  "homemade peach iced tea 🍑|brew|peach syrup|over ice 🧊",
  "Peach or lemon iced tea? 🍑",
  "#peachicedtea #icedtea #summerdrinks #cafeathome"),

# Jul 24 Sat
"2027-07-24": E("Things I say to my keyboard", 8,
  "A silly talking-to-your-stuff trend. Quick cuts of you saying little things to your keyboard during the day.",
  "Morning: patting the keyboard, 'good morning'|Midday: wiping a crumb off, 'sorry'|Afternoon: typing fast, 'we got this'|Evening: covering it with a cloth, 'goodnight'",
  "Trending cute audio. Search \"talking to my\" or a trending soft sound",
  "No voiceover.",
  "things I say to my keyboard ⌨️|good morning ☀️|sorry about the crumbs|goodnight 🌙",
  "Please tell me I'm not the only one who talks to their desk stuff 😅",
  "#keyboardmemes #mechanicalkeyboard #deskaesthetic #relatable"),
# Jul 27 Tue
"2027-07-27": E("DIY desk shelf from a wooden crate", 15,
  "Turn a cheap wooden crate into a small shelf that sits on the desk to lift the monitor and store things underneath.",
  "Plain wooden crate|Sanding the edges|Painting it soft pink|Turning it on its side on the desk|Monitor on top, notebooks and switches underneath",
  "Upbeat DIY audio. Search \"diy makeover\"",
  "One crate, some sandpaper and pink paint. Now my monitor is higher and my desk is tidier.",
  "DIY crate desk shelf 📦|sand|paint pink|monitor up, mess away",
  "Budget desk upgrade 📦 Would you try this?",
  "#diyshelf #deskupgrade #budgetdecor #deskorganization"),

# Jul 29 Thu
"2027-07-29": E("No-bake berry cheesecake cups", 15,
  "Crushed biscuit, cream cheese and berries layered in little cups. No oven, perfect for late July.",
  "Crushing biscuits in a bag|Whipping cream cheese with sugar|Layering biscuit, cream and berries in small cups|Into the fridge|Eating one at the desk with a tiny spoon",
  "Sweet trending audio. Search \"dessert\"",
  "No oven, ten minutes, and a cheesecake for my afternoon break.",
  "no-bake cheesecake cups 🍓|biscuit|cream cheese|berries|no oven needed",
  "Save this for the hottest day of the year 🍓",
  "#nobakedessert #cheesecakecups #summerdesserts #easyrecipe"),

# Jul 31 Sat
"2027-07-31": E("Hi, I'm a coding tutor and I work from home in pink", 12,
  "End of July re-introduction for all the new followers. Popular 'about me' trend with quick cuts.",
  "Waving at the camera at your desk|Pink keyboard close-up|Screen of a student lesson (blurred)|Making coffee|Back to camera, pointing at the follow button",
  "Trending 'get to know me' audio. Search \"about me\"",
  "Hi! I'm a coding tutor, I work from home, and everything on my desk is pink.",
  "hi, new friends 👋|coding tutor 💻|works from home 🏡|pink keyboard girl ⌨️",
  "So many new faces this month 💗 Tell me where you're watching from! DM 'CODE' if you want to learn.",
  "#gettoknowme #codingtutor #wfhlife #pinkdesk"),
}
