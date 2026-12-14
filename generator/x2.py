# Extra days May 1 - Jul 31, 2027: Tue = Desk DIY, Thu = WFH Thursday, Sat = Trend Saturday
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
# May 6 Thu (Teacher Appreciation Week)
"2027-05-06": E("My tutor desk must-haves", 12,
  "Teacher Appreciation Week. The four things on your desk that make every lesson easier: whiteboard, second screen, good mic, snack.",
  "Mini whiteboard with a diagram|Second screen showing the student's code|Mic close-up|A small snack bowl|Wide shot of the tutor desk",
  "Upbeat lofi. Search \"teacher\" or \"study lofi\"",
  "It's Teacher Appreciation Week, so here's what's on my tutor desk.",
  "m|y| |c|o|d|i|n|g| |t|u|t|o|r| |d|e|s|k| |✏|️|||m|i|n|i| |w|h|i|t|e|b|o|a|r|d|||s|e|c|o|n|d| |s|c|r|e|e|n|||g|o|o|d| |m|i|c| |🎙|️|||s|n|a|c|k|s|,| |a|l|w|a|y|s",
  "Happy Teacher Appreciation Week 🍎 Want a lesson at this desk? DM 'CODE'.",
  "#teacherappreciationweek #codingtutor #wfh #desksetup"),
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
# May 13 Thu
"2027-05-13": E("Batch your tasks: my Thursday power hour", 12,
  "One hour for all the small boring tasks: emails, invoices, replies. Show the list shrinking fast.",
  "To-do list with 12 tiny tasks|Timer set to 60 minutes|Fast typing, ticking items off|Empty list, timer still running|Leaning back with a smile",
  "Fast upbeat audio. Search \"productive\"",
  "All my tiny boring tasks go into one hour on Thursday. Then they're gone.",
  "m|y| |T|h|u|r|s|d|a|y| |p|o|w|e|r| |h|o|u|r| |⚡|||1|2| |t|i|n|y| |t|a|s|k|s|||6|0| |m|i|n|u|t|e|s|||a|l|l| |d|o|n|e| |✅",
  "Batching changed my week. What's the task you always put off?",
  "#productivity #timemanagement #wfh #worksmarter"),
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
# May 20 Thu
"2027-05-20": E("Making my small desk feel bigger", 12,
  "Tricks for a tiny desk: monitor on an arm, keyboard tray, wall shelf, and only three things on the desk.",
  "Crowded small desk, wide|Monitor moved onto an arm|Adding a small wall shelf|Removing everything but three things|Wide 'after' with lots of space",
  "Satisfying audio. Search \"small space\" or \"before after\"",
  "My desk is tiny, so everything goes up, not out.",
  "s|m|a|l|l| |d|e|s|k|,| |m|o|r|e| |s|p|a|c|e| |📏|||m|o|n|i|t|o|r| |o|n| |a|n| |a|r|m|||s|h|e|l|f| |a|b|o|v|e|||o|n|l|y| |3| |t|h|i|n|g|s| |o|n| |t|h|e| |d|e|s|k",
  "Small desk people, what's your best trick?",
  "#smallspace #desksetup #wfh #homeoffice"),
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
# May 27 Thu
"2027-05-27": E("WFH before a long weekend be like", 10,
  "The last afternoon before a long weekend: answering things fast, setting the out-of-office, closing the laptop with joy.",
  "Typing very fast|Setting the out-of-office message|Clock hitting 5pm|Closing the laptop and grabbing a bag",
  "Trending holiday audio. Search \"weekend\" or \"vacation mode\"",
  "No voiceover.",
  "W|F|H| |b|e|f|o|r|e| |a| |l|o|n|g| |w|e|e|k|e|n|d| |🏖|️|||t|y|p|i|n|g| |a|t| |2|0|0| |w|p|m|||o|u|t|-|o|f|-|o|f|f|i|c|e|:| |O|N|||b|y|e| |👋",
  "Long weekend energy. Where are you going? 🏖️",
  "#longweekend #wfh #relatable #outofoffice"),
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
# Jun 3 Thu
"2027-06-03": E("My WFH water rule for summer", 10,
  "A big bottle with time marks on it and a rule: finish it by 5pm. Show the level going down through the day.",
  "Bottle with hand-drawn time marks|Morning: full bottle next to the keyboard|Afternoon: half empty|5pm: empty, little celebration",
  "Light summer audio. Search \"summer vibes\"",
  "It's getting hot, so I made myself a water rule. Empty bottle by five.",
  "m|y| |s|u|m|m|e|r| |W|F|H| |w|a|t|e|r| |r|u|l|e| |💧|||m|a|r|k|s| |o|n| |t|h|e| |b|o|t|t|l|e|||e|m|p|t|y| |b|y| |5|p|m|||i|t| |w|o|r|k|s",
  "Hydration check 💧 How much have you had today?",
  "#hydration #wfh #summerwfh #healthyhabits"),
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
# Jun 10 Thu
"2027-06-10": E("How I take tutoring calls when it's hot", 12,
  "Summer call setup: fan behind the camera, blinds half down, lighter top, ice water off-screen. What students see vs reality.",
  "What students see: calm, nice lighting|Reality: fan blasting, hair moving|Blinds half down against the sun|Ice water hidden below the screen",
  "Trending 'expectation vs reality' audio. Search \"expectation reality\"",
  "This is how I survive afternoon lessons in a Cyprus summer.",
  "s|u|m|m|e|r| |t|u|t|o|r|i|n|g| |c|a|l|l|s| |☀|️|||w|h|a|t| |s|t|u|d|e|n|t|s| |s|e|e|||w|h|a|t|'|s| |r|e|a|l|l|y| |h|a|p|p|e|n|i|n|g| |🌀|||i|c|e| |w|a|t|e|r|,| |a|l|w|a|y|s",
  "Cyprus summers are no joke. How hot is it where you work?",
  "#wfh #summer #codingtutor #relatable"),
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
# Jun 17 Thu
"2027-06-17": E("Saying no to meetings that could be messages", 10,
  "Gentle boundary tip: reply to a vague meeting invite with 'can we do this in a message?' and show the hour you get back.",
  "Calendar invite: 'quick sync?'|Typing: 'happy to, could we do it in a message?'|Reply: 'sure!'|You enjoying an hour of focus",
  "Trending satisfying audio. Search \"main character\"",
  "One message saved me an hour today.",
  "c|o|u|l|d| |t|h|i|s| |b|e| |a| |m|e|s|s|a|g|e|?| |📩|||a|s|k|e|d| |n|i|c|e|l|y|||g|o|t| |a|n| |h|o|u|r| |b|a|c|k|||f|o|c|u|s| |m|o|d|e| |✨",
  "Polite boundaries are a WFH superpower. Would you send this?",
  "#wfh #boundaries #productivity #remotework"),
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
# Jun 24 Thu
"2027-06-24": E("Morning light vs afternoon light at my desk", 12,
  "Show how the desk changes through the day and how you move the lamp and blinds to keep it comfortable on camera and for your eyes.",
  "9am: bright soft morning light|1pm: harsh sun, blinds down|4pm: golden light on the keyboard|7pm: lamp on, cozy",
  "Soft lofi. Search \"golden hour\"",
  "Same desk, four different lights. I move the blinds and the lamp all day.",
  "m|y| |d|e|s|k| |a|t| |9|a|m| |☀|️|||1|p|m| |😎|||4|p|m| |🌅|||7|p|m| |💡",
  "Golden hour at the desk is my favourite. Which one's yours?",
  "#goldenhour #desksetup #wfh #cozydesk"),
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
# Jul 1 Thu
"2027-07-01": E("Second half of the year: my WFH reset list", 12,
  "July 1st. Five small things to reset for the second half of the year: clean inbox, new notebook, updated goals, desk wipe, calendar blocked for breaks.",
  "Inbox going from 300 to 0|New notebook opened|Writing three goals|Blocking breaks in the calendar|Wide clean desk",
  "Fresh start audio. Search \"new beginnings\"",
  "Half the year is gone, so today I'm resetting everything small.",
  "s|e|c|o|n|d| |h|a|l|f| |o|f| |2|0|2|7| |r|e|s|e|t| |✨|||i|n|b|o|x| |z|e|r|o|||n|e|w| |n|o|t|e|b|o|o|k|||3| |g|o|a|l|s|||b|r|e|a|k|s| |i|n| |t|h|e| |c|a|l|e|n|d|a|r",
  "Happy second half of the year 📒 What are you resetting?",
  "#midyearreset #wfh #goals #productivity"),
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
# Jul 8 Thu
"2027-07-08": E("Keeping my desk cool in July", 12,
  "Cheap ways to keep the workspace cool: frozen bottle in front of a fan, light-coloured desk mat, closing blinds before noon, working early.",
  "Thermometer showing 34°C|Frozen bottle in front of a fan|Swapping to a light desk mat|Blinds down at 11am|Typing comfortably",
  "Summer chill audio. Search \"summer lofi\"",
  "It's thirty-four degrees, and I still have to work. Here's how my desk stays cool.",
  "3|4|°|C| |a|n|d| |s|t|i|l|l| |w|o|r|k|i|n|g| |🥵|||f|r|o|z|e|n| |b|o|t|t|l|e| |+| |f|a|n|||l|i|g|h|t| |d|e|s|k| |m|a|t|||b|l|i|n|d|s| |d|o|w|n| |b|y| |1|1",
  "Save this for the next heatwave. Any tricks I missed?",
  "#heatwave #wfh #summerhacks #homeoffice"),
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
# Jul 15 Thu
"2027-07-15": E("What my desk looks like during a lesson", 12,
  "Behind the scenes of a tutoring lesson: what's on each screen, the notes, the whiteboard, and the snacks just out of shot.",
  "Wide desk during a lesson|Screen 1: student's code|Screen 2: your notes|Mini whiteboard sketch|Snacks just out of shot",
  "Calm lofi. Search \"study lofi\"",
  "This is what my desk looks like while I'm teaching. Two screens, a whiteboard, and snacks.",
  "b|e|h|i|n|d| |t|h|e| |s|c|e|n|e|s| |o|f| |a| |l|e|s|s|o|n| |👀|||s|c|r|e|e|n| |1|:| |t|h|e|i|r| |c|o|d|e|||s|c|r|e|e|n| |2|:| |m|y| |n|o|t|e|s|||w|h|i|t|e|b|o|a|r|d|||s|e|c|r|e|t| |s|n|a|c|k|s| |🍪",
  "Ever wondered what your tutor's desk looks like? Want a seat on the other side? DM 'CODE'.",
  "#codingtutor #behindthescenes #wfh #learntocode"),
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
# Jul 22 Thu
"2027-07-22": E("The 3 apps I close to get work done", 10,
  "No names: show the types of apps you close when you need to focus (social, messages, news) and the quiet that follows.",
  "Phone buzzing on the desk|Closing social, messages and news on the laptop|Phone going into a drawer|Quiet desk, typing",
  "Calm audio after a noisy start. Search \"calm\"",
  "When I need to focus, three things get closed, and my phone goes in the drawer.",
  "h|o|w| |I| |a|c|t|u|a|l|l|y| |f|o|c|u|s| |🔕|||c|l|o|s|e| |s|o|c|i|a|l|||c|l|o|s|e| |m|e|s|s|a|g|e|s|||c|l|o|s|e| |n|e|w|s|||p|h|o|n|e| |i|n| |t|h|e| |d|r|a|w|e|r",
  "The drawer trick works every time. Where does your phone go?",
  "#focus #productivity #wfh #digitalwellbeing"),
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
# Jul 29 Thu
"2027-07-29": E("How I plan August when I work from home", 12,
  "End of July planning: blocking holidays, lesson days and a slower week in the calendar before August starts.",
  "Wall calendar with July almost done|Marking holiday days in pink|Blocking lesson days|Circling a slower week|Sitting back with an iced drink",
  "Summer lofi. Search \"summer lofi\"",
  "August is when I slow down, so I plan it before it starts.",
  "p|l|a|n|n|i|n|g| |a|u|g|u|s|t| |🗓|️|||h|o|l|i|d|a|y|s| |i|n| |p|i|n|k|||l|e|s|s|o|n| |d|a|y|s|||o|n|e| |s|l|o|w| |w|e|e|k| |🌊",
  "Do you slow down in August, or is it business as usual?",
  "#planning #wfh #summer #worklifebalance"),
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
