# The brief: all fields

`brief.json` is one object. `scenes` is a list with one object for each scene. A wrong name gives a clear message, so do not guess: run `sheet`.

## Motion graphics or realistic

Decide this one time for each film.

- **Motion graphics** (almost every film): launch, demo, explainer, data, changelog, story. The engine draws flat graphics on plain grounds. Blender is not used.
- **Realistic**: only when the user asks for a realistic film. Write `"real": {}` at the top of the brief. Then Blender can draw the place behind a scene. Words, cards, charts and logos stay flat. See "Realistic films".

## The film

| Field | Value |
|---|---|
| `name`, `url` | shown on the last scene |
| `accent` | one hex colour. The script makes all other colours from it. With a list of two, `["#5B4BFF", "#FF5BB0"]`, the marked words run from the first colour to the second |
| `look` | see "Looks". Without it the script takes one that it did not use for some time |
| `type`, `font` | `Geist` `Instrument` `Bricolage` `Hanken` `Serif`, or a font file in the folder |
| `icon`, `logo` | a Lucide name (`rocket`), or an image file in the folder |
| `size`, `fps` | `16:9` `9:16` `1:1` `4:5`; 60 |
| `music` | `auto` `pulse` `bright` `warm` `drive` `calm` `story` `none`, or a music file (its beat is found) |
| `bpm`, `seed` | numbers; another `seed` gives other choices for all scenes |
| `voice`, `speed`, `said`, `captions` | see "Voice". `captions`: `true` always, `false` never. Without it: in tall films and under a speaking face, but not where the scene itself shows the words. The scene keeps a free place for them |
| `style`, `cast` | see "Drawn pictures" |
| `world`, `fx`, `warm` | the same ground or the same word movement for all scenes; `warm: true` gives cream instead of white |

## Looks

| Look | What it is |
|---|---|
| `studio` | clean, light, quiet. Good for most products |
| `bloom` | white, and the brand colour rises from below. Thin black words, one strong word that glows |
| `night` | dark with one light |
| `flat` `pastel` `vivid` | solid colours: strong, soft, or all of them |
| `paper` | warm and printed |
| `swiss` `mono` | strict posters: one colour, or black and white |
| `field` | a landscape woven of small cells, typed words, white cards. Choose the landscape with `world` |
| `story` `terminal` `zine` | warm with a serif; a code window; a cut-out magazine |

`field`, `story`, `terminal` and `zine` are used only when you ask for them. A ground is plain, or it has one soft light, one gradient or one landscape. It never has patterns.

## Every scene

| Field | Value |
|---|---|
| `vo` | what the voice says in this scene |
| `hold` | extra seconds at the end |
| `tone` | `light` `tint` `dark` `accent` |
| `world` | the ground: `plain` `bloom` `glow` `horizon` `aurora` `silk` `rings` `beams` `rays` `waves` `grid` `dots`; a landscape: `hills` `sky` `dusk` `peaks` `meadow` `dunes`; or your own picture: a file, `draw: words`, `search: words` |
| `via` | how the scene comes in: `cut` `fade` `flash` `blur` `zoom` `push` `flood` `stairs` `dive` `iris` `stack` `slit` `mosaic` `whip` `carry` `ink` `tear` `dots` `tide` |
| `fx` | how words appear: `blur` `rise` `zoom` `wave` `glow` `neon` `caret` `block` `decode` `snap` |
| `feel` | for the music of a story: `calm` `wonder` `sad` `dark` `hope` `triumph` `still`. Without it the script reads the words |
| `corner` | `true`: the speaker of a recording stays in a corner |
| `friend`, `side` | `"Mira: points up"`: a character from `cast` stands beside the scene; `left` or `right` |

## Marks in words

`*accent*` · `_serif_` · `==marker==` · `~struck out~` · `((circled by a pen))` · `[[in a selection box]]` · `[icon:Label]` a small label in the line · `[Mira:waves]` a character in the line · `{one|two|three}` changing words · `\n` new line. In lists and cards: `icon:Text`, and `Text|second line`. Icon names: lucide.dev; brands: `brand:github`.

## Kinds of scenes

| Kind | Its value | Other fields |
|---|---|---|
| `say` | words, or a list of lines | `sub`; `style`: `center` `center2` `follow` `left` `solid` (3D letters) `giant` `rows` `particles` |
| `beat` | 2 to 5 very short lines, one for each beat | `pace` |
| `mask` | one or two short words, giant. The letters are windows, and the camera comes out of one of them | `say` under it. In the letters: `text`, small lines that run (without it, the words of the film), or `img`, a picture |
| `pin` | 4 to 12 things of 1 to 3 words, three or more with an icon: `"map-pin:2,400 beaches"`. The logo stands still in the centre, and about 25 flat scenes cut around it on the beat. Put `logo` after it: the same logo goes on | `say`: a last line under the logo |
| `count` | a number as it must be read: `"99.9%"`, `"80k+"` | `label` |
| `roll` | words that roll by | `say` before them |
| `chapter` | a title | `sub`, `accent` (a colour for this chapter), `style` as in `say` |
| `screen` | a picture name (`home`, `page`, `phone`, a section) or an image file | `say`; `click`, `zoom`, `scroll`: exact words on the picture; `tag`; `with`: a second picture; `frame`: `phone` or `browser`; `url`; `style`: `flat` `laptop` `spin` `glide` |
| `prompt` | what the user types | `button`, `then`: a list of steps |
| `form` | lines: `"Email: ada@acme.dev"`, `"Plan: {Free\|*Team*\|Pro}"`, `"Reminders: on"` | `say`, `button` |
| `chat` | messages; `> ` starts the answer of the other side | `say` |
| `code` | lines; `$ ` is typed, `✓ ` is a result | `title`, `say` |
| `keys` | the keys of a shortcut: `["cmd", "K"]` | `say` |
| `doc` | a page of text. The camera goes to the `==marked==` words | `title`, `from` |
| `cards` | 2 to 6 of `"icon:Text"` or `{"title", "text", "icon", "img", "accent"}` | `say`; `style`: `row` `carousel` `grid` `bento`. `accent`: `"#17A34A"` gives one card its own colour (good, fair, stop). When every card has a tall `img` (phone screenshots, posters), the cards take the shape of the pictures |
| `feature` | `"icon:Title"` | `text`, `img` |
| `list` | lines with a check mark | `say` |
| `flow`, `layers`, `hub` | steps; layers from top to bottom; things around the product | `say` |
| `timeline` | up to 9 events: `"1969: Moon landing"` | `say` |
| `logos` | what it works with: `"brand:github"`, `"brand:slack"`, or logo files | `say` |
| `chart` | real numbers | `type`: `bars` `line` `rows` `donut` `dots` (`[73]` is 73 of 100); `x`: labels, or the first and the last year `[1959, 2025]`; `notes`: `{"1988": "352"}` a label at that point; `value` shown at the end; `axis`: the first number of a line's scale, which is then shown (bars begin at 0); `mark` which bar; `unit`; `say`: the title. With a voice, each bar and each note comes at its `^` |
| `race` | the same work on one clock, less is better: `{"By hand": 240, "Acme": 4}` | `say`, `unit` |
| `table` | rows; the first row names the columns; `true` and `false` are a tick and a cross; the second column is the product | `say` |
| `bill` | prices that add up: `{"Editor": 1200, "Voice": 400}` | `say`, `unit`, `per`, `now`: the new price |
| `versus` | `[["Before", "..."], ["Now", "..."]]` | the first side is crossed out. `style`: `both`: a comparison, nothing is crossed out |
| `switch` | the name of a setting. A cursor turns it on, and the whole frame changes | `say`: the line after the change |
| `quote` | exact words | `by`, `role`, `img` |
| `posts` | the exact words of some people: `"Ada Lovelace: It works."`, or `{"by", "role", "text", "img"}` | `say` |
| `globe` | names of cities | `say` |
| `wall` | pictures and words | `say`; `style`: `tilt` `tunnel` |
| `desk` | things that disturb: `"Slack: Is it live?"`, notes, windows. They pile up, then one sweep clears them | `say` after the sweep; `style`: `windows` `alerts` `notes` |
| `picture` | words to draw, `search: words`, a file, or a list of these (photo prints; `"text\|label"`) | see "Drawn pictures". A picture gets real depth, so a flat image (a screenshot, a diagram, a page) goes into `screen` |
| `collage` | 1 to 6 pictures: `"draw: a red telephone"`, `"search: astronaut"`, a file. The script cuts the main thing out of each one | `say`; `print`: `true` gives black dots as in a newspaper; `style`: `disc` `strip` `rays` |
| `compare` | two pictures under one slider: `["old.jpg\|1950", "new.jpg\|Today"]` | `say` |
| `clip` | `search: words`, or a video file | `from`, `to`, `secs`, `say`, `frame`: `card`; `sound`: `true` |
| `talk` | `true`: the speaker of the recording | `say`, `name`, `role`; `style`: `card` |
| `split` | two scenes side by side | |
| `stick` | a small story with stick figures: up to 8 actions of up to 3 figures: `["Ana: walks in", "Ben: holds a key", "both: shake hands", "Ana: says It works!"]`. A line without a name goes on with the same figure. Each action comes at its `^` | `say`: a title; `set`: `street` `hill` `stairs` `room` `night` `nature` |
| `recap`, `logo` | `true`; the last line of the film | `say`; `cta`, `url` |
| `model` | only with `real`: your own 3D file | `say`, `play`; see "Realistic films" |

Video, voice and music files can be in the film folder or in another folder: `"clip": "../footage/demo.mp4"`. Pictures, logos and fonts must be in the film folder.

## Voice

`"voice"`: `founder` `clear` `bright` `deep` `story` `tale` are spoken on this computer, with no account. `speed`: 0.8 to 1.2. A file (`founder.mp4`, `voice.wav`) is a recording: `clip.py FILE` prints its lines, and `vo` holds line numbers: `"3-5"`.

The voice sets the time of the whole film. The words, cards and numbers on the screen appear when they are spoken. `^` before a word in `vo` brings the next part at that word. `<0.5>` is a pause in seconds. Write numbers and short forms as people read them: `$49 a month`, `24/7`, `1990`, `3-5 days`, `acme.dev`, `FAQ`. The voice says them correctly, and the captions show the figures. `"said": {"Weespy": "wee spy"}` gives a new name its sound. 90 seconds is about 230 words for a launch and 180 for a story. The music becomes quiet under the voice.

A scene with only `vo` shows the spoken words.

## Free pictures and footage

`search:` looks at the pictures, not only at their titles, and it finds the best seconds of a film. If nothing shows your words, it says so and the scene keeps its words.

- `{"clip": "search: rocket launch"}`: Wikimedia Commons and NASA.
- `{"clip": "search: old: busy street with cars"}`: a moment from films of about 1930 to 1970 in the public domain.
- `{"picture": "search: storm at sea painting"}`: with a word such as painting, drawing or print, also the Art Institute of Chicago.
- Everyday scenes of today (an office, a kitchen) are rare in free sources. Let them be drawn, use the user's own video, or ask for a free `PEXELS_API_KEY`.

## Stick figures

`stick` needs no pictures and no model. The figures are lines that the script moves, so a scene is ready at once. Write one action in a line: a name, a colon and a verb.

- With a way: `walks in`, `runs out`, `climbs`, `pushes a rock`. Without `in` or `out`, one figure alone goes on the spot and the place goes by.
- With a thing: `holds a key`, `carries a box`, `gives a letter`, `walks in with a flag`. The thing is a noun that has an icon at lucide.dev.
- With words: `says It works!`, or a colon after any verb: `waves: Hello!`. Keep them under 8 words.
- Alone: `waves` `points` `explains` `types` `sits` `thinks` `has an idea` `shrugs` `cheers` `laughs` `is sad` `is angry` `falls` `sleeps` `phones` `shakes hands` `dances` `waits`.
- `both:` or `all:` moves all figures. The first figure is plain, the second has hair, the third has a cap.
- The field `wear` of the film dresses figures by name, in all scenes: `{"Ravi": "tilak", "Imran": "cap"}`. `tilak` is an orange mark on the forehead, `cap` is a black prayer cap.

## Drawn pictures

The computer draws them itself, with no account. One time for each computer: `$S/draw.py --setup` (12 GB; with `--move` 24 GB, for `live`). Without a graphics card a picture needs about one minute on 64 cores. It is kept.

- `style` of the film. For people take `film` (realistic, used when you name none) or `anime`. Others: `storybook` `manga` `comic` `noir` `ink` `watercolor` `oil` `concept` `paper` `collage` `clay` `iso` `pixel` `retro` `riso` `pencil`, or your own words: how it is drawn, not the time of day or the weather, because it is added to every picture.
- Say what is there, where the light comes from and which colours meet. Do not write what must not be there: the model draws what it reads.
- `cast`: `{"Mira": "a young engineer, short black hair with a blue streak, brown eyes, round glasses, a yellow raincoat"}`. A name begins with a capital letter. The character stays the same in all pictures, so name all that is always seen: age, size, hair, eyes and each piece of clothing. What you do not name changes from picture to picture. Say how somebody looks, not what the work is: "a lighthouse keeper" puts a lighthouse into each picture. A character is a person or an animal that looks real or is drawn as in an anime film. Do not invent a mascot: no doll, no toy, no round creature with big eyes, unless the user asks for one.
- `move`: `push` `pull` `left` `right` `up` `down` `orbit` `still` `draw`. The picture has real depth.
  `draw`: a pencil draws the lines of the picture, then the colour runs in. Good for the first picture of a story.
- `behind`: one or two giant words between the figure and the background.
- `air`: `snow` `rain` `dust` `embers` `fireflies` `leaves` `petals` `bubbles` `stars` `fog` `oldfilm` `none`. It also has a sound.
- `live`: words that say what moves. The figure then moves for real. Some minutes for each picture. Name steady movement: walks, runs, waves, breathes, blinks, hair in the wind. A leap, a fight, or a thing that leaves the picture falls apart.
- `spot`: `[x, y, "label"]`: the camera goes to this point and a pen draws a ring around it.
- `say` and `place`: `center`, `name` and `role`: words on the picture. `take: 2`: draw it again in another way.
- `cards`, `wall` and `feature` take `"img": "draw: words"` or `"search: words"` too. In `cards`, `"draw: a red fox|Fast"` is a card with a picture and a title.

## Realistic films

With `"real": {}` at the top of the brief, Blender draws the place behind a scene. It draws only the place: all words, cards, charts, windows and logos stay flat graphics in front of it. Drawn pictures get the colours of a cinema film. The first use fetches Blender (0.4 GB).

`{"say": "A sea at *sunset*", "world": "sunset"}`. A `world` at the top of the brief gives all scenes one place. Scenes that follow each other in one place share one shot.

| `world` | The place |
|---|---|
| `sea` `sunset` | open water, by day and in the evening |
| `mountains` | snow on rocks, and high peaks |
| `forest` `winter` | tall trees in fog; trees in snow |
| `night` | the stars above dark hills |
| `city` | a wet street in the evening |
| `desk` `gallery` | a wooden table; a room with light through a window |
| `stage` | three beams of light in the colour of the brand |

These kinds bring their own ground and show no place: `picture` `clip` `talk` `wall` `collage` `compare` `versus` `split` `mask` `beat` `pin` `switch` `desk` `stick` `recap`.

`{"model": "fox.glb", "play": "Walk", "world": "city"}` shows your own 3D file (`.glb` `.gltf` `.obj` `.stl` `.ply` `.fbx` `.usdz`) in `city`, `desk`, `gallery` or `stage`. A figure repeats its movement until the scene ends; `play` names one of several. When it walks, runs or rolls, the ground goes by. Take movements without "root motion".

These fields stand in `real`, for all places of the film:

| Field | Value |
|---|---|
| `grade` | the colours: `none` `clean` `film` `teal` `warm` `cold` `vivid` `bleach` `noir` |
| `air` | `dust` `embers` `snow` `confetti` `bubbles` `none` |
| `haze`, `blur` | 0 to 1: haze that shows the light; motion blur |
| `key`, `power` | 0 to 4: the lamps; the light of the sky |
| `quality` | `fast` `good` `best` |
