<p align="center">
  <a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/teaser.mp4"><img src="docs/images/hero.webp" width="100%" alt="Moments from the films made by this script: large words, an old lighthouse keeper, an anime girl with a red umbrella, stick figures, gold letters at sunset, charts and a rocket start"></a>
</p>

<h1 align="center">Launch Film</h1>

<p align="center"><b>One line in. One film out.</b><br>
A skill for Claude Code that makes finished films: launch films, stories, explainers, documentaries, data films and reels.</p>

<p align="center">
  <a href="#the-films">Films</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="docs/guide.md">Guide</a> ·
  <a href="docs/scenes.md">All scenes</a> ·
  <a href="docs/references.md">References</a>
</p>

You write one line for each scene. One Python script does all other work on your computer.
It photographs your site, draws each frame, speaks the words, writes the music, adds the sound effects, checks the film and makes the MP4.

- **No account and no key.** The voice, the music, the pictures and the motion are made on your own computer.
- **Few tokens.** Claude writes only the words. A brief for 90 seconds has about 3,500 characters.
- **Long films.** 90 seconds and more. The voice sets the time of each word, each card and each cut.
- **Fast changes.** Change one line, and the script draws only that scene and its neighbours again.
- **Linux and Windows.** The script uses an NVIDIA card when it finds one.

## The films

Each film below comes from one short brief and one command. Click a picture to get the film with sound.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/version-2.mp4"><img width="100%" src="docs/images/films/version-2.webp" alt="Launch film for version 2: green light, giant letters, drawings and stick figures"></a><br><b>Launch film: version 2</b> · 1:04<br><sub>What is new in this skill. The look is <code>bloom</code>. <a href="films/version-2/brief.json">Brief</a> · <a href="films/version-2/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/yc.mp4"><img width="100%" src="docs/images/films/yc.webp" alt="Startup launch film for this skill"></a><br><b>YC-style launch</b> · 1:44<br><sub>Pain, name, demo, proofs, one number, the ask. <a href="films/yc/brief.json">Brief</a> · <a href="films/yc/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/small-lights.mp4"><img width="100%" src="docs/images/films/small-lights.webp" alt="Story of an old lighthouse keeper who looks for a new light"></a><br><b>Realistic story</b> · 1:55<br><sub>The same man in each picture, and the pictures move. <a href="films/small-lights/brief.json">Brief</a> · <a href="films/small-lights/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/umbrella-girl.mp4"><img width="100%" src="docs/images/films/umbrella-girl.webp" alt="Anime story of a girl with a red umbrella and a fox made of light"></a><br><b>Anime story</b> · 0:41<br><sub>Two characters, seven pictures, three of them move. <a href="films/umbrella-girl/brief.json">Brief</a> · <a href="films/umbrella-girl/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/stick-story.mp4"><img width="100%" src="docs/images/films/stick-story.webp" alt="Story of a founder, told with stick figures"></a><br><b>Stick figures</b> · 0:44<br><sub>One line is one action. No picture model is necessary. <a href="films/stick-story/brief.json">Brief</a> · <a href="films/stick-story/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/real.mp4"><img width="100%" src="docs/images/films/real.webp" alt="Words and a laptop in real light: a gallery, a sunset, a desk, snow and a wet street at night"></a><br><b>Realistic 3D</b> · 0:30<br><sub>Real light and real surfaces, from Blender. <a href="films/real/brief.json">Brief</a> · <a href="films/real/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/film-skills.mp4"><img width="100%" src="docs/images/films/film-skills.webp" alt="Launch film for the project film-skills"></a><br><b>Launch film with a voice</b> · 1:35<br><sub>For an open-source project, with its own pictures. <a href="films/film-skills/brief.json">Brief</a> · <a href="films/film-skills/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/launch-film.mp4"><img width="100%" src="docs/images/films/launch-film.webp" alt="Launch film cut to music"></a><br><b>Launch film to music</b> · 1:39<br><sub>No voice. 27 scenes in chapters, cut on the beat. <a href="films/launch-film/brief.json">Brief</a> · <a href="films/launch-film/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/one-light-day.mp4"><img width="100%" src="docs/images/films/one-light-day.webp" alt="Documentary about Voyager 1"></a><br><b>Documentary</b> · 1:36<br><sub>Voyager 1, with pictures that the script finds at NASA. <a href="films/one-light-day/brief.json">Brief</a> · <a href="films/one-light-day/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/hubble.mp4"><img width="100%" src="docs/images/films/hubble.webp" alt="Documentary about the repair of the Hubble telescope"></a><br><b>True story</b> · 2:11<br><sub>How people repaired the Hubble telescope in orbit. <a href="films/hubble/brief.json">Brief</a> · <a href="films/hubble/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/keeling.mp4"><img width="100%" src="docs/images/films/keeling.webp" alt="Data film about carbon dioxide in the air"></a><br><b>Data story</b> · 1:31<br><sub>The lines run while the voice says the numbers. <a href="films/keeling/brief.json">Brief</a> · <a href="films/keeling/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/gps.mp4"><img width="100%" src="docs/images/films/gps.webp" alt="Explainer about satellite navigation"></a><br><b>Explainer</b> · 1:32<br><sub>How four clocks find your phone. <a href="films/gps/brief.json">Brief</a> · <a href="films/gps/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/howto.mp4"><img width="100%" src="docs/images/films/howto.webp" alt="Tutorial for this skill"></a><br><b>Tutorial</b> · 1:08<br><sub>How to use this skill, in four steps. <a href="films/howto/brief.json">Brief</a> · <a href="films/howto/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/changelog.mp4"><img width="100%" src="docs/images/films/changelog.webp" alt="Changelog film with many drawn themes"></a><br><b>Changelog</b> · 0:53<br><sub>What one commit brought to a project. <a href="films/changelog/brief.json">Brief</a> · <a href="films/changelog/credits.txt">credits</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/teaser.mp4"><img width="100%" src="docs/images/films/teaser.webp" alt="Teaser for this skill"></a><br><b>Teaser</b> · 0:23<br><sub>Fast words to music, before a launch. <a href="films/teaser/brief.json">Brief</a> · <a href="films/teaser/credits.txt">credits</a></sub></td>
<td width="50%" valign="top"><a href="https://github.com/insightLegion/video-gen/releases/download/v2.0/reel1.mp4"><img width="100%" src="docs/images/films/reel1.webp" alt="Tall reel about the colour of the sky"></a><br><b>Reel, 9:16</b> · 0:31<br><sub>Why the sky is blue, with free footage. <a href="films/reel1/brief.json">Brief</a> · <a href="films/reel1/credits.txt">credits</a></sub></td>
</tr>
</table>

## Which kind of picture

Flat motion graphics are the standard. They are fast, and words are easy to read on them. Use the other kinds only when the film needs them:

| Kind | Use it for | You write |
|---|---|---|
| Flat motion graphics | launch films, explainers, numbers, tutorials | nothing more, this is the standard |
| Stick figures | a small story about people | [`stick`](docs/guide.md#characters) |
| Drawn pictures, realistic or anime | a story with characters that stay the same | [`picture` and `cast`](docs/guide.md#characters) |
| Found pictures and footage | documentaries, true stories | [`search:`](docs/guide.md#pictures-and-footage) |
| Realistic 3D from Blender | words, a laptop, a logo or a 3D figure in real light | [`"real": {}`](docs/guide.md#realistic-films) |

## One line, one scene

This is what you write, or what Claude writes for you. `vo` holds the spoken words. `^` brings the next part at that word.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/images/lines/desk.webp" width="100%" alt="A bad day piles up, then one sweep clears it"><br><sub><code>{"desk": ["Editor: 214 clips, 0 scenes done", "Mail: Can we change the music?", "Files: launch_final_v9.mp4", "Slack: Is the video ready?", "Calendar: Launch day"], "vo": "Your product is ready. &lt;0.4&gt; Your launch video is not."}</code></sub></td>
<td width="50%" valign="top"><img src="docs/images/lines/say.webp" width="100%" alt="The words come when the voice says them"><br><sub><code>{"say": "Meet *Launch Film*.", "sub": "A skill for Claude that makes the whole film", "vo": "Meet Launch Film. &lt;0.2&gt; You write the words. One script makes the film."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/images/lines/screen.webp" width="100%" alt="The camera flies to the named words on a page"><br><sub><code>{"screen": "page", "zoom": "The skills", "vo": "It shows your real product, and finds the part that you name."}</code></sub></td>
<td width="50%" valign="top"><img src="docs/images/lines/chart.webp" width="100%" alt="Bars grow while the voice says the numbers"><br><sub><code>{"chart": [0.9, 1.3, 1.6, 1.5, 2.0, 2.4], "x": ["1960s", "1970s", "1980s", "1990s", "2000s", "2010s"], "notes": {"1960s": "0.9", "1970s": "1.3", "1980s": "1.6", "1990s": "1.5", "2000s": "2.0", "2010s": "2.4"}, "say": "Parts added *each year*", "vo": "And it climbs faster. ^In the sixties, less than one part each year. ^Then the seventies, ^the eighties, ^the nineties. ^Then two. ^Then almost two and a half."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/images/lines/stick.webp" width="100%" alt="Two stick figures meet in a street, and one asks a question"><br><sub><code>{"stick": ["Ana: walks in with a laptop", "Ben: walks in", "Ben: says What is it?"], "set": "street", "vo": "^So she went out to tell the world. ^The world had ^one question."}</code></sub></td>
<td width="50%" valign="top"><img src="docs/images/lines/picture.webp" width="100%" alt="An old man in a small boat looks up at a very large moon"><br><sub><code>{"picture": "Tomas sits in a small wooden rowing boat on a calm dark sea and looks up at an enormous full moon, seen from the side, moonlight on the water", "live": "The small boat rocks gently on the water, the man looks up at the moon and breathes, moonlight glitters on the waves", "air": "none", "vo": "He asked the moon. &lt;0.4&gt; But the moon was much too far away."}</code></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/images/lines/found.webp" width="100%" alt="An archive picture of a rocket start"><br><sub><code>{"picture": "search: PIA21746", "move": "up", "air": "oldfilm", "feel": "hope", "name": "5 September 1977", "role": "Cape Canaveral, Florida", "vo": "It left Earth on the fifth of September, nineteen seventy-seven."}</code></sub></td>
<td width="50%" valign="top"><img src="docs/images/lines/blender.webp" width="100%" alt="The words Real gold in gold letters over quiet water at sunset"><br><sub><code>{"blender": "Real *gold*", "set": "sunset", "material": "gold", "vo": "Gold, over quiet water."}</code></sub></td>
</tr>
</table>

There are 43 kinds of scenes, 13 looks and 18 drawing styles. [See them in motion](docs/scenes.md).

## Quick start

You need Linux or Windows, [uv](https://docs.astral.sh/uv/getting-started/installation/), `ffmpeg` and [Claude Code](https://claude.com/claude-code).

**Linux**

```sh
git clone https://github.com/insightLegion/video-gen
mkdir -p ~/.claude/skills
ln -s "$PWD/video-gen/skills/launch-film" ~/.claude/skills/launch-film
```

**Windows** (PowerShell)

```powershell
git clone https://github.com/insightLegion/video-gen
mkdir "$HOME\.claude\skills" -Force
New-Item -ItemType Junction -Path "$HOME\.claude\skills\launch-film" -Target "$PWD\video-gen\skills\launch-film"
```

On a Mac, the work can run on a Linux computer that you reach by SSH ([how](docs/guide.md#use-a-second-computer)).

Then ask Claude Code:

> Make a 90 second launch film for https://your-site.com

> Make an anime story of 60 seconds about a girl who sells umbrellas

> Cut three short clips from talk.mp4

You can also use it with no Claude at all. This command writes the brief from the text of the page and makes the film:

```sh
~/.claude/skills/launch-film/launch.py https://your-site.com --voice clear
```

The first run fetches the browser, the voice and the speech recogniser (about 3 GB). Drawn pictures need 12 GB more, and pictures that move need another 12 GB. This occurs one time. The [guide](docs/guide.md) has all steps.

**With an NVIDIA card,** the script draws the pictures, the 3D scenes and the video file on the card. The [guide](docs/guide.md#use-an-nvidia-card) shows what an RTX 3060 with 12 GB can do. We had no such card, so this part is tested only as far as a computer without a card permits.

## How it works

```mermaid
flowchart LR
  A([Web address]) --> B[Photographs the site]
  B --> C[(brief.json<br/>one line for each scene)]
  D([You or Claude]) --> C
  C --> E[Speaks the words]
  C --> P[Draws or finds pictures]
  E --> F[Time of each word]
  F --> G[Draws 60 frames for each second]
  P --> G
  F --> H[Writes music and sound effects]
  G --> I{Checks}
  H --> I
  I --> J([film.mp4])
```

- The film is one page in a browser that draws only when the script asks for a frame. The same second always gives the same picture.
- The look, the motion, the cuts and the camera are fixed code. The script takes what it used longest ago, so two films do not look the same.
- The music is written for each film from real notes. It becomes quiet under the voice, and it follows the feeling of the story.
- Before you watch, the script checks the film. It finds text that leaves the frame, words that are too fast to read or hard to see, light that flashes too often, and a voice that is not clear. It lists each number that you must confirm.

This is the sheet that you see before the film is rendered:

<img src="docs/images/sheet.jpg" width="100%" alt="Contact sheet: two or three moments of each scene of a film, with time and name">

## What we measured

| What | Result |
|---|---|
| Render time, 99 s of film in full HD at 60 frames | 2.4 minutes on 64 cores, 11 minutes on 8 cores |
| A new Claude Code session that had only this skill | 94 s of film in 7 minutes, 71,000 tokens in total |
| No Claude at all, 16 public sites | no errors, most drafts have 73 to 115 s |
| Words that a speech recogniser understands | 93 to 100% |
| Loudness | -14 LUFS, the usual level for the web |
| Wrong briefs, 9,856 made by a program | no crash: each one gets a clear sentence |

## Limits

- The built-in voices speak English. For another language, use your own recording. Words on the screen can be in all languages, also from right to left.
- Chromium cannot draw frame by frame on macOS, so a Mac needs a second computer.
- Drawn pictures need a strong processor or an NVIDIA card: about one minute for each picture on 64 cores. The script keeps them, so this occurs one time.
- A picture model can make mistakes with hands, letters and small things. Look at the sheet, and draw a bad picture again with other words.
- A program measures the sound, but it cannot judge it. Listen to a film before you publish it.
- The script cannot know if a number on your site is true. It asks you.

## References

The craft comes from people who published their work. The most important ones:

| Project | What we learned |
|---|---|
| [eizoki.xyz](https://www.eizoki.xyz) | How 60 short launch films are built. We took all of them apart: [the 60 films](docs/eizoki-60-films.md) |
| [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) | The first scenes, and the way to check them |
| [Sarthak-Sidhant/film-skills](https://github.com/Sarthak-Sidhant/film-skills) | Films as code, and the sound mix |
| [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill) | The voice comes before the picture |
| [deenukhan/story-animator](https://github.com/deenukhan/story-animator), [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | The course of a small story |
| [petergyang/video-short](https://github.com/petergyang/video-short), [edigeh/broll-mcp](https://github.com/edigeh/broll-mcp) | Rules for footage, and a record of each source |

- [References](docs/references.md): the video editors, skills, picture models and 3D projects that we compared, with stars, licences, our measurements and a short verdict.
- [Credits](skills/launch-film/CREDITS.md): each font, icon, sound and model in this repository, with its licence.

## Files

```
skills/launch-film/   the skill: SKILL.md, the scripts, the engine
films/                the briefs of the films on this page
docs/                 guide, all scenes, references
```

Run the checks after a change in the engine: `skills/launch-film/launch.py test`.

## Licence

[MIT](LICENSE). The parts from other people keep their own licences, see [CREDITS.md](skills/launch-film/CREDITS.md). The pictures of `film-skills` are MIT, Copyright (c) 2026 the Film skills authors. NASA, NOAA and Wikimedia pictures are named in the `credits.txt` of each film. NASA does not support this project. Blender is a separate program under the GPL; the script downloads it and starts it.
