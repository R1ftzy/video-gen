# All scenes

Each picture is one line of a brief. All of them come from [one film](../films/scenes/brief.json).

One kind is not shown here: `talk` shows a person who speaks in your own recording, see [the guide](guide.md#voice).

[Words](#words) · [Your product](#your-product) · [Parts and features](#parts-and-features) · [How it works](#how-it-works) · [Numbers](#numbers) · [Two sides](#two-sides) · [People and places](#people-and-places) · [Many things at the same time](#many-things-at-the-same-time) · [Pictures and footage](#pictures-and-footage) · [The end, and two scenes together](#the-end-and-two-scenes-together) · [Cuts](#cuts)

## Words

Words come one after the other. With a voice, each word comes when it is spoken.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/01-say.webp" width="100%" alt="The scene say"><br><b>say</b><br><sub><code>{"say": "Deploys in *12 seconds*."}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/02-say.webp" width="100%" alt="The scene say, style follow"><br><b>say</b> · follow<br><sub><code>{"say": "The camera follows the *words*, one after the other", "style": "follow"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/03-say.webp" width="100%" alt="The scene say, style left"><br><b>say</b> · left<br><sub><code>{"say": "Set to the *left*, with a small line below", "sub": "This is the small line", "style": "left"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/04-say.webp" width="100%" alt="The scene say, style solid"><br><b>say</b> · solid<br><sub><code>{"say": "Solid", "style": "solid"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/05-say.webp" width="100%" alt="The scene say, style giant"><br><b>say</b> · giant<br><sub><code>{"say": "*Giant*.", "style": "giant"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/06-say.webp" width="100%" alt="The scene say, style rows"><br><b>say</b> · rows<br><sub><code>{"say": "Rows of words", "style": "rows"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/07-say.webp" width="100%" alt="The scene say, style particles"><br><b>say</b> · particles<br><sub><code>{"say": "Particles", "style": "particles"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/08-beat.webp" width="100%" alt="The scene beat"><br><b>beat</b><br><sub><code>{"beat": ["Plan.", "Build.", "Ship."]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/09-count.webp" width="100%" alt="The scene count"><br><b>count</b><br><sub><code>{"count": "99.9%", "label": "a number that counts up"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/10-roll.webp" width="100%" alt="The scene roll"><br><b>roll</b><br><sub><code>{"roll": ["launches", "stories", "reels", "tutorials", "teasers"], "say": "Made for"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/11-chapter.webp" width="100%" alt="The scene chapter"><br><b>chapter</b><br><sub><code>{"chapter": "A chapter", "sub": "It opens a new part of the film"}</code></sub></td>
</tr>
</table>

## Your product

`home`, `page` and `phone` are the pictures that the script takes of your site. You can also name your own image file. `click` and `zoom` take exact words from the picture.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/12-screen.webp" width="100%" alt="The scene screen"><br><b>screen</b><br><sub><code>{"screen": "home", "click": "README"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/13-screen.webp" width="100%" alt="The scene screen"><br><b>screen</b><br><sub><code>{"screen": "page", "zoom": "The skills", "say": "Zoom to the *words* you name"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/14-screen.webp" width="100%" alt="The scene screen, style laptop"><br><b>screen</b> · laptop<br><sub><code>{"screen": "home", "style": "laptop", "with": "phone"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/15-screen.webp" width="100%" alt="The scene screen, style spin"><br><b>screen</b> · spin<br><sub><code>{"screen": "phone", "style": "spin"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/16-screen.webp" width="100%" alt="The scene screen, style glide"><br><b>screen</b> · glide<br><sub><code>{"screen": "page", "style": "glide"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/17-prompt.webp" width="100%" alt="The scene prompt"><br><b>prompt</b><br><sub><code>{"prompt": "Find the late invoices", "button": "Ask", "then": ["Reads the ledger", "Finds three", "Writes the mail"]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/18-chat.webp" width="100%" alt="The scene chat"><br><b>chat</b><br><sub><code>{"chat": ["Is it live?", "&gt; Yes, since 9:40.", "Wow."]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/19-code.webp" width="100%" alt="The scene code"><br><b>code</b><br><sub><code>{"code": ["$ npm i acme", "✓ installed", "$ acme start", "✓ ready on port 3000"], "title": "terminal"}</code></sub></td>
</tr>
</table>

## Parts and features

Icons come from [Lucide](https://lucide.dev): write the name before the text, `zap:Fast`.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/20-cards.webp" width="100%" alt="The scene cards, style row"><br><b>cards</b> · row<br><sub><code>{"cards": ["zap:Fast", "shield-check:Safe", "plug:Open"], "style": "row"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/21-cards.webp" width="100%" alt="The scene cards, style carousel"><br><b>cards</b> · carousel<br><sub><code>{"cards": ["calendar:Plan", "users:Share", "bell:Remind", "chart-line:Measure"], "style": "carousel"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/22-cards.webp" width="100%" alt="The scene cards, style grid"><br><b>cards</b> · grid<br><sub><code>{"cards": ["lock:Private", "globe:Everywhere", "rocket:Quick", "heart:Kind", "leaf:Light", "star:Loved"], "style": "grid"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/23-cards.webp" width="100%" alt="The scene cards, style bento"><br><b>cards</b> · bento<br><sub><code>{"cards": [{"title": "Inbox", "text": "All in one place", "icon": "inbox"}, {"title": "Search", "text": "Finds it", "icon": "search"}, {"title": "Notes", "text": "Next to the mail", "icon": "notebook-pen"}, {"title": "Team", "text": "Who does what", "icon": "users"}], "style": "bento"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/24-cards.webp" width="100%" alt="The scene cards, style row"><br><b>cards</b> · row<br><sub><code>{"cards": [{"img": "print-08.jpg", "title": "Tall pictures"}, {"img": "crayon-06.jpg", "title": "make"}, {"img": "plans-05.jpg", "title": "tall cards"}], "style": "row"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/25-feature.webp" width="100%" alt="The scene feature"><br><b>feature</b><br><sub><code>{"feature": "zap:Instant start", "text": "One thing, shown large, with one line of text."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/26-list.webp" width="100%" alt="The scene list"><br><b>list</b><br><sub><code>{"list": ["The tests pass", "The numbers are true", "The text fits"], "say": "It *checks*"}</code></sub></td>
</tr>
</table>

## How it works

Logos of products: `brand:github`.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/27-flow.webp" width="100%" alt="The scene flow"><br><b>flow</b><br><sub><code>{"flow": ["file-text:Write", "eye:Review", "rocket:Ship"]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/28-layers.webp" width="100%" alt="The scene layers"><br><b>layers</b><br><sub><code>{"layers": ["App", "API", "Data"]}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/29-hub.webp" width="100%" alt="The scene hub"><br><b>hub</b><br><sub><code>{"hub": ["brand:github", "brand:figma", "Webhooks", "mail:Mail"]}</code></sub></td>
</tr>
</table>

## Numbers

Use only real numbers. Bars always begin at 0. A line can begin higher, and then it shows its scale.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/30-chart.webp" width="100%" alt="The scene chart"><br><b>chart</b><br><sub><code>{"chart": [2, 4, 9, 17], "x": ["Q1", "Q2", "Q3", "Q4"], "mark": 3, "say": "Bars, with *one* marked"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/31-chart.webp" width="100%" alt="The scene chart"><br><b>chart</b><br><sub><code>{"chart": [316, 326, 339, 354, 370, 390, 414, 427], "type": "line", "x": [1959, 2025], "axis": 300, "value": "427 ppm", "say": "A line, with its scale"}</code></sub></td>
</tr>
</table>

## Two sides

The first side is crossed out. With `both` it is a comparison, and nothing is crossed out.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/32-versus.webp" width="100%" alt="The scene versus"><br><b>versus</b><br><sub><code>{"versus": [["Before", "Two weeks"], ["Now", "One *day*"]]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/33-versus.webp" width="100%" alt="The scene versus, style both"><br><b>versus</b> · both<br><sub><code>{"versus": [["Plan A", "Ten people"], ["Plan B", "One *script*"]], "style": "both"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/34-switch.webp" width="100%" alt="The scene switch"><br><b>switch</b><br><sub><code>{"switch": "Autopilot", "say": "It *runs itself*."}</code></sub></td>
</tr>
</table>

## People and places

Quote only real persons with their exact words. The persons here are examples.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/35-quote.webp" width="100%" alt="The scene quote"><br><b>quote</b><br><sub><code>{"quote": "I write one line. I get one scene.", "by": "A name", "role": "Their role"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/36-globe.webp" width="100%" alt="The scene globe"><br><b>globe</b><br><sub><code>{"globe": ["Berlin", "Mumbai", "Nairobi", "Tokyo"], "say": "Any city by *name*"}</code></sub></td>
</tr>
</table>

## Many things at the same time

A `wall` shows all that you have. A `desk` shows a bad day, then one sweep clears it.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/37-wall.webp" width="100%" alt="The scene wall, style tilt"><br><b>wall</b> · tilt<br><sub><code>{"wall": ["home", "print-08.jpg", "Words", "crayon-06.jpg", "page", "2-5d-14.jpg", "Pictures", "plans-05.jpg", "2-5d-09.jpg"], "style": "tilt"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/38-wall.webp" width="100%" alt="The scene wall, style tunnel"><br><b>wall</b> · tunnel<br><sub><code>{"wall": ["home", "print-08.jpg", "Words", "crayon-06.jpg", "page", "2-5d-14.jpg", "Pictures", "plans-05.jpg", "2-5d-09.jpg"], "style": "tunnel"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/39-desk.webp" width="100%" alt="The scene desk"><br><b>desk</b><br><sub><code>{"desk": ["Slack: Is this still on?", "Mail: Re: Re: contract", "Calendar: Moved again", "Sheet: 14 comments"], "say": "It *never stops*."}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/40-desk.webp" width="100%" alt="The scene desk, style notes"><br><b>desk</b> · notes<br><sub><code>{"desk": ["Call the bank", "Send the file!", "Ask Ana", "Pay rent"], "say": "Then one *sweep*.", "style": "notes"}</code></sub></td>
</tr>
</table>

## Pictures and footage

A picture can be a file, words to draw, or `search:` with words to find. It gets real depth.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/41-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": "lamp.jpg", "move": "draw"}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/42-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": "moon.jpg", "move": "orbit", "air": "snow"}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/43-picture.webp" width="100%" alt="The scene picture"><br><b>picture</b><br><sub><code>{"picture": ["2-5d-01.jpg|Photo", "2-5d-14.jpg|prints", "2-5d-09.jpg|with names"]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/44-clip.webp" width="100%" alt="The scene clip"><br><b>clip</b><br><sub><code>{"clip": "../one-light-day/film-plain.mp4", "from": 8, "to": 11, "frame": "card", "say": "Real *footage*"}</code></sub></td>
</tr>
</table>

## The end, and two scenes together

`recap` shows the film again as a wall. `logo` is the last line.

<table>
<tr>
<td width="50%" valign="top"><img src="images/scenes/45-split.webp" width="100%" alt="The scene split"><br><b>split</b><br><sub><code>{"split": [{"say": "Two scenes"}, {"count": "1", "label": "frame"}]}</code></sub></td>
<td width="50%" valign="top"><img src="images/scenes/46-recap.webp" width="100%" alt="The scene recap"><br><b>recap</b><br><sub><code>{"recap": true, "say": "All of it, *again*."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="images/scenes/47-logo.webp" width="100%" alt="The scene logo"><br><b>logo</b><br><sub><code>{"logo": "The last line of the film.", "cta": "Start free"}</code></sub></td>
</tr>
</table>

## Cuts

The engine chooses a cut that fits both scenes, and lands it on the beat. To set one: `"via": "flood"`.

<table>
<tr><td width="25%"><img src="images/cuts/blur.webp" width="100%" alt="The cut blur"><br><code>blur</code></td><td width="25%"><img src="images/cuts/dots.webp" width="100%" alt="The cut dots"><br><code>dots</code></td><td width="25%"><img src="images/cuts/fade.webp" width="100%" alt="The cut fade"><br><code>fade</code></td><td width="25%"><img src="images/cuts/flash.webp" width="100%" alt="The cut flash"><br><code>flash</code></td></tr>
<tr><td width="25%"><img src="images/cuts/flood.webp" width="100%" alt="The cut flood"><br><code>flood</code></td><td width="25%"><img src="images/cuts/ink.webp" width="100%" alt="The cut ink"><br><code>ink</code></td><td width="25%"><img src="images/cuts/mosaic.webp" width="100%" alt="The cut mosaic"><br><code>mosaic</code></td><td width="25%"><img src="images/cuts/push.webp" width="100%" alt="The cut push"><br><code>push</code></td></tr>
<tr><td width="25%"><img src="images/cuts/slit.webp" width="100%" alt="The cut slit"><br><code>slit</code></td><td width="25%"><img src="images/cuts/stack.webp" width="100%" alt="The cut stack"><br><code>stack</code></td><td width="25%"><img src="images/cuts/stairs.webp" width="100%" alt="The cut stairs"><br><code>stairs</code></td><td width="25%"><img src="images/cuts/tear.webp" width="100%" alt="The cut tear"><br><code>tear</code></td></tr>
<tr><td width="25%"><img src="images/cuts/whip.webp" width="100%" alt="The cut whip"><br><code>whip</code></td><td width="25%"><img src="images/cuts/zoom.webp" width="100%" alt="The cut zoom"><br><code>zoom</code></td></tr>
</table>

Also: `cut`, and `dive`, `iris` and `carry`. These three need a shape in the scenes, for example a card or a logo.

## Grounds, looks and drawing styles

See [the guide](guide.md#looks-grounds-and-cuts).
