# The brief: all fields

`brief.json` is one object. `scenes` is a list with one object for each scene. A wrong name gives a clear message, so do not guess: run `sheet`.

## The film

| Field | Value |
|---|---|
| `name`, `url` | shown on the last scene |
| `accent` | one hex colour. The script makes all other colours from it. With a list of two, `["#5B4BFF", "#FF5BB0"]`, the marked words run from the first colour to the second |
| `look` | `studio` clean and light, `paper` warm and printed, `night` dark and glowing, `vivid` full colours, `mono` strict and technical, `story` warm, serif, soft cuts. `story` is used only when you ask for it |
| `type`, `font` | `Geist` `Instrument` `Bricolage` `Hanken` `Serif`, or a font file in the folder |
| `icon`, `logo` | a Lucide name (`rocket`), or an image file in the folder |
| `size`, `fps` | `16:9` `9:16` `1:1` `4:5`; 60 |
| `music` | `auto` `pulse` `bright` `warm` `drive` `calm` `story` `none`, or a music file (its beat is found) |
| `bpm`, `seed` | numbers; another `seed` gives other choices for all scenes |
| `voice`, `speed`, `captions` | see "Voice". `captions`: `true` always, `false` never; without it, only where the spoken words are not on the screen |
| `style`, `cast` | see "Drawn pictures" |
| `world`, `fx`, `warm` | the same ground or the same word movement for all scenes; `warm: true` gives cream instead of white |

## Every scene

| Field | Value |
|---|---|
| `vo` | what the voice says in this scene |
| `hold` | extra seconds at the end |
| `tone` | `light` `tint` `dark` `accent` |
| `world` | `plain` `glow` `horizon` `grid` `dots` `aurora` `rays` `rings` `waves` `beams` `silk` |
| `via` | how the scene comes in: `cut` `fade` `flash` `blur` `zoom` `push` `flood` `stairs` `dive` `iris` `stack` `slit` `mosaic` `whip` `carry` `ink` `tear` `dots` |
| `fx` | how words appear: `blur` `rise` `zoom` `wave` `glow` `block` `decode` `snap` |
| `feel` | for the music of a story: `calm` `wonder` `sad` `dark` `hope` `triumph` `still`. Without it the script reads the words |
| `corner` | `true`: the speaker of a recording stays in a corner |
| `friend`, `side` | `"Pip: points up"`: a figure from `cast` stands beside the scene; `left` or `right` |

## Marks in words

`*accent*` · `_serif_` · `==marker==` · `~struck out~` · `((circled by a pen))` · `[[in a selection box]]` · `[icon:Label]` a small label in the line · `[Pip:waves]` a figure in the line · `{one|two|three}` changing words · `\n` new line. In lists and cards: `icon:Text`, and `Text|second line`. Icon names: lucide.dev; brands: `brand:github`.

## Kinds of scenes

| Kind | Its value | Other fields |
|---|---|---|
| `say` | words, or a list of lines | `sub`; `style`: `center` `center2` `follow` `left` `solid` (3D letters) `giant` `rows` `particles` |
| `beat` | 2 to 5 very short lines, one for each beat | `pace` |
| `count` | a number as it must be read: `"99.9%"`, `"80k+"` | `label` |
| `roll` | words that roll by | `say` before them |
| `chapter` | a title | `sub`, `accent` (a colour for this chapter), `style` as in `say` |
| `screen` | a picture name (`home`, `page`, `phone`, a section) or an image file | `say`; `click`, `zoom`, `scroll`: exact words on the picture; `tag`; `with`: a second picture; `frame`: `phone` or `browser`; `url`; `style`: `flat` `laptop` `spin` `glide` |
| `prompt` | what the user types | `button`, `then`: a list of steps |
| `chat` | messages; `> ` starts the answer of the other side | `say` |
| `code` | lines; `$ ` is typed, `✓ ` is a result | `title`, `say` |
| `cards` | 2 to 6 of `"icon:Text"` or `{"title", "text", "icon", "img"}` | `say`; `style`: `row` `carousel` `grid` `bento`. When every card has a tall `img` (phone screenshots, posters), the cards take the shape of the pictures |
| `feature` | `"icon:Title"` | `text`, `img` |
| `list` | lines with a check mark | `say` |
| `flow`, `layers`, `hub` | steps; layers from top to bottom; things around the product | `say` |
| `chart` | real numbers | `type`: `bars` `line`; `x`: labels, or the first and the last year `[1959, 2025]`; `notes`: `{"1988": "352"}` a label at that point; `value` shown at the end; `axis`: the first number of a line's scale, which is then shown (bars begin at 0); `mark` which bar; `say`: the title with the unit. With a voice, each bar and each note comes at its `^` |
| `versus` | `[["Before", "..."], ["Now", "..."]]` | the first side is crossed out. `style`: `both`: a comparison, nothing is crossed out |
| `switch` | the name of a setting. A cursor turns it on, and the whole frame changes | `say`: the line after the change |
| `quote` | exact words | `by`, `role`, `img` |
| `globe` | names of cities | `say` |
| `wall` | pictures and words | `say`; `style`: `tilt` `tunnel` |
| `desk` | things that disturb: `"Slack: Is it live?"`, notes, windows. They pile up, then one sweep clears them | `say` after the sweep; `style`: `windows` `alerts` `notes` |
| `picture` | words to draw, `search: words`, a file, or a list of these (photo prints; `"text\|label"`) | see "Drawn pictures". A picture gets real depth, so a flat image (a screenshot, a diagram, a page) goes into `screen` |
| `clip` | `search: words`, or a video file | `from`, `to`, `secs`, `say`, `frame`: `card`; `sound`: `true` |
| `talk` | `true`: the speaker of the recording | `say`, `name`, `role`; `style`: `card` |
| `split` | two scenes side by side | |
| `recap`, `logo` | `true`; the last line of the film | `say`; `cta`, `url` |

Video, voice and music files can be in the film folder or in another folder: `"clip": "../footage/demo.mp4"`. Pictures, logos and fonts must be in the film folder.

## Voice

`"voice"`: `founder` `clear` `bright` `deep` `story` `tale` are spoken on this computer, with no account. `speed`: 0.8 to 1.2. A file (`founder.mp4`, `voice.wav`) is a recording: `clip.py FILE` prints its lines, and `vo` holds line numbers: `"3-5"`.

The voice sets the time of the whole film. The words, cards and numbers on the screen appear when they are spoken. `^` before a word in `vo` brings the next part at that word. `<0.5>` is a pause in seconds. Write numbers and short forms as they are spoken ("twenty-six billion", "A P I"). 90 seconds is about 230 words for a launch and 180 for a story. The music becomes quiet under the voice.

A scene with only `vo` shows the spoken words.

## Drawn pictures

The computer draws them itself, with no account. One time for each computer: `$S/draw.py --setup --move` (24 GB; without `--move` 12 GB and no `live`). A picture needs 30 to 90 seconds on 64 cores, and it is kept.

- `style` of the film: `storybook` `paper` `ink` `clay` `anime` `comic` `noir` `watercolor` `toy` `iso` `oil` `retro` `pencil` `film`, or your own words.
- `cast`: `{"Pip": "a small round white figure, big amber eyes, a red scarf"}`. A name begins with a capital letter. The figure stays the same in all pictures.
- `move`: `push` `pull` `left` `right` `up` `down` `orbit` `still` `draw`. The picture has real depth.
  `draw`: a pencil draws the lines of the picture, then the colour runs in. Good for the first picture of a story.
- `air`: `snow` `rain` `dust` `embers` `fireflies` `leaves` `petals` `bubbles` `stars` `fog` `oldfilm` `none`. It also has a sound.
- `live`: words that say what moves. The figure then moves for real. Some minutes for each picture.
- `spot`: `[x, y, "label"]`: the camera goes to this point and a pen draws a ring around it.
- `say` and `place`: `center`, `name` and `role`: words on the picture. `take: 2`: draw it again in another way.
- `cards`, `wall` and `feature` take `"img": "draw: words"` or `"search: words"` too. In `cards`, `"draw: a red fox|Fast"` is a card with a picture and a title.
