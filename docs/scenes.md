# All scenes

Each picture is one line of a brief. All of them come from [one film](../films/scenes/brief.json).

Two kinds are not shown here. `talk` shows a person who speaks in your own recording, see [the guide](guide.md#voice). `model` shows your own 3D file in a realistic film, see [realistic films](guide.md#realistic-films).

[Words](#words) · [Your product](#your-product) · [Parts and features](#parts-and-features) · [How it works](#how-it-works) · [Numbers](#numbers) · [Two sides](#two-sides) · [People and places](#people-and-places) · [Many things at the same time](#many-things-at-the-same-time) · [Stick figures](#stick-figures) · [Pictures and footage](#pictures-and-footage) · [The end, and two scenes together](#the-end-and-two-scenes-together) · [Cuts](#cuts)

## Words

Words come one after the other. With a voice, each word comes when it is spoken.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/01-say.webp" width="100%" alt="The scene say"><br><b>say</b><br><sub><code>{"say": "Deploys in *12 seconds*."}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/02-say.webp" width="100%" alt="The scene say, style follow"><br><b>say</b> · follow<br><sub><code>{"say": "The camera follows the *words*, one after the other", "style": "follow"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/03-say.webp" width="100%" alt="The scene say, style left"><br><b>say</b> · left<br><sub><code>{"say": "Set to the *left*, with a small line below", "sub": "This is the small line", "style": "left"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/04-say.webp" width="100%" alt="The scene say"><br><b>say</b><br><sub><code>{"say": "Meet your {engineer|writer|designer}"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/05-say.webp" width="100%" alt="The scene say, style solid"><br><b>say</b> · solid<br><sub><code>{"say": "Solid", "style": "solid"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/06-say.webp" width="100%" alt="The scene say, style giant"><br><b>say</b> · giant<br><sub><code>{"say": "*Giant*.", "style": "giant"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/07-say.webp" width="100%" alt="The scene say, style rows"><br><b>say</b> · rows<br><sub><code>{"say": "Rows of words", "style": "rows"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/08-say.webp" width="100%" alt="The scene say, style particles"><br><b>say</b> · particles<br><sub><code>{"say": "Particles", "style": "particles"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/09-mask.webp" width="100%" alt="The scene mask"><br><b>mask</b><br><sub><code>{"mask": "WINDOWS", "say": "The letters are *windows*", "text": "Small lines run in the letters. The camera comes out of one of them. Write your own text here, or name a picture. Without it, the words of the film run in the letters."}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/10-beat.webp" width="100%" alt="The scene beat"><br><b>beat</b><br><sub><code>{"beat": ["Plan.", "Build.", "Ship."]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/11-count.webp" width="100%" alt="The scene count"><br><b>count</b><br><sub><code>{"count": "99.9%", "label": "a number that counts up"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/12-roll.webp" width="100%" alt="The scene roll"><br><b>roll</b><br><sub><code>{"roll": ["launches", "stories", "reels", "tutorials", "teasers"], "say": "Made for"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/13-doc.webp" width="100%" alt="The scene doc"><br><b>doc</b><br><sub><code>{"doc": "The committee met in the spring. After a long debate the members agreed that ==every public record must be readable by a machine== and that the text of each law must be free to copy. The rule applies from the first day of the next year.", "title": "Minutes of the open data group", "from": "Example page 4 of 12"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/14-chapter.webp" width="100%" alt="The scene chapter"><br><b>chapter</b><br><sub><code>{"chapter": "A chapter", "sub": "It opens a new part of the film"}</code></sub></td>
</tr>
</table>

## Your product

`home`, `page` and `phone` are the pictures that the script takes of your site. You can also name your own image file. `click` and `zoom` take exact words from the picture.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/15-screen.webp" width="100%" alt="The scene screen"><br><b>screen</b><br><sub><code>{"screen": "home", "click": "README"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/16-screen.webp" width="100%" alt="The scene screen"><br><b>screen</b><br><sub><code>{"screen": "page", "zoom": "The skills", "say": "Zoom to the *words* you name"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/17-screen.webp" width="100%" alt="The scene screen, style laptop"><br><b>screen</b> · laptop<br><sub><code>{"screen": "home", "style": "laptop", "with": "phone"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/18-screen.webp" width="100%" alt="The scene screen, style spin"><br><b>screen</b> · spin<br><sub><code>{"screen": "phone", "style": "spin"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/19-screen.webp" width="100%" alt="The scene screen, style glide"><br><b>screen</b> · glide<br><sub><code>{"screen": "page", "style": "glide"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/20-prompt.webp" width="100%" alt="The scene prompt"><br><b>prompt</b><br><sub><code>{"prompt": "Find the late invoices", "button": "Ask", "then": ["Reads the ledger", "Finds three", "Writes the mail"]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/21-chat.webp" width="100%" alt="The scene chat"><br><b>chat</b><br><sub><code>{"chat": ["Is it live?", "&gt; Yes, since 9:40.", "Wow."]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/22-code.webp" width="100%" alt="The scene code"><br><b>code</b><br><sub><code>{"code": ["$ npm i acme", "✓ installed", "$ acme start", "✓ ready on port 3000"], "title": "terminal"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/23-form.webp" width="100%" alt="The scene form"><br><b>form</b><br><sub><code>{"form": ["Work email: ana@acme.dev", "Plan: {Free|*Team*|Pro}", "Weekly report: on"], "button": "Create workspace"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/24-keys.webp" width="100%" alt="The scene keys"><br><b>keys</b><br><sub><code>{"keys": ["cmd", "K"], "say": "Everything, two keys away"}</code></sub></td>
</tr>
</table>

## Parts and features

Icons come from [Lucide](https://lucide.dev): write the name before the text, `zap:Fast`.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/25-pin.webp" width="100%" alt="The scene pin"><br><b>pin</b><br><sub><code>{"pin": ["waves:Swell", "wind:Wind", "umbrella:Rain", "map-pin:2,400 beaches", "sunrise:Every morning", "bell:Warnings", "ship:Tides", "thermometer:Water"], "say": "The logo *stands still*"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/26-cards.webp" width="100%" alt="The scene cards, style row"><br><b>cards</b> · row<br><sub><code>{"cards": ["zap:Fast", "shield-check:Safe", "plug:Open"], "style": "row"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/27-cards.webp" width="100%" alt="The scene cards, style carousel"><br><b>cards</b> · carousel<br><sub><code>{"cards": ["calendar:Plan", "users:Share", "bell:Remind", "chart-line:Measure"], "style": "carousel"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/28-cards.webp" width="100%" alt="The scene cards, style grid"><br><b>cards</b> · grid<br><sub><code>{"cards": ["lock:Private", "globe:Everywhere", "rocket:Quick", "heart:Kind", "leaf:Light", "star:Loved"], "style": "grid"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/29-cards.webp" width="100%" alt="The scene cards, style bento"><br><b>cards</b> · bento<br><sub><code>{"cards": [{"title": "Inbox", "text": "All in one place", "icon": "inbox"}, {"title": "Search", "text": "Finds it", "icon": "search"}, {"title": "Notes", "text": "Next to the mail", "icon": "notebook-pen"}, {"title": "Team", "text": "Who does what", "icon": "users"}], "style": "bento"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/30-cards.webp" width="100%" alt="The scene cards, style row"><br><b>cards</b> · row<br><sub><code>{"cards": [{"title": "Passed", "icon": "circle-check", "accent": "#17A34A"}, {"title": "Waits", "icon": "clock", "accent": "#F59E0B"}, {"title": "Failed", "icon": "circle-x", "accent": "#DC2626"}], "style": "row"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/31-cards.webp" width="100%" alt="The scene cards, style row"><br><b>cards</b> · row<br><sub><code>{"cards": [{"img": "pictures/print-08.jpg", "title": "Tall pictures"}, {"img": "pictures/crayon-06.jpg", "title": "make"}, {"img": "pictures/plans-05.jpg", "title": "tall cards"}], "style": "row"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/32-feature.webp" width="100%" alt="The scene feature"><br><b>feature</b><br><sub><code>{"feature": "zap:Instant start", "text": "One thing, shown large, with one line of text."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/33-list.webp" width="100%" alt="The scene list"><br><b>list</b><br><sub><code>{"list": ["The tests pass", "The numbers are true", "The text fits"], "say": "It *checks*"}</code></sub></td>
</tr>
</table>

## How it works

Logos of products: `brand:github`.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/34-flow.webp" width="100%" alt="The scene flow"><br><b>flow</b><br><sub><code>{"flow": ["file-text:Write", "eye:Review", "rocket:Ship"]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/35-layers.webp" width="100%" alt="The scene layers"><br><b>layers</b><br><sub><code>{"layers": ["App", "API", "Data"]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/36-hub.webp" width="100%" alt="The scene hub"><br><b>hub</b><br><sub><code>{"hub": ["brand:github", "brand:figma", "Webhooks", "mail:Mail"]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/37-logos.webp" width="100%" alt="The scene logos"><br><b>logos</b><br><sub><code>{"logos": ["brand:github:GitHub", "brand:figma:Figma", "brand:notion:Notion", "brand:linear:Linear", "brand:discord:Discord", "brand:stripe:Stripe", "brand:vercel:Vercel", "brand:python:Python"], "say": "Works with what you have"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/38-timeline.webp" width="100%" alt="The scene timeline"><br><b>timeline</b><br><sub><code>{"timeline": ["1990: Launched into orbit", "1993: First repair", "1995: The Pillars of Creation", "2004: Ultra Deep Field", "2009: Last service mission"], "say": "Five dates that matter"}</code></sub></td>
</tr>
</table>

## Numbers

Use only real numbers. Bars always begin at 0. A line can begin higher, and then it shows its scale.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/39-chart.webp" width="100%" alt="The scene chart"><br><b>chart</b><br><sub><code>{"chart": [2, 4, 9, 17], "x": ["Q1", "Q2", "Q3", "Q4"], "mark": 3, "say": "Bars, with *one* marked"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/40-chart.webp" width="100%" alt="The scene chart, style line"><br><b>chart</b> · line<br><sub><code>{"chart": [316, 326, 339, 354, 370, 390, 414, 427], "type": "line", "x": [1959, 2025], "axis": 300, "value": "427 ppm", "say": "A line, with its scale"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/41-chart.webp" width="100%" alt="The scene chart, style rows"><br><b>chart</b> · rows<br><sub><code>{"chart": [412, 388, 301, 254, 120], "x": ["Bengaluru", "Hyderabad", "Pune", "Chennai", "Kochi"], "type": "rows", "say": "Rows, for *names*"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/42-chart.webp" width="100%" alt="The scene chart, style donut"><br><b>chart</b> · donut<br><sub><code>{"chart": [58, 27, 15], "x": ["Editing", "Search", "Export"], "type": "donut", "say": "Parts of a *whole*"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/43-chart.webp" width="100%" alt="The scene chart, style dots"><br><b>chart</b> · dots<br><sub><code>{"chart": [73], "type": "dots", "say": "73 of 100"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/44-race.webp" width="100%" alt="The scene race"><br><b>race</b><br><sub><code>{"race": {"By hand": 240, "Acme": 4}, "unit": "min", "say": "The same work, on one *clock*"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/45-bill.webp" width="100%" alt="The scene bill"><br><b>bill</b><br><sub><code>{"bill": {"Video editor": 35, "Stock music": 17, "Voice tool": 22, "Clip maker": 29}, "unit": "$", "per": "a month", "now": "$0", "say": "Prices that add up"}</code></sub></td>
</tr>
</table>

## Two sides

The first side is crossed out. With `both` it is a comparison, and nothing is crossed out.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/46-versus.webp" width="100%" alt="The scene versus"><br><b>versus</b><br><sub><code>{"versus": [["Before", "Two weeks"], ["Now", "One *day*"]]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/47-versus.webp" width="100%" alt="The scene versus, style both"><br><b>versus</b> · both<br><sub><code>{"versus": [["Plan A", "Ten people"], ["Plan B", "One *script*"]], "style": "both"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/48-switch.webp" width="100%" alt="The scene switch"><br><b>switch</b><br><sub><code>{"switch": "Autopilot", "say": "It *runs itself*."}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/49-table.webp" width="100%" alt="The scene table"><br><b>table</b><br><sub><code>{"table": [["", "Acme", "Editor A", "Editor B"], ["Works offline", true, false, false], ["No account", true, true, false], ["Price a month", "$0", "$24", "$39"]], "say": "Side by side"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/50-compare.webp" width="100%" alt="The scene compare"><br><b>compare</b><br><sub><code>{"compare": ["pictures/old.png|Our old drawings", "pictures/new.png|Our new drawings"], "say": "One *slider*, two pictures"}</code></sub></td>
</tr>
</table>

## People and places

Quote only real persons with their exact words. The persons here are examples.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/51-quote.webp" width="100%" alt="The scene quote"><br><b>quote</b><br><sub><code>{"quote": "I write one line. I get one scene.", "by": "A name", "role": "Their role"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/52-posts.webp" width="100%" alt="The scene posts"><br><b>posts</b><br><sub><code>{"posts": [{"by": "A customer", "role": "Their role", "text": "The best thing is that ==it tells me what is wrong== and what is right."}, {"by": "One more", "role": "Their role", "text": "I changed one word and the film was new."}, {"by": "And one more", "role": "Their role", "text": "Short enough to read."}], "say": "Exact words"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/53-globe.webp" width="100%" alt="The scene globe"><br><b>globe</b><br><sub><code>{"globe": ["Berlin", "Mumbai", "Nairobi", "Tokyo"], "say": "Any city by *name*"}</code></sub></td>
</tr>
</table>

## Many things at the same time

A `wall` shows all that you have. A `desk` shows a bad day, then one sweep clears it.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/54-wall.webp" width="100%" alt="The scene wall, style tilt"><br><b>wall</b> · tilt<br><sub><code>{"wall": ["home", "pictures/print-08.jpg", "Words", "pictures/crayon-06.jpg", "page", "pictures/2-5d-14.jpg", "Pictures", "pictures/plans-05.jpg", "pictures/2-5d-09.jpg"], "style": "tilt"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/55-wall.webp" width="100%" alt="The scene wall, style tunnel"><br><b>wall</b> · tunnel<br><sub><code>{"wall": ["home", "pictures/print-08.jpg", "Words", "pictures/crayon-06.jpg", "page", "pictures/2-5d-14.jpg", "Pictures", "pictures/plans-05.jpg", "pictures/2-5d-09.jpg"], "style": "tunnel"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/56-desk.webp" width="100%" alt="The scene desk"><br><b>desk</b><br><sub><code>{"desk": ["Slack: Is this still on?", "Mail: Re: Re: contract", "Calendar: Moved again", "Sheet: 14 comments"], "say": "It *never stops*."}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/57-desk.webp" width="100%" alt="The scene desk, style notes"><br><b>desk</b> · notes<br><sub><code>{"desk": ["Call the bank", "Send the file!", "Ask Ana", "Pay rent"], "say": "Then one *sweep*.", "style": "notes"}</code></sub></td>
</tr>
</table>

## Stick figures

One line is one action, and it comes when the voice says its word. No picture and no model is needed. All actions are in [the reference](../skills/launch-film/references/brief.md#stick-figures).

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/58-stick.webp" width="100%" alt="The scene stick"><br><b>stick</b><br><sub><code>{"stick": ["Ana: walks in", "Ben: walks in", "both: shake hands", "Ana: says It works!"], "set": "street"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/59-stick.webp" width="100%" alt="The scene stick"><br><b>stick</b><br><sub><code>{"stick": ["types", "has an idea", "says What if a script did it?"], "set": "room"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/60-stick.webp" width="100%" alt="The scene stick"><br><b>stick</b><br><sub><code>{"stick": ["pushes a rock", "falls", "is sad"], "set": "hill", "say": "Every launch, *again*"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/61-stick.webp" width="100%" alt="The scene stick"><br><b>stick</b><br><sub><code>{"stick": ["Ana: runs in with a letter", "Ben: thinks", "Ana: gives a letter", "Ben: laughs"], "set": "nature"}</code></sub></td>
</tr>
</table>

## Pictures and footage

A picture can be a file, words to draw, or `search:` with words to find. It gets real depth. `live` makes a drawing move. For a `collage`, the script cuts the main thing out of each picture.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/62-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": "Mira leans over the wooden counter of a tiny umbrella shop with wide eyes, Kit sleeps curled up on the counter and lights her face gold, dark blue shop behind her", "live": "Kit breathes slowly in its sleep, its golden light grows and fades, Mira leans closer and blinks", "air": "none"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/63-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": "pictures/keeper.jpg", "move": "draw"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/64-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": "pictures/storm.jpg", "move": "orbit", "air": "rain"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/65-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": ["pictures/2-5d-01.jpg|Photo", "pictures/2-5d-14.jpg|prints", "pictures/2-5d-09.jpg|with names"]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/66-collage.webp" width="100%" alt="The scene collage"><br><b>collage</b><br><sub><code>{"collage": ["search: typewriter"], "say": "Cut out by the *script*"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/67-collage.webp" width="100%" alt="The scene collage, style rays"><br><b>collage</b> · rays<br><sub><code>{"collage": ["search: hubble telescope"], "style": "rays", "say": "Look *up*"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/68-collage.webp" width="100%" alt="The scene collage, style strip"><br><b>collage</b> · strip<br><sub><code>{"collage": ["search: globe", "search: space shuttle discovery"], "style": "strip", "say": "Old things, *new* story", "print": true}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/69-clip.webp" width="100%" alt="The scene clip"><br><b>clip</b><br><sub><code>{"clip": "../one-light-day/film-plain.mp4", "from": 8, "to": 11, "frame": "card", "say": "Real *footage*"}</code></sub></td>
</tr>
</table>

## The end, and two scenes together

`recap` shows the film again as a wall. `logo` is the last line.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/70-split.webp" width="100%" alt="The scene split"><br><b>split</b><br><sub><code>{"split": [{"say": "Two scenes"}, {"count": "1", "label": "frame"}]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/71-recap.webp" width="100%" alt="The scene recap"><br><b>recap</b><br><sub><code>{"recap": true, "say": "All of it, *again*."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/72-logo.webp" width="100%" alt="The scene logo"><br><b>logo</b><br><sub><code>{"logo": "The last line of the film.", "cta": "Start free"}</code></sub></td>
</tr>
</table>

## Cuts

The engine chooses a cut that fits both scenes, and lands it on the beat. To set one: `"via": "flood"`.

<table>
<tr>
<td width="25%"><img src="images/cuts/blur.webp" width="100%" alt="The cut blur"><br><code>blur</code></td>
<td width="25%"><img src="images/cuts/dots.webp" width="100%" alt="The cut dots"><br><code>dots</code></td>
<td width="25%"><img src="images/cuts/fade.webp" width="100%" alt="The cut fade"><br><code>fade</code></td>
<td width="25%"><img src="images/cuts/flash.webp" width="100%" alt="The cut flash"><br><code>flash</code></td>
</tr>
<tr>
<td width="25%"><img src="images/cuts/flood.webp" width="100%" alt="The cut flood"><br><code>flood</code></td>
<td width="25%"><img src="images/cuts/ink.webp" width="100%" alt="The cut ink"><br><code>ink</code></td>
<td width="25%"><img src="images/cuts/mosaic.webp" width="100%" alt="The cut mosaic"><br><code>mosaic</code></td>
<td width="25%"><img src="images/cuts/push.webp" width="100%" alt="The cut push"><br><code>push</code></td>
</tr>
<tr>
<td width="25%"><img src="images/cuts/slit.webp" width="100%" alt="The cut slit"><br><code>slit</code></td>
<td width="25%"><img src="images/cuts/stack.webp" width="100%" alt="The cut stack"><br><code>stack</code></td>
<td width="25%"><img src="images/cuts/stairs.webp" width="100%" alt="The cut stairs"><br><code>stairs</code></td>
<td width="25%"><img src="images/cuts/tear.webp" width="100%" alt="The cut tear"><br><code>tear</code></td>
</tr>
<tr>
<td width="25%"><img src="images/cuts/tide.webp" width="100%" alt="The cut tide"><br><code>tide</code></td>
<td width="25%"><img src="images/cuts/whip.webp" width="100%" alt="The cut whip"><br><code>whip</code></td>
<td width="25%"><img src="images/cuts/zoom.webp" width="100%" alt="The cut zoom"><br><code>zoom</code></td>
</tr>
</table>

Also: `cut`, and `dive`, `iris` and `carry`. These three need a shape in the scenes, for example a card or a logo.

## Grounds, looks and drawing styles

See [the guide](guide.md#looks-grounds-and-cuts).
