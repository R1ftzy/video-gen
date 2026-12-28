# Guide

1. [Install](#install)
2. [The first film](#the-first-film)
3. [A better film, step by step](#a-better-film-step-by-step)
4. [Write a good brief](#write-a-good-brief)
5. [Kinds of films](#kinds-of-films)
6. [Voice](#voice)
7. [Pictures and footage](#pictures-and-footage)
8. [Characters](#characters)
9. [Realistic films](#realistic-films)
10. [Looks, grounds and cuts](#looks-grounds-and-cuts)
11. [Sizes and versions](#sizes-and-versions)
12. [Short clips from a long recording](#short-clips-from-a-long-recording)
13. [Use an NVIDIA card](#use-an-nvidia-card)
14. [Use a second computer](#use-a-second-computer)
15. [What the script checks, and what you check](#what-the-script-checks-and-what-you-check)
16. [When something goes wrong](#when-something-goes-wrong)
17. [Inside the engine](#inside-the-engine)

## Install

You need:

- Linux or Windows. Each change is tested on Ubuntu 26.04 and on Windows Server 2025. For macOS, see [Use a second computer](#use-a-second-computer).
- [uv](https://docs.astral.sh/uv/getting-started/installation/). It fetches Python and the packages by itself.
- `ffmpeg`.
- [Claude Code](https://claude.com/claude-code), if you want Claude to write the words.

### Linux

```sh
sudo apt install ffmpeg git
git clone https://github.com/insightLegion/video-gen
mkdir -p ~/.claude/skills
ln -s "$PWD/video-gen/skills/launch-film" ~/.claude/skills/launch-film
~/.claude/skills/launch-film/launch.py test
```

### Windows

Open PowerShell. Close it and open it again after the first three lines, so that it finds the new programs.

```powershell
winget install --id astral-sh.uv -e
winget install --id Gyan.FFmpeg -e
winget install --id Git.Git -e

git clone https://github.com/insightLegion/video-gen
mkdir "$HOME\.claude\skills" -Force
New-Item -ItemType Junction -Path "$HOME\.claude\skills\launch-film" -Target "$PWD\video-gen\skills\launch-film"
uv run --script "$HOME\.claude\skills\launch-film\launch.py" test
```

On Windows, write `uv run --script` before each script. An example: `uv run --script $S\launch.py sheet acme`. Set the folder with `$S = "$HOME\.claude\skills\launch-film"`.

### Both systems

The last command makes a small film and checks all parts. It ends with `all good`.

| What | When it is fetched | Size |
|---|---|---|
| Browser and Python packages | at the first command | about 2 GB |
| Voice and speech recogniser | at the first film with a voice | about 1 GB |
| Picture models | `draw.py --setup` | 12 GB |
| Models that make pictures move | `draw.py --setup --move` | 12 GB more |

In this guide, `S` is the folder of the skill (on Linux):

```sh
S=~/.claude/skills/launch-film
```

## The first film

With Claude Code, say what you want:

> Make a 90 second launch film for https://acme.dev

Without Claude, one command makes the full film:

```sh
$S/launch.py https://acme.dev                  # music only
$S/launch.py https://acme.dev --voice clear    # a voice tells it
```

The script photographs the site, writes a brief from the text of the page, and makes `acme/film.mp4`. A film without Claude is a good draft. A person or Claude makes a better one, because the page does not always say the best thing first.

## A better film, step by step

A film is one folder. Work in the folder that holds your films.

**1. Get a brief.**

```sh
$S/launch.py new https://acme.dev              # a complete draft, about 90 seconds
$S/launch.py new https://acme.dev --format yc  # a form with <<places to fill>>
$S/launch.py new tale --format story           # a film without a site
```

**2. Write the words** in `acme/brief.json`. One line is one scene.

**3. Look at the whole film in one picture.** This takes some seconds.

```sh
$S/launch.py sheet acme          # acme/sheet.jpg, all scenes
$S/launch.py sheet acme 4-6      # acme/scenes.jpg, only these scenes, larger
```

<img src="images/sheet.jpg" width="100%" alt="The sheet of a film">

The script also prints each problem that it finds, for example text that leaves the frame. Correct the lines that start with `LOOK`.

**4. Render.**

```sh
$S/launch.py render acme         # acme/film.mp4
$S/launch.py render acme --draft # a fast version with 30 frames
```

After a change, the script draws only the changed scenes and their neighbours.

## Write a good brief

- Scene 1 is the hook: a pain, a promise or a strange fact, in 7 words or less. Do not start with a logo or with "Welcome".
- One idea in each scene. Use 9 words or less on the screen.
- Show the real product in the first 15 seconds.
- Do not put more than two scenes with only words one after the other.
- Mark one word in a line with `*stars*`. It gets the accent colour.
- Be concrete: "Deploys in 12 seconds", not "Blazing fast".
- Do not invent numbers, customers or quotes.
- Leave out ground, cut and style. The engine chooses what it used longest ago. Set one only to correct something that you saw.

```json
{
 "name": "Acme", "url": "acme.dev", "accent": "#5B4BFF", "look": "studio", "voice": "founder",
 "scenes": [
  {"desk": ["Slack: Is this still on?", "Mail: Re: Re: contract"], "vo": "Your day is full of small questions."},
  {"say": "Meet *Acme*.", "sub": "One place for every answer", "vo": "Meet Acme. One place for every answer."},
  {"screen": "home", "click": "Start", "vo": "You press one button."},
  {"flow": ["inbox:Ask", "search:Find", "check:Done"], "vo": "^You ask. ^It finds. ^You are done."},
  {"logo": "Work, without the wait.", "cta": "Start free", "vo": "Acme. Start free today."}
 ]
}
```

[All kinds of scenes, in motion](scenes.md). [All fields](../skills/launch-film/references/brief.md).

Marks in the words: `*accent*`, `_serif_`, `==marker==`, `~struck out~`, `((circled by a pen))`, `[[in a box]]`, `[icon:Label]`, `{one|two|three}` for words that change.

## Kinds of films

`launch.py new NAME --format KIND` prints the rules of the kind and writes a form to fill in.

| `--format` | For | Length | An example from this repository |
|---|---|---|---|
| (none) | a launch film with music | about 90 s | [launch-film](../films/launch-film/brief.json) |
| `yc` | a startup launch: pain, name, demo, proofs, one number, the ask | 60 to 105 s | [yc](../films/yc/brief.json), [film-skills](../films/film-skills/brief.json) |
| `story` | a made-up story in drawn pictures, or with stick figures | 40 to 120 s | [small-lights](../films/small-lights/brief.json), [stick-story](../films/stick-story/brief.json) |
| `documentary` | a true story with pictures from archives | 90 s and more | [one-light-day](../films/one-light-day/brief.json), [hubble](../films/hubble/brief.json) |
| `explainer` | how something works | 60 to 120 s | [gps](../films/gps/brief.json) |
| `data` | what the numbers say | 45 to 90 s | [keeling](../films/keeling/brief.json) |
| `tutorial` | how to do one task | 60 to 150 s | [howto](../films/howto/brief.json) |
| `changelog` | what is new | 40 to 75 s | [version-2](../films/version-2/brief.json), [changelog](../films/changelog/brief.json) |
| `testimonial` | what a real customer says | 45 to 90 s | |
| `reel` | a tall film for the phone | 15 to 35 s | [reel1](../films/reel1/brief.json) |
| `teaser` | fast words before a launch | 15 to 30 s | [teaser](../films/teaser/brief.json) |
| `hook` | the opening of a post: the logo stands still and about 25 flat scenes cut around it on the beat | 8 to 12 s | |

Some of these briefs use pictures and clips that are not in this repository. They are here to read.

## Voice

| `"voice"` | Sound |
|---|---|
| `founder` | a young man, for a launch |
| `bright` | a lively woman, for a launch |
| `clear` | a warm woman, for anything |
| `deep` | a British man, for a documentary |
| `story` | a calm man, for stories |
| `tale` | a British woman, for stories |

- `vo` holds the spoken words of a scene. Write about 230 words for 90 seconds of a launch and 180 for a story.
- The voice sets the time. Words, cards, bars and numbers come when they are spoken.
- `^` before a word brings the next part of the scene at that word. `<0.5>` is a pause of half a second.
- Write numbers and short forms as people read them: `$49 a month`, `24/7`, `1990`, `3-5 days`, `acme.dev`, `FAQ`. The voice says them correctly. The captions show the figures.
- `"said": {"Weespy": "wee spy"}` at the top of the brief gives a new name its sound.

**Your own recording** is better than a computer voice:

```sh
$S/clip.py acme/founder.mp4      # prints the recording as numbered lines
```

Then set `"voice": "founder.mp4"`, and write line numbers in `vo`: `"vo": "3-5"`. The scene `{"talk": true, "name": "Ana Diaz", "role": "Founder", "vo": "3-4"}` shows the speaker. `"corner": true` keeps the speaker in a corner while the product is on the screen.

## Pictures and footage

**Your own files.** Put them in the folder of the film: `{"screen": "shot.png"}`, `{"clip": "demo.mov", "from": 12, "to": 16}`. A flat picture, for example a screenshot, goes into `screen`. A photo goes into `picture`, where it gets depth. When all cards of a scene have tall pictures, the cards take their shape. This is good for screens of a phone app.

**Your site.** `launch.py new URL` takes the pictures. Then `home`, `page` and `phone` are names that you can use. `click` and `zoom` take exact words from the page.

**Found pictures and footage.** `{"picture": "search: Voyager 1"}` and `{"clip": "search: city traffic night"}` look in NASA, Wikimedia Commons and the Internet Archive. No key is necessary. To choose with your own eyes:

```sh
$S/broll.py "Hubble spacewalk" --image --list --dir acme     # 12 numbered pictures in acme/found.jpg
```

A free `PEXELS_API_KEY` or `PIXABAY_API_KEY` in `acme/.env` gives more footage of people and offices. The licence and the author of each file are in `acme/credits.txt`. Put them in the text of your post.

**Drawn pictures.** `{"picture": "A lighthouse at dusk, very wide view"}` is drawn on your own computer. Prepare it one time:

```sh
$S/draw.py --setup               # 12 GB
$S/draw.py --setup --move        # 12 GB more, for pictures that move
```

`style` sets the look of all drawn pictures. These are the same words in all 18 styles:

<img src="images/styles.jpg" width="100%" alt="A girl with a red scarf and a small white dog look at a whale in the sky, drawn in eighteen styles">

- `cast` describes a character one time. It then looks the same in each picture: `"cast": {"Mira": "a young engineer, short black hair with a blue streak, brown eyes, round glasses, a yellow raincoat"}`. Name the age, the hair, the eyes and each piece of clothing. What you do not name changes from picture to picture.
- `"move": "draw"` shows the pencil lines first, then the colour.
- `"live": "Mira waves her hand"` makes the picture move. Say only what moves, and only steady movement: walks, waves, breathes, blinks. A leap or a fight falls apart.
- `"air": "snow"` adds snow. Other values: `rain` `dust` `embers` `fireflies` `leaves` `petals` `bubbles` `stars` `fog` `oldfilm`.

Do not draw real persons, brands, or figures that belong to others.

## Characters

| You want | Write | It needs |
|---|---|---|
| people as in a cinema film | `"style": "film"` at the top, and `cast` | the picture model |
| people as in an anime film | `"style": "anime"` at the top, and `cast` | the picture model |
| a short or funny story | the scene `stick` | nothing |
| a 3D figure in a real place | `"real": {}` at the top, and `{"model": "hero.glb", "play": "Walk", "world": "city"}` | a 3D file with movements |

The script does not invent mascots, dolls or toys.

**Stick figures.** One line is one action. Each action comes when the voice says the word after `^`:

```json
{"stick": ["Ana: walks in", "Ben: holds a key", "both: shake hands", "Ana: says It works!"], "set": "street",
 "vo": "^Ana had a door. ^Ben had the key. ^They met on a Monday, <0.2> ^and it worked."}
```

They can walk, run, climb, push, carry, hold, give, wave, point, explain, type, sit, think, shrug, cheer, laugh, fall, sleep, dance and more. Places are `street` `hill` `stairs` `room` `night` `nature`. [All actions](../skills/launch-film/references/brief.md#stick-figures). An example: [stick-story](../films/stick-story/brief.json).

**3D figures.** The figure repeats its movement until the scene ends. When it walks, runs or rolls, the ground goes by at the correct speed. [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app) gives a figure its movements, free and in the browser. A `.fbx` file from Mixamo works too. Take movements that stay in place, without "root motion" (RM).

## Realistic films

Flat scenes are the standard, and they are right for most films. Blender works only when you write `"real": {}` at the top of the brief, and it draws only the place behind a scene. The words, cards, charts, windows and logos stay flat and sharp in front of it.

| You want | Use |
|---|---|
| a launch film, an explainer, numbers, a tutorial | flat scenes |
| a story with people | `picture`, or `stick` |
| the same scenes, but in front of a real sea, city or room | `"real": {}`, and a place in `world` |
| your own 3D file in a real room | `"real": {}`, and the scene `model` |

```json
{"name": "Acme", "real": {}, "world": "sunset", "scenes": [
 {"say": "Some films need a *real place*."},
 {"cards": ["type:Words", "chart-column:Charts", "app-window:Your product"], "world": "desk"},
 {"model": "chair.glb", "world": "gallery"},
 {"logo": "Go and see it.", "world": "stage"}
]}
```

<img src="images/places.jpg" width="100%" alt="Ten places from Blender, with flat words, cards, charts, code and a logo in front of them: sea, sunset, mountains, forest, winter, night, city, desk, gallery and stage">

| `world` | The place |
|---|---|
| `sea` `sunset` | open water, by day and in the evening |
| `mountains` | snow on rocks, and high peaks |
| `forest` `winter` | tall trees in fog; trees in snow |
| `night` | the stars above dark hills |
| `city` | a wet street in the evening |
| `desk` `gallery` | a wooden table; a room with light through a window |
| `stage` | three beams of light in the colour of the brand |

Scenes that follow each other in one place share one shot, so the camera does not jump. Behind cards and windows the place is out of focus. A soft shade behind the words keeps them easy to read.

Time on 64 cores for one second of film: 3 seconds in `forest`, `winter` and `night`, and 18 to 35 seconds in the other places. Behind cards and windows it is 1 to 3 seconds. The pictures of a place are kept, so a change of the words does not draw the place again. `"quality": "fast"` is quicker for a first look.

These fields stand in `real`, for all places of the film:

| Part | Field |
|---|---|
| Colours of a cinema film | `grade`: `film` `teal` `warm` `cold` `vivid` … |
| Dust, snow, embers, bubbles in the air | `air` |
| Haze that shows the light, motion blur | `haze`, `blur`: 0 to 1 |
| The lamps, and the light of the sky | `key`, `power`: 0 to 4 |
| Time against sharpness | `quality`: `fast` `good` `best` |

The skies, the surfaces and the things on the desk are photographs from [Poly Haven](https://polyhaven.com). They are free (CC0).

## Looks, grounds and cuts

`look` sets type, colours and rhythm of the film:

<img src="images/looks.jpg" width="100%" alt="The same line in twelve looks">

- Without `look`, the script takes one that it did not use for some time. It never takes `story`, `field`, `terminal` or `zine` by itself. For these, name them.
- All colours come from `accent`. In `bloom` the colour of the brand rises from below. In `field` the words stand in front of a landscape.
- `zine` is printed paper with torn edges, at 12 pictures a second. It is made for `collage`.

The ground (`world`) and the cut (`via`) are chosen by the engine. You can set them for one scene:

<img src="images/grounds.jpg" width="100%" alt="Twelve grounds">

The ground can also be your own picture: `"world": "hall.jpg"`, or `"world": "draw: a calm sea at night"`. There are patterns too: `rays` `rings` `waves` `beams` `grid` `dots`. The engine never takes a pattern by itself, because words are easier to read on a quiet ground.

[All cuts, in motion](scenes.md#cuts).

`music` is `auto`, `pulse`, `bright`, `warm`, `drive`, `calm`, `story`, `none`, or your own file. The script finds the beat of your file and cuts on it.

## Sizes and versions

```sh
$S/launch.py render acme --size 9:16 --out acme/tall.mp4     # also 1:1 and 4:5
$S/launch.py render acme --plain                             # no subtitles in the picture
```

Look at the sheet of the new size first: `$S/launch.py sheet acme --size 9:16`. A film with a voice also gives `film.srt`, for sites that show their own subtitles.

## Short clips from a long recording

```sh
$S/clip.py talk.mp4                                    # prints the talk as numbered lines
$S/clip.py talk.mp4 12-19:"Why it failed" 44-51        # makes two clips in talk-clips/
```

You or Claude choose only the lines. The script cuts at quiet places, follows the face of the person who speaks, writes captions and sets the loudness.

- Take few, good clips of 20 to 60 seconds.
- The first line must be a hook. A clip must be clear without the rest of the talk, and it must have an end.
- Do not change what the speaker means.
- For slides or screens, add `--fit`.

## Use an NVIDIA card

The script finds the card by itself. You need only a current NVIDIA driver. This command says what the card does:

```sh
$S/launch.py gpu                                       # Linux
uv run --script $S\launch.py gpu                       # Windows
```

| Work | With a card | Without a card |
|---|---|---|
| Drawn pictures | CUDA, 1920 x 1104 | the processor, 1344 x 768 |
| Pictures that move (`live`) | CUDA | the processor, some minutes for each scene |
| The places of a realistic film | OptiX | the processor |
| 3D letters, pictures with depth | Vulkan, or Direct3D 11 on Windows | the processor |
| The video file | NVENC | the processor |

The script draws the same twelve frames on the card and on the processor. It uses the card for the film only when the frames are the same and the card is faster. It does this check one time for each card and driver.

**A card with 12 GB, for example an RTX 3060:**

- The models go to the card one after the other. The words need 4.6 GB. The picture model needs 6.6 GB with its working memory. The last step needs 5.3 GB.
- Close games and other AI programs before you draw.
- `--jobs 4` starts fewer browsers at the same time. With a card, the standard is 6.
- `LAUNCH_GPU=0` switches the card off (PowerShell: `$env:LAUNCH_GPU = 0`).

**What is tested, and what is not.** We had no computer with an NVIDIA card. At GitHub, a Windows computer draws the test frames through Direct3D 11 in software: 0.01 % of the points are different. CUDA, OptiX and NVENC on a real card are not tested. When a check fails, the script uses the processor, and the film is the same.

## Use a second computer

Write the SSH name of a Linux computer in one file:

```sh
mkdir -p ~/.config/launch-film && echo my-server > ~/.config/launch-film/host
```

All heavy work then runs there, at low priority, in the folder `~/video-gen/launch-film`. The results come back to your folder. Files with the name `.env` are not sent. When you stop the script, the work there stops too. The next run continues with the finished parts. `--here` uses your own computer.

The other computer needs `ffmpeg` and `rsync`. The script brings `uv`.

## What the script checks, and what you check

| The script | You |
|---|---|
| Text that leaves the frame or covers other text | The words are good, and they are true |
| Lines that are too fast to read | The numbers in the list `confirm these numbers` |
| Size, length, loudness, peak, movement | The film sounds good: listen one time |
| A speech recogniser understands the voice | Names are spoken correctly |
| Pictures have a source and a licence | You can use the pictures, the logos and the clips |

## When something goes wrong

| Message or problem | What to do |
|---|---|
| `unknown field`, `did you mean` | A name in the brief is wrong. The message gives the correct name |
| `LOOK scene 6: ... runs out of the frame` | Use fewer words |
| `write <<...>>` | A place in the form is still open |
| `this machine has no picture model yet` | Run `draw.py --setup` |
| `Chromium needs some system libraries` | Run `uvx playwright install-deps chromium` on that computer, one time |
| The found picture is not the right one | Use `broll.py "words" --image --list` and write the exact number |
| The voice says a name wrong | Write its sound at the top of the brief: `"said": {"Weespy": "wee spy"}` |
| The film is too long | Take words out of `vo`. The voice sets the length |
| A page is empty on the picture | The site blocks the browser, or it needs a login. Use your own screenshots |

## Inside the engine

| File | What it does |
|---|---|
| `launch.py` | reads the brief, starts the browsers, puts picture and sound together, checks the film |
| `voice.py` | speaks, and finds the time of each word |
| `draw.py` | draws pictures and makes them move |
| `broll.py` | finds free pictures and footage |
| `clip.py` | cuts recordings into clips |
| `engine/film.js` | plans the film: looks, grounds, cuts, camera, music beat |
| `engine/scenes.js`, `more.js`, `story.js`, `desk.js`, `live.js`, `pin.js` | one function for each kind of scene |
| `engine/figure.js` | the stick figures: poses, steps, things and places |
| `blend.py`, `engine/real.py`, `engine/grade.py` | the places of realistic films: Blender, its light and surfaces, and the colours of a cinema film |
| `engine/space.js` | 3D scenes, with three.js |
| `engine/picture.js` | pictures with depth, snow, rain, dust and old film |
| `engine/worlds.js` | the grounds |
| `engine/score.py`, `feel.py` | the music, the sound effects, and the feeling of a story |

- `seek(t)` draws the film at one point in time. Nothing in the page has its own clock. For this reason many browsers can draw parts of one film at the same time.
- Each scene has a key from its own content. When the key is the same, the finished frames are used again.
- A change in `engine/*.js` makes all films draw again.
- `launch.py test` checks that the script, the engine and the documents use the same names, and it makes a small film.
