# Formats

`launch.py new NAME --format FORMAT` prints the rules of a format and writes its brief with `<<places to fill>>`.
With an address (`launch.py new https://acme.dev --format yc`) the site is photographed too, and name, colour and logo are filled in.
You do not have to read this file: the command prints the part that you need. The script does not draw a brief that still has `<<`.

## yc

A startup launch film that a voice tells. 90 seconds is about 230 spoken words in 15 to 18 scenes. For 60 seconds take 150 words and 10 scenes.

- Second 0 to 5: the pain, or the product at work. No logo, no greeting.
- Second 5 to 15: the name, and in one line what it is and for whom.
- Second 15 to 60: the product does real work on the screen. Three proofs, and each one is seen.
- Then one true number with its source, and the ask with the address. If the site and the user give no number, leave this scene out.
- The picture shows what the voice says. Do not print the spoken sentence again.
- With a recording of the founder: `clip.py founder.mp4` prints its lines. Set `"voice": "founder.mp4"` and write line numbers in `vo`. Use `{"talk": true, "name": "...", "role": "...", "vo": "3-4"}` for 5 to 10 seconds in two or three places, and `"corner": true` while the product is on the screen.

```json
{"voice": "founder", "scenes": [
 {"desk": ["<<Slack: a real message that wastes the user's day>>", "<<Mail: another one>>", "<<Sheet: another one>>", "<<Calendar: another one>>"], "vo": "<<the pain as the user says it, 8 to 14 words>>"},
 {"beat": ["<<Word.>>", "<<Word.>>", "<<Word.>>"], "vo": "<<what the pain costs: ^one thing, ^another, ^and the worst one>>"},
 {"say": "Meet *<<Name>>*.", "sub": "<<what it is and for whom, 6 to 10 words>>", "vo": "<<the same in spoken words: Acme does X for Y>>"},
 {"screen": "home", "click": "<<exact words of a button on that picture>>", "vo": "<<the first thing that the user does>>"},
 {"prompt": "<<what the user types or asks for>>", "button": "<<Go>>", "then": ["<<first step it does>>", "<<second step>>", "<<third step>>"], "vo": "<<what happens now, step by step>>"},
 {"screen": "<<picture name>>", "zoom": "<<exact words on that picture>>", "say": "<<the result, 2 to 4 words>>", "vo": "<<proof 1: the result that you see>>"},
 {"flow": ["<<icon:Step>>", "<<icon:Step>>", "<<icon:Step>>"], "vo": "<<proof 2: how it works; put ^ before the ^word at which the ^next step appears>>"},
 {"screen": "<<another picture name>>", "zoom": "<<exact words on that picture>>", "vo": "<<proof 3: one more thing that it does, on the screen>>"},
 {"versus": [["Before", "<<the old way>>"], ["Now", "<<the *new* way>>"]], "vo": "<<^the old way, and what it costs. ^The new way>>"},
 {"hub": ["<<brand:name>>", "<<brand:name>>", "<<icon:Another thing>>"], "vo": "<<it works with what the user already has>>"},
 {"count": "<<one true number>>", "label": "<<what it counts, and where it was measured>>", "vo": "<<the same number in a sentence>>"},
 {"list": ["<<a worry of the buyer, answered>>", "<<another>>", "<<another>>"], "say": "<<title, 2 or 3 words>>", "vo": "<<why it is safe to start: ^one, ^two, ^three>>"},
 {"cards": ["<<icon:What else>>", "<<icon:What else>>", "<<icon:What else>>"], "vo": "<<^three ^more ^things, short>>"},
 {"screen": "home", "style": "laptop", "with": "phone", "vo": "<<who uses it, and where>>"},
 {"logo": "<<the promise in 3 to 7 words>>", "cta": "<<Start free>>", "vo": "<<the ask: who must come, and where to>>"}
]}
```

## story

A made-up story in drawn pictures, told by a voice. 90 seconds is about 185 spoken words in 14 to 17 lines.

- One line, one picture. A line has 4 to 18 words. If a line cannot be drawn, write another line.
- Setup (3 lines), problem (3), three tries that fail (3 or 4), the lowest point (1), the turn (2 or 3), the way home (3). The last line goes back to the first picture and changes its meaning.
- A picture text says who, what they do, where, which light, and how far away: "very wide view", "close view", "seen from behind".
- Put each character in `cast` with looks that can be drawn: age, hair, eyes and each piece of clothing. Use the name in each picture, and say how they feel. Characters are people or animals in the style `film` (realistic) or `anime`, never a mascot, a doll or a toy.
- A short or funny story needs no drawings: tell it with `stick` scenes, 2 to 4 actions in each.
- Say only what is there. "Without a nose" draws a nose, and "a broken lamp" draws a lamp that shines.
- `live` makes a drawn picture move for real. Use it on 4 to 8 pictures in which somebody acts. Say only what moves, and only steady movement: walks, waves, breathes, blinks. It needs some minutes for each picture, one time.
- `"move": "draw"`: a pencil draws the picture, then the colour runs in. Use it on the first picture and not more than one other. With `live` the figure is drawn, gets its colour and then begins to move: a good way to meet the hero.
- `<0.5>` in `vo` is a pause of half a second. A pause before the last words makes them count.
- Do not draw real persons, brands or the characters of others, and do not name a living artist in `style`.

```json
{"look": "story", "voice": "tale", "style": "film", "cast": {"<<Name>>": "<<age, hair, eyes and each piece of clothing>>"}, "scenes": [
 {"picture": "<<the place, very wide view, light, weather>>", "move": "draw", "vo": "<<Once, somewhere, there was ...>>"},
 {"picture": "<<Name does the thing that they do every day, where>>", "live": "<<what moves>>", "vo": "<<who they are and what they do>>"},
 {"picture": "<<the good life before the problem>>", "vo": "<<why it matters>>"},
 {"picture": "<<the thing that goes wrong>>", "live": "<<what moves>>", "vo": "<<Then, one day, ... <0.5> And ...>>"},
 {"picture": "<<what is lost now>>", "vo": "<<what it means for the others>>"},
 {"say": "<<So Name went to *find it*.>>", "vo": "<<the decision>>"},
 {"picture": "<<Name asks for help, place 1>>", "vo": "<<first try, and why it fails>>"},
 {"picture": "<<Name asks for help, place 2>>", "vo": "<<second try, and why it fails>>"},
 {"picture": "<<Name asks for help, place 3>>", "vo": "<<third try, and why it fails>>"},
 {"picture": "<<Name alone, small in a dark place>>", "live": "<<what moves>>", "vo": "<<the lowest point>>"},
 {"picture": "<<close view: something small and good arrives>>", "live": "<<what moves>>", "vo": "<<And then, <0.4> ...>>"},
 {"picture": "<<it grows>>", "live": "<<what moves>>", "vo": "<<more, and more>>"},
 {"say": "<<What Name *understands*.>>", "vo": "<<the same>>"},
 {"picture": "<<the way home>>", "vo": "<<they go home together>>"},
 {"picture": "<<the place of the first picture, whole again, but different>>", "vo": "<<what is new>>"},
 {"picture": "<<the first picture again, new light>>", "vo": "<<the first line again, <0.6> with a new meaning>>"},
 {"logo": "The end."}
]}
```

## documentary

A true story with real pictures, told by a voice. 90 seconds is about 180 spoken words.

- Use only facts that you can prove. Keep a source for each date, name and number, and give the list to the user.
- Open with the strangest true fact. Then go forward in time. Close with the thing from the first line.
- `"picture": "search: words"` finds free pictures at NASA and Wikimedia Commons and prints the credit on the picture. Look at each found picture on the sheet: is it really the thing, the mission and the year that the voice names? If not, choose by eye: `broll.py "words" --image --list --dir FILM` shows 12 candidates by number in `found.jpg`. An exact number such as `search: PIA23645` or `search: commons:70819474` gets that picture.
- `name` and `role` on a picture are the date and the place. `spot` draws a ring around one point: `[x, y, "label"]`, from 0 to 1.
- `"air": "oldfilm"` makes an old film of a picture from the past. Use it one or two times. `"move": "draw"` draws the lines of an object first.
- A drawn picture among found ones gets the credit "Drawing" by itself. Never show a drawing as a photo. Do not draw real persons.

```json
{"look": "story", "voice": "deep", "scenes": [
 {"picture": "search: <<the thing, 1 to 4 words>>", "vo": "<<the strangest true fact>>"},
 {"picture": "search: <<the start>>", "name": "<<5 September 1977>>", "role": "<<place>>", "vo": "<<how it began>>"},
 {"picture": "search: <<the people or the machine>>", "vo": "<<what they wanted>>"},
 {"picture": ["search: <<one>>", "search: <<two>>", "search: <<three>>"], "vo": "<<what they tried, ^one ^two ^three>>"},
 {"picture": "search: <<the first result>>", "name": "<<date>>", "role": "<<place>>", "vo": "<<what they found>>"},
 {"say": "<<The plan ended.>>\n<<The *journey* did not.>>", "vo": "<<the turn>>"},
 {"picture": "search: <<the proof>>", "spot": [0.5, 0.5, "<<what to look at>>"], "vo": "<<Look closely. <0.5> ^There it is.>>"},
 {"count": "<<one true number>>", "label": "<<what it counts, date>>", "vo": "<<the number as something that people can feel>>"},
 {"picture": "search: <<today>>", "vo": "<<what it means today>>"},
 {"picture": "search: <<the thing from the first line>>", "vo": "<<the first line again, now with its meaning>>"},
 {"logo": "<<the subject in one line>>"}
]}
```

## explainer

How something works, for people who do not know it. 60 to 120 seconds, 130 spoken words a minute.

- Start with the question, not with the answer. Then one comparison from daily life.
- One new word for each scene. Say the word when its picture appears: `^` before a word in `vo` brings the next part.
- Show the parts first, then how they work together, then what goes wrong without them.
- One number is enough. End with the answer to the first question in one line.

```json
{"voice": "clear", "scenes": [
 {"say": "<<the question, 4 to 8 words>>", "vo": "<<the question, as a child asks it>>"},
 {"picture": "<<the comparison from daily life>>", "vo": "<<It is like ...>>"},
 {"chapter": "<<The parts>>"},
 {"layers": ["<<part>>", "<<part>>", "<<part>>"], "vo": "<<^first part, ^second part, ^third part>>"},
 {"feature": "<<icon:The part that matters most>>", "text": "<<what it does, 6 to 12 words>>", "vo": "<<the same in spoken words>>"},
 {"chapter": "<<How they work together>>"},
 {"flow": ["<<icon:Step>>", "<<icon:Step>>", "<<icon:Step>>", "<<icon:Step>>"], "vo": "<<^step ^by ^step ^now>>"},
 {"desk": ["<<what goes wrong without it>>", "<<and this>>", "<<and this>>"], "say": "<<Without it: *chaos*>>", "vo": "<<why it is needed>>"},
 {"count": "<<one true number>>", "label": "<<what it counts>>", "vo": "<<how big it is, as something that people can feel>>"},
 {"versus": [["<<What people think>>", "<<the mistake>>"], ["<<What is true>>", "<<the *truth*>>"]], "vo": "<<the mistake that most people make>>"},
 {"say": "<<the answer in one line>>", "vo": "<<the answer to the first question>>"},
 {"logo": "<<where to learn more>>"}
]}
```

## changelog

What is new in a product. 40 to 75 seconds, with music, no voice. Three to five news items.

- The best item first. Each item: its name, then the proof on the screen. Say what the user can do now, not what the team did.
- Use the words of the release notes. Do not add plans.

```json
{"music": "pulse", "scenes": [
 {"say": "<<the best new thing in 5 words or less>>"},
 {"chapter": "<<Item 1>>", "sub": "<<what you can do now>>"},
 {"screen": "<<picture name>>", "click": "<<words on it>>"},
 {"chapter": "<<Item 2>>", "sub": "<<what you can do now>>"},
 {"screen": "<<picture name>>", "zoom": "<<words on it>>", "say": "<<one line, one *marked* word>>"},
 {"chapter": "<<Item 3>>", "sub": "<<what you can do now>>"},
 {"code": ["$ <<the command>>", "✓ <<its answer>>"]},
 {"list": ["<<small thing>>", "<<small thing>>", "<<small thing>>"], "say": "Also new"},
 {"recap": true, "say": "<<All of it, today.>>"},
 {"logo": "<<Name and version>>", "cta": "<<Read the notes>>"}
]}
```

## tutorial

How to do one task, step by step. 60 to 150 seconds.

- Show the finished result first. Then one chapter for each step, three to five steps.
- Each step: where to look (`zoom`), what to press (`click`), what you see then.
- The voice uses the imperative and the exact words on the buttons. Leave time after each action: `<0.6>`.

```json
{"voice": "clear", "captions": true, "scenes": [
 {"screen": "<<picture of the finished result>>", "say": "<<What you will *have*>>", "vo": "<<In one minute you will ...>>"},
 {"chapter": "<<1. First step>>", "vo": "<<First, ...>>"},
 {"screen": "<<picture name>>", "zoom": "<<words on it>>", "vo": "<<Open ... and find ...>>"},
 {"screen": "<<picture name>>", "click": "<<words on it>>", "vo": "<<Press ... <0.6> You see ...>>"},
 {"chapter": "<<2. Second step>>", "vo": "<<Then ...>>"},
 {"prompt": "<<what to type>>", "button": "<<the button>>", "vo": "<<Write ... and press ...>>"},
 {"chapter": "<<3. Third step>>", "vo": "<<Last, ...>>"},
 {"code": ["$ <<command>>", "✓ <<answer>>"], "vo": "<<Run ... <0.5> It answers ...>>"},
 {"list": ["<<step 1>>", "<<step 2>>", "<<step 3>>"], "say": "That is all", "vo": "<<^one, ^two, ^three>>"},
 {"logo": "<<the result in one line>>", "cta": "<<Try it>>"}
]}
```

## data

One finding, told with its numbers. 45 to 90 seconds.

- One claim for the whole film. Every number has a source, and the source is on the screen near the end.
- First what people expect, then what the data shows, then why. Bars start at zero. A line can start at another number: then set `axis`, and the scale is shown.
- A long series is one line with two to four `notes`. The voice says each note, and the line stops there at the word: `^`.
- Do not type a long series. Write the brief with a few lines of Python that read the data file.
- Compare with something that people know.

```json
{"voice": "clear", "scenes": [
 {"count": "<<the number that surprises>>", "label": "<<what it counts, year>>", "vo": "<<the finding in one sentence>>"},
 {"say": "<<What people *expect*>>", "vo": "<<what most people think>>"},
 {"chart": ["<<1>>", "<<2>>", "<<3>>", "<<5>>", "<<6>>", "<<8>>", "<<9>>", "<<11>>"], "x": ["<<2019>>", "<<2026>>"], "notes": {"<<2019>>": "<<its value>>", "<<2023>>": "<<its value>>"}, "value": "<<last value>>", "say": "<<what the line shows, with its unit>>", "vo": "<<^It began at ... ^By twenty twenty-three ... ^Today ...>>"},
 {"chart": ["<<1>>", "<<2>>", "<<3>>", "<<4>>"], "x": ["<<2023>>", "<<2024>>", "<<2025>>", "<<2026>>"], "value": "<<last value>>", "say": "<<what the bars show, with its unit>>", "vo": "<<how it changed, one ^ for each bar>>"},
 {"versus": [["<<then>>", "<<value>>"], ["<<now>>", "<<*value*>>"]], "style": "both", "vo": "<<the comparison>>"},
 {"globe": ["<<place>>", "<<place>>", "<<place>>"], "say": "<<where it happens>>", "vo": "<<^where ^it ^happens>>"},
 {"flow": ["<<icon:Cause>>", "<<icon:Then>>", "<<icon:Result>>"], "vo": "<<^why ^it ^happens>>"},
 {"say": "<<what to do or think now>>", "vo": "<<the same>>"},
 {"logo": "<<Source: name, year>>"}
]}
```

## testimonial

A customer tells what changed. 45 to 90 seconds. Real words from a real person only.

- With a recording: `clip.py customer.mp4` prints the lines. Set `"voice": "customer.mp4"` and choose lines by number. Do not change what the person means.
- Order: the result, the pain before, the moment it changed, the number, the advice to others.
- Without a recording use `quote` scenes with the exact words, name and role.

```json
{"voice": "<<customer.mp4>>", "captions": true, "scenes": [
 {"talk": true, "name": "<<name>>", "role": "<<role, company>>", "vo": "<<numbers of the lines with the result>>"},
 {"desk": ["<<the pain before>>", "<<another one>>", "<<another one>>"], "corner": true, "vo": "<<lines>>"},
 {"split": [{"talk": true}, {"screen": "home"}], "vo": "<<lines: the moment it changed>>"},
 {"count": "<<the number>>", "label": "<<what it counts>>", "corner": true, "vo": "<<lines>>"},
 {"talk": true, "style": "card", "say": "<<3 to 6 of the exact words>>", "vo": "<<lines: the advice>>"},
 {"logo": "<<the promise>>", "cta": "<<Start free>>"}
]}
```

## reel

A tall film for Shorts, Reels and TikTok. 15 to 35 seconds. People often watch it without sound.

- The first 1.5 seconds decide: a question, a number or a strange picture. Nothing before it.
- One idea. Five to eight scenes. Captions come by themselves. The last picture leads back to the first one.

```json
{"size": "9:16", "voice": "bright", "scenes": [
 {"count": "<<the number that stops the thumb>>", "label": "<<what it counts>>", "vo": "<<the hook, 5 to 9 words>>"},
 {"say": "<<why it matters, 5 words>>", "vo": "<<the same in spoken words>>"},
 {"screen": "phone", "vo": "<<look at this>>"},
 {"list": ["<<one>>", "<<two>>", "<<three>>"], "vo": "<<^one, ^two, ^three>>"},
 {"versus": [["Before", "<<old>>"], ["Now", "<<*new*>>"]], "vo": "<<before and after>>"},
 {"logo": "<<the promise>>", "cta": "<<Link in bio>>", "vo": "<<the ask>>"}
]}
```

## hook

The logo stands still in the centre, and flat scenes cut around it on the beat. 8 to 12 seconds, no voice. For the top of a feed, or as the first seconds of a longer film.

- Six to ten things that the product does or has, 1 to 3 words each, with the icon of that thing.
- Name real things ("2,400 beaches"), not qualities ("Fast", "Simple").

```json
{"music": "drive", "bpm": 120, "scenes": [
 {"pin": ["<<icon>>:<<a thing it does>>", "<<icon>>:<<another>>", "<<icon>>:<<another>>", "<<icon>>:<<another>>", "<<icon>>:<<another>>", "<<icon>>:<<a number and its thing>>"]},
 {"logo": "<<the promise>>", "cta": "<<Start free>>"}
]}
```

## teaser

Fast words to music, before a launch. 15 to 30 seconds, no voice.

- Three to six words on the screen at one time. One picture of the product, not more. Keep the best thing for the end.

```json
{"music": "drive", "scenes": [
 {"say": "<<one promise, 2 to 4 words>>", "style": "giant"},
 {"beat": ["<<Word.>>", "<<Word.>>", "<<Word.>>"]},
 {"say": "<<what stops *now*>>"},
 {"screen": "home", "style": "spin"},
 {"count": "<<number>>", "label": "<<what it counts>>"},
 {"beat": ["<<Word.>>", "<<Word.>>", "<<Word.>>"]},
 {"wall": ["home", "<<Word>>", "<<Word>>", "<<Word>>"]},
 {"logo": "<<date or promise>>", "cta": "<<Join the list>>"}
]}
```
