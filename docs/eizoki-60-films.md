# The 60 films of eizoki.xyz, taken apart

The films belong to their makers. The prompts are on [eizoki.xyz](https://www.eizoki.xyz). This page has our own description of each film, with a link to its prompt.

Read on 27 and 28 December 2026. 60 films, 65,190 words of prompts. 59 prompts are "reconstructed": eizoki.xyz wrote them from the finished film. They are not the prompts of the makers. One is an original.
The numbers for length and cuts are my measurements of the 59 films that could be fetched. The rest is what the prompts say.

## What the films have in common

- Length: the middle film has 26 seconds. The longest has 86. A film of 90 seconds needs more ideas, not longer scenes.
- Cuts: 2.6 in 10 seconds in the middle film. The fast ones have 5 or more.
- A film has 13 beats. A beat has 1.8 seconds.
- 50 of 60 films start with a hook. 41 end with a logo or a call to act.
- Something moves at each moment. The camera drifts also when nothing else happens.

## How a prompt is built

1. **Visual system**: ground, two or three hex colours, one typeface, grain, corner radius. It is said one time and is true for the whole film.
2. **Beats with times**: `0.0-1.2 s`: what is on the screen, what moves, from where to where, and with which curve.
3. **Handoff**: how each scene turns into the next one. This is the part that makes a film feel expensive.
4. **Motion rules**: easing, overlap, blur, how long a thing is still.
5. **Sound**: which sound falls on which movement.
6. **What to avoid**: stock looks, bounce, long still moments.

The engine of this skill holds the parts 1, 3, 4, 5 and 6. The brief holds only the words of part 2.

## Techniques, and how to get them

### From scene to scene

| Technique | Films | In a brief |
|---|---|---|
| hard cut on a beat | 48 | `cut` (automatic) |
| one shape turns into the next | 38 | `carry`, `iris` (automatic when both scenes have a shape) |
| the camera flies through a word or a window | 25 | `zoom`, `dive` |
| blur over the cut | 21 | `blur` |
| the new scene pushes the old one out | 17 | `push` |
| a coloured shape covers the frame | 15 | `flood`, `iris` |
| everything shrinks into the logo | 12 | `recap`, then `logo` |
| tiles | 12 | `mosaic` |
| white flash | 11 | `flash` |
| soft fade | 9 | `fade` |
| a mask opens | 7 | `slit`, `stairs` |
| fast camera pan | 5 | `whip` |
| two pictures with the same shape | 3 | choose two pictures with the same form, `cut` |
| the page scrolls into the next scene | 3 | `push`, `stack` |

### Words

| Technique | Films | In a brief |
|---|---|---|
| text is typed | 50 | `prompt`, `code` |
| words come out of a blur | 28 | `fx: blur` |
| one word changes in its place | 26 | `{one\|two\|three}`, `roll` |
| a small label with an icon in the line | 25 | `[icon:Label]` |
| one word in the accent colour | 23 | `*word*` |
| one very large word | 21 | `style: giant` |
| a number counts up | 18 | `count` |
| letters with a colour gradient | 9 | `accent` with two colours, then `*word*` |
| letter after letter | 9 | `fx: wave` |
| rows of moving words | 8 | `style: rows` |
| a marker sweeps over a word | 6 | `==word==` |
| lines slide out of a mask | 5 | `fx: rise` |
| word after word | 5 | automatic; with a voice, each word at its time |
| a word on a rolling drum | 4 | `{one\|two\|three}` |
| outlined letters | 3 | `style: rows` |
| random letters settle into a word | 3 | `fx: decode` |

### Product and interface

| Technique | Films | In a brief |
|---|---|---|
| a cursor clicks | 42 | `screen` with `click` |
| a prompt box is filled | 27 | `prompt` |
| the camera goes to a button | 25 | `screen` with `click`; `logo` with `cta` |
| a stack of cards | 22 | `cards`, style `carousel` |
| a browser window | 22 | `screen` |
| chat messages | 21 | `chat` |
| a tilted window in space | 20 | `screen`, style `glide` or `laptop` |
| a phone | 19 | `screen: phone`, style `spin` |
| a list scrolls | 19 | `screen` with `scroll` |
| a progress bar or ring | 18 | `prompt` with `then`; `count` in % |
| a panel slides in | 18 | `split` |
| a wall of pictures | 17 | `wall` |
| a part of the screen is lifted and named | 16 | `screen` with `zoom` and `tag`; `spot` |
| a chart draws itself | 15 | `chart` |
| notices pop up | 14 | `desk`, style `alerts` |
| the machine thinks, step by step | 14 | `prompt` with `then` |
| a dashboard | 13 | `screen` |
| cards or photos spread like a fan | 12 | `picture` with a list |
| a selection box with handles | 12 | `[[word]]` |
| a cursor drags something | 11 | `[[word]]` |
| lines connect parts | 10 | `hub`, `flow` |
| logos around the product | 10 | `hub` |
| a switch | 6 | `switch` |

### Camera

| Technique | Films | In a brief |
|---|---|---|
| slow push in | 54 | automatic |
| the camera never stands still | 48 | automatic |
| pull back to see all | 32 | automatic |
| the camera follows the words | 28 | `style: follow` |
| the camera dives into a screen | 12 | `dive` |
| turn around an object | 11 | `layers`, `screen` style `spin`, `picture` with `move: orbit` |
| camera on a tripod | 11 | - |
| near things move faster | 9 | `picture`, `wall` |
| whip pan | 5 | `whip` |
| the camera pans along | 4 | `style: follow`, `flow`, `picture` with `move: left` |

## The films

## Launch Videos (30)

### Allo x Grok Bot: Give Your Bot a Phone

[prompt](https://www.eizoki.xyz/v/allo-x-grok-bot-give-your-bot-a-phone-edc01b47-7161-40fa-9cf5-af08753b88a0) · [film](https://x.com/The_Eniola1/status/2117188070327853283) · — · 0:22 · 1.8 cuts in 10 s

**Idea.** The mascot is both a character and an inline word, so it physically carries every message.  
**Hook.** A black blob drops from the top, squashes, becomes a two-eyed mascot; a blue headset lands on it.  
**Look.** White, light grey, navy; #FAFAFA #1F3A9E #0B1638 #FFD21F; semibold geometric sans centred.  
**Beats.** 0-1.5 s Blob falls, squashes into mascot, blinks · 1.5-2.6 s Loader dot becomes headset, drops on head; push in · 2.6-4.3 s 'Give your [mascot] a phone' builds around mascot · 4.3-6.4 s 'Its own number'; icon stretches into number pill · 6.4-8.7 s Phone rises; mascot drops into call banner, forwards call · 8.7-9.8 s 'Answers your calls' builds above waveform · 9.8-12.9 s Mascot texts customer; quote card and reply bubbles · 12.9-14 s 'Prepares your call-back list'; push into desktop chat · 14-16.3 s Large message cards stack; reply types · 16.3-18.4 s Yellow app icon bobs, slides; 'allo' types · 18.4-22 s 'Connect Allo to Grok Bot' with white mascot inline  
**Handoffs.** Mascot survives nearly every cut: into call banner, beside chat bubbles, returns white in final line.  
**Movement.** cubic-bezier(0.16,1,0.3,1); stretch 115%, squash 90%, settle 6-8 frames; word reveal 6 frames; pill 8 frames.  
**Sound.** music only, no sound effects, cuts on beat  
**What people remember.** The mascot sits as a word inside 'Give your _ a phone', then drops into the phone's caller avatar.  
**Take from it.** Inline-object headline: mascot at centre, words slide out from behind it under clip masks (6 frames each), then the object drops into the next scene's UI slot (avatar) as the text fades.  
**In a brief.** `screen: phone`, style `spin`; `chat`; `desk`, style `alerts`; `prompt` with `then`; `screen` with `scroll`; `fx: rise`; `[icon:Label]`; `prompt`, `code`; `recap`, then `logo`. Not in the engine: live waveform, word build. You need: a drawn figure (`cast`), logos.

### Appara: All Your Creative Tools in One

[prompt](https://www.eizoki.xyz/v/appara-all-your-creative-tools-in-one-742dd87e-9ca0-4aa2-8bee-48438290c3be) · [film](https://x.com/subheditss7/status/2120126585143738863) · Claude Fable 5.2 · 0:36 · 5.3 cuts in 10 s

**Idea.** Braces and brackets frame a changing sentence while the product's outputs pour into one place.  
**Hook.** Peach-violet gradient with a blurred silhouette; 'Imagine to have all your tools' builds from blur.  
**Look.** Light grey #E4E4E4 plus peach-violet and pink-orange gradients; #F7C08A #A78BF0 #EE3550; Inter, serif wordmark.  
**Beats.** 0-2 s Line builds from blur over gradient silhouette · 2-3 s Pixel-stair wipe to '{ in }' on grey · 3-4.9 s Words swap inside braces; thumbnail splits 'introducing' · 4.9-6 s Thermal false-colour room resolves into real photo · 6-8.1 s Studio photo; push toward monitor · 8.1-9 s Dive into monitor: cloud wordmark and prompt bar · 9-10.8 s Extreme close-up of prompt typing, scrolling · 10.8-12.7 s Full prompt; cursor clicks send · 12.7-14.9 s 'Building Image' process list builds line by line · 14.9-15.3 s Dot placeholder resolves into portrait · 15.3-21.7 s Portraits swap, fan out in 3D; 'gets better' words · 21.7-23 s Cards blur into pink-red-orange gradient wash · 23-25.8 s 'AI powered platform' line in widening brackets · 25.8-30.9 s Camera pans node canvas of connected cards · 30.9-33.9 s 'Let your thoughts reality' around tilted hills image · 33.9-35.6 s Image shrinks beside 'pa'; 'Appara' assembles  
**Handoffs.** Monitor screen becomes next scene; line becomes image strip then generation card; final image shrinks into wordmark.  
**Movement.** cubic-bezier(0.16,1,0.3,1); no bounce; 30 fps.  
**Sound.** electronic track, wash and wipe whooshes, typing ticks, send click, step chimes, shutter sounds, resolve  
**What people remember.** Camera dives into a monitor in a real studio and lands inside the product's cloud-sky prompt.  
**Take from it.** Brace frame: '{ }' with four corner dots around centre text; swap words every 0.4 s from blur, push braces and dots outward each change, slip a thumbnail between syllables.  
**In a brief.** `prompt`; `screen` with `click`; `prompt` with `then`; `count` in %; `picture` with a list; `cards`, style `carousel`; `hub`, `flow`; `screen`, style `glide` or `laptop`; `fx: blur`; `prompt`, `code`. Not in the engine: process list. You need: photos (`search:` or own files), pictures of the product (the script takes them), logos.

### Base44: Build It Your Way

[prompt](https://www.eizoki.xyz/v/base44-build-it-your-way-60424dff-5089-4ac1-983c-7808954f73a7) · [film](https://x.com/amnxnet/status/2030826954740691018) · — · 0:57 · 6.7 cuts in 10 s

**Idea.** Each prompt visibly morphs into its result, so building and refining feel like one continuous gesture.  
**Hook.** Cream canvas, giant 'You' with an orange blurred orb as the 'o'; the orb swells to fill frame.  
**Look.** Cream #F4F1EC with soft blobs #F2894A #C9B8F0, pixel-dot texture, film grain; clean grotesk, one huge serif.  
**Beats.** 0-0.9 s 'You' with orange orb as the o · 0.9-3.2 s Orb blob; prompt pill inline expands to prompt box · 3.2-4.8 s Quick cuts of generated apps, 0.3-0.4 s each · 4.8-6 s Wordmark centred, slow push · 6-7.8 s Trip-app prompt over dot field; send, dot loader · 7.8-9 s Dots colour into pixel map, become terrain · 9-10.8 s Trip app with 3D map; chat panel appears · 10.8-12.5 s Suggestion bar; cursor picks AI itinerary · 12.5-14.3 s Hiker photo with altitude chart card drawing · 14.3-17.3 s Prompt adds weather; dashboard collage assembles · 17.3-18.5 s Mountain dashboard slides to user management · 18.5-20 s Finance dashboard; connect prompt starts · 20-22.6 s Connect pill cycles Calendar, Notion, Drive · 22.6-24.6 s Connector pills; sheet fills, gauge counts · 24.6-29.7 s Add AI prompt; assistant panel slides in, chip clicked · 29.7-31.2 s Cash flow bar charts, counting numbers · 31.2-32 s Four 6-frame flash cuts of apps · 32-36.4 s 'Learn.' app restyled by prompt, colour flashes · 36.4-39.7 s Cursor drags hue slider, tone changes live · 39.7-42.6 s Black box; huge 'a mindfulness app' typing · 42.6-45 s Phone builds mindfulness app · 45-46.8 s Wellness website with yoga image row · 46.8-49.7 s Nutrition, calorie, AQI, weather widgets · 49.7-51.4 s Search pill, music player, orange sun · 51.4-56.5 s Logo types; 'Build it your way.' word by word  
**Handoffs.** Pills expand into boxes, boxes shrink into chat columns, loader dots become map, orange orb returns as logo.  
**Movement.** cubic-bezier(0.16,1,0.3,1); no bounce; 6-frame flash cuts; button press 3 frames; per-character typing.  
**Sound.** warm modern track, soft send clicks, typing ticks, flash-cut whooshes, final resolve  
**What people remember.** A small prompt pill appears between 'Building' and 'Your App' and swells into a full prompt box.  
**Take from it.** Prompt-morph loop: type in small pill (1.5 s), click send (3-frame press), pill animates width/height into chat column while result UI slides in; push in slowly; repeat with a refinement prompt.  
**In a brief.** `prompt`; `screen` with `click`; `[[word]]`; `chart`; `split`; `cards`, style `carousel`; `screen`; `screen: phone`, style `spin`; `prompt` with `then`; `count` in %. You need: photos (`search:` or own files), pictures of the product (the script takes them), logos.

### Base44: Your Next Adventure

[prompt](https://www.eizoki.xyz/v/base44-your-next-adventure-493b4818-d26b-4807-b2e6-2447cf002b3e) · [film](https://x.com/amnxnet/status/2046858362760118578) · — · 0:50 · 5.2 cuts in 10 s

**Idea.** Follow one bike-rental app from a single prompt through to publish, with thermal washes as the energy.  
**Hook.** Code glyphs orbit a centre word that steps 'Build', 'Build apps', 'that scale'.  
**Look.** Cream #EFEBE5 and thermal #FF8A2A #F5A0D0; dark #141414 with lime, violet; wide grotesk display.  
**Beats.** 0-1.6 s Code glyphs orbit changing centre words · 1.6-3.9 s Cards collage around words, collapse to orange dot · 3.9-5.3 s Dot becomes logo; name types · 5.3-6.9 s Prompt box with app request; send pressed · 6.9-7.5 s Thermal cyclist floods frame with code text · 7.5-9.6 s App hero; giant headline scrolls over photo · 9.6-11.1 s File tree builds line by line · 11.1-12.2 s Route screen; map line draws · 12.2-13.5 s Aerial hills; location dot moves on trail · 13.5-15 s 'Connect to Calendar' pills snap together · 15-16.4 s Blurred booking bars stream over calendar · 16.4-18.5 s Booking calendar; one card turns lime and lifts · 18.5-21 s Phone ride tracker counts, then Ride Complete · 21-22.1 s My Rides table pan · 22.1-23.2 s Toolbar close-up; cursor clicks GitHub · 23.2-25.3 s Huge monospace git push types · 25.3-26.9 s Code lines scroll, one highlighted · 26.9-28.9 s Macro black-and-white bike cassette · 28.9-31.3 s Chat writes; product page updates · 31.3-33 s Order Complete card; push into photo · 33-35.1 s Heat-map photo; click Start Security Check · 35.1-37.2 s Grid collage with stat cards · 37.2-38.9 s Damage report; click Apply Fixes · 38.9-41.5 s Dot-icon field clears into shield · 41.5-43.3 s Cursor clicks Publish · 43.3-45.7 s Finished screens quick cuts · 45.7-49.9 s Logo, then 'Build it your way' types in pill  
**Handoffs.** Collage collapses to orange dot which becomes logo; thermal image resolves into UI; photo pushes into next scene.  
**Movement.** cubic-bezier(0.16,1,0.3,1); 2-3 frame staggers; beats 1-2 s; no crossfades.  
**Sound.** driving electronic track, cursor clicks, keyboard ticks, glitch hits, shield and publish swell  
**What people remember.** A thermal heat-map wash floods the frame on send and resolves into the generated app.  
**Take from it.** Collage-to-dot: 8-10 cards fly from edges (2-3 frame stagger, expo-out), hold, scale group toward centre to a single dot in 0.5 s, dot becomes logo mark and wordmark types beside it.  
**In a brief.** `prompt`; `screen` with `click`; `cards`, style `carousel`; `chart`; `screen` with `scroll`; `screen: phone`, style `spin`; `screen`; `wall`; `screen` with `zoom` and `tag`; `spot`. You need: photos (`search:` or own files), pictures of the product (the script takes them), logos.

### Duolingo: One App. Full Fluency.

[prompt](https://www.eizoki.xyz/v/duolingo-one-app-full-fluency-f385b53d-a768-4a75-a826-4eb648935302) · [film](https://x.com/MSpheremedia/status/2120214597579964720) · — · 0:16 · 1.2 cuts in 10 s

**Idea.** Keep a buoyant 3D world moving while short promises swap in the centre.  
**Hook.** Blurred green 'Sp' resolves to 'Speak'; owl pops in and multilingual greeting cards spin in.  
**Look.** Bright white #FAFAFA with pastel glows; #58CC02 #FF9600 #9A9A9A; bold rounded sans, glossy 3D props.  
**Beats.** 0-1.6 s 'Speak Any Language'; owl and greeting cards · 1.6-3 s Flag cards slide in rows; 'Anywhere in the World' · 3-4.8 s 3D stepping stones; 'Fun Learning' to 'Play Every Day' · 4.8-6 s 'Daily Quests'; XP bar fills to chest · 6-8.1 s Streak timeline; counter to 365 · 8.1-12 s Rotating phone tunnel; copy swaps to 'Full Fluency' · 12-14.2 s Green ball bounces, letters fall, ball becomes icon · 14.2-16.1 s Logo and icon hold  
**Handoffs.** Card flies toward camera into 3D world; colour wash to yellow; blurred timeline into phone tunnel.  
**Movement.** back.out about 1.6 on owl, cards, ball; strong ease-outs elsewhere.  
**Sound.** cheerful track, card pops, swap whooshes, XP fill, chest sparkle, counter ticks, logo hit  
**What people remember.** A green ball bounces around the assembling wordmark and lands as the app icon.  
**Take from it.** Streak counter: horizontal tile timeline scrolls left accelerating while large number counts 27 to 365 in 1.8 s, milestone tiles pass, then motion-blur out.  
**In a brief.** `picture` with a list; `prompt` with `then`; `count` in %; `screen: phone`, style `spin`; `screen`, style `glide` or `laptop`; `fx: blur`; `*word*`; `{one|two|three}`, `roll`; `count`; `blur`. Not in the engine: phone tunnel, floating props. You need: 3D objects, a drawn figure (`cast`), pictures of the product (the script takes them), logos.

### EditCall: Stop Looking Everywhere

[prompt](https://www.eizoki.xyz/v/editcall-stop-looking-everywhere-308ddd46-cf2a-4600-89e5-59d28fc6d051) · [film](https://x.com/LordyVisuals/status/2120138475899084871) · — · 0:19 · 5.8 cuts in 10 s

**Idea.** Show the chaos of hunting clients, then wipe it away with one calm product.  
**Hook.** Black with blue halo; 'Are you still looking for a client' assembles with blur and spacing shifts.  
**Look.** Black with halo #2E3BE8 #8C8CF5, white #FAFAFA scenes, blue sky; wide clean sans.  
**Beats.** 0-1 s 'Are you' slides in blurred · 1-1.9 s 'Still' tracks tighter, breaks apart · 1.9-3.1 s Letters scatter into 'Looking for a client' · 3.1-4.2 s Job-board names scroll; centre one boxed · 4.2-7.2 s Woman cutout; headlines and chat windows pile up · 7.2-7.7 s Black panel expands, wipes clutter · 7.7-9.2 s Braced words chain: 'Editcall puts the clients' · 9.2-10.2 s 'Want to work with' types · 10.2-11.6 s Open jobs interface rises · 11.6-13.1 s Giant 'Create' pill · 13.1-14.8 s Project chat messages appear · 14.8-16.1 s 'Stop looking everywhere' on grid · 16.1-17.9 s Sky with ASCII clouds; 'Find Clients on EditCall' · 17.9-18.9 s Credit card on white  
**Handoffs.** A panel grows out of one window to become the next background; words enter braces as previous leaves.  
**Movement.** cubic-bezier(0.16,1,0.3,1); job names about 0.25 s each.  
**Sound.** moody electronic build, word whooshes, scroll ticks, notification pings, wipe hit, typing clicks, sky swell  
**What people remember.** Discord and DM windows pile up around the person, then one black panel expands and clears everything.  
**Take from it.** Pain pile-up then clear: stack windows around subject every 0.3 s at different depths under a giant headline, then scale one black panel with selection handles to full frame in 0.3 s.  
**In a brief.** `[[word]]`; `screen` with `scroll`; `cards`, style `carousel`; `screen` with `click`; `logo` with `cta`; `chat`; `screen`; `fx: blur`; `fx: wave`; `prompt`, `code`. Not in the engine: window pileup. You need: photos (`search:` or own files), pictures of the product (the script takes them), logos.

### ewy.io: Your AI Interviewer

[prompt](https://www.eizoki.xyz/v/ewy-io-your-ai-interviewer-6c4de137-fd67-4af3-bd92-d0f913bc554b) · [film](https://x.com/motionstashco/status/2120983506230681641) · — · 0:48 · 3.1 cuts in 10 s

**Idea.** An orb character walks you through the whole hiring flow, from clutter to ranked candidates.  
**Hook.** Black; 'Hiring is tough.' while recruiting message cards and clutter crowd in.  
**Look.** Near-black #07080C UI, bottom glow #2FE0D0 #E040D0 #F2A33A #7B4BE8, iridescent orb; Inter white.  
**Beats.** 0-1.7 s 'Hiring is tough' amid crowding clutter · 1.7-3.2 s 'We just made it easy' gradient word · 3.2-5.5 s 'Hi, I'm Evy' with orb on white · 5.5-7.3 s 'Let me show you how this works' · 7.3-9 s Create interview form tilts in · 9-11.3 s Suggested questions; cursor picks category · 11.3-12.3 s Drag spreadsheet into upload tile · 12.3-13.5 s Giant Create Interview button clicked · 13.5-15.9 s SMS invites; candidate rows stack · 15.9-17.1 s Perspective calendar; 'Automatic scheduling' · 17.1-23.9 s Video interview with scrolling transcript · 23.9-25.2 s 'Then you get everything' · 25.2-31 s Ranked table, candidate report scores · 31-35.5 s Manual review panel and transcript pan · 35.5-38 s Train AI dialog; submit feedback · 38-40.5 s Feedback submitted pill and medallion · 40.5-44.5 s 'Stop screening 3%' flips to '50%' · 44.5-46 s 'Find your best candidates' with portraits · 46-48.4 s Orb, evy.io types, Book Demo button  
**Handoffs.** Orb persists as guide; glow colour shifts per section; sections otherwise hard cut.  
**Movement.** cubic-bezier(0.16,1,0.3,1) arrivals; slow ease-in-out tilts.  
**Sound.** warm electronic, pointer clicks, row pops, glassy sweep, rising percentage ticks, resolve  
**What people remember.** Silhouettes turn into real faces as 'screening 3%' climbs and flips to 'start screening 50%'.  
**Take from it.** Flip stat: pill 'Stop screening N%' with number counting, silhouettes in circles around; at peak swap verb to 'Start' and crossfill silhouettes with portraits one by one.  
**In a brief.** `screen` with `click`; `[[word]]`; `screen` with `click`; `logo` with `cta`; `split`; `screen` with `scroll`; `chat`; `screen`; `screen`, style `glide` or `laptop`; `prompt` with `then`; `count` in %. You need: photos (`search:` or own files), logos, pictures of the product (the script takes them).

### Fastlane: Your Next Winning Ad, on Autopilot

[prompt](https://www.eizoki.xyz/v/fastlane-your-next-winning-ad-on-autopilot-ff0075e0-9796-45d1-afbe-224258a6eae1) · [film](https://x.com/gauravsbuilding/status/2119609606007857368) · Claude Fable 5.2 · 0:40 · 5.2 cuts in 10 s

**Idea.** Contrast a century of handmade, guessed ads with a machine that runs by itself.  
**Hook.** Archive office footage; big '10' ticks to '100' with 'For ... years'.  
**Look.** Near-black #050505, halftone archive, red #E52222 and green #2EE87A pixels, ember glow #E2511A; white sans.  
**Beats.** 0-1.3 s Archive footage; counter 10 to 100 · 1.3-3 s 'Every ad was made by hand' with inline thumbnails · 3-3.5 s Blurred magazine print whips past · 3.5-4.3 s 'EVERY CAMPAIGN' types over halftone portrait · 4.3-6.7 s 'Depended on us'; word scatters to particles · 6.7-7.5 s 'Guessing.' on flickering collage · 7.5-8.5 s 'Testing.' over pixel noise · 8.5-9.9 s 'Waiting' scrambles into 'Until now.' · 9.9-11.8 s Eye macro with HUD; 'It researches' · 11.8-13 s Red pixel grid; 'It generates' · 13-14.4 s Green pixel grid; 'It ships' · 14.4-15.4 s Pixels form world map; 'It learns' · 15.4-18.4 s 'Self-learning ads' with inline rocket video · 18.4-20.9 s Dashboard with avatar; input types · 20.9-22.7 s Ad cards slide in, tilted · 22.7-24.3 s Cards multiply into ad wall; toast · 24.3-28.8 s Wall becomes mosaic number 70,000+ · 28.8-31.9 s Hyperspace tunnel; 'Now it's your turn' · 31.9-35 s Ad card flips over rising revenue line · 35-39.6 s Logo and tagline resolve from pixel noise · 39.6-40 s Fade to black  
**Handoffs.** Pixel grid becomes world map; ad row becomes wall becomes number; noise resolves into logo.  
**Movement.** Archive cuts every 0.4-0.5 s; card flips 0.4 s; whip 6 frames; counters smooth.  
**Sound.** dark build to beat, glitch ticks, tunnel and flip whooshes, counter ticks  
**What people remember.** A wall of hundreds of ads collapses into a giant '70,000+' made of those ad images.  
**Take from it.** Scale proof: card row (2 s) multiplies into thumbnail grid with fast camera pull-back, then tiles regroup as pixels of a huge counting number, caption types under it.  
**In a brief.** `prompt`; `cards`, style `carousel`; `wall`; `desk`, style `alerts`; `chart`; `screen`; `screen` with `zoom` and `tag`; `spot`; `screen`, style `glide` or `laptop`; `count`. Not in the engine: pixel grid, particle scatter. You need: footage (`clip`), photos (`search:` or own files), pictures of the product (the script takes them), logos.

### Folio: Turn Your Thesis Into a Fund

[prompt](https://www.eizoki.xyz/v/folio-turn-your-thesis-into-a-fund-194aa7ce-4861-44be-bd03-1e8d8d314138) · [film](https://x.com/folio_market/status/2119893505158119703) · — · 0:13 · 1.5 cuts in 10 s

**Idea.** Show a thesis becoming a fund through three exact interactions: pick, weigh, join.  
**Hook.** Grainy cloud sky; 'Got a thesis?' resolves through a letter scramble.  
**Look.** Halftone pale sky #BFD8F2 and fibre paper #F3F0EA, torn edges, strip #4A3426; grey Inter medium.  
**Beats.** 0-1.1 s 'Got a thesis?' scrambles in · 1.1-2.3 s Scrambles to 'Turn it into a fund.' · 2.3-2.6 s Sky tears away to paper · 2.6-5.8 s Cursor picks five ticker chips; counter · 5.8-9.3 s Weight sliders dragged to 100%, turns green · 9.3-10.3 s Torn sky sweeps back; 'Join the waitlist' · 10.3-11.4 s Scrambles into 'on folio.market' · 11.4-13.1 s Scrambles into logo and name  
**Handoffs.** Scramble morphs one line into the next and into logo; chip grid dissolves into weights panel.  
**Movement.** Ease-in-out slider drags; cubic-bezier(0.16,1,0.3,1) UI; no bounce.  
**Sound.** soft minimal track, paper tear, scramble ticks, chip clicks, slider drags, fully-allocated chime  
**What people remember.** The sky rips open like paper to reveal the product, then sweeps back to frame the CTA.  
**Take from it.** Fill-to-100: five sliders dragged in turn (0.5 s each) by a cursor, bottom bar steps 20/35/60/90/100 and turns green with label; then scramble text to CTA, URL, logo.  
**In a brief.** `screen` with `click`; `[[word]]`; `wall`; `prompt` with `then`; `count` in %; `fx: decode`; `accent` with two colours, then `*word*`; `{one|two|three}`, `roll`; `flood`, `iris`; `tear`. Not in the engine: slider drag, ticker chips. You need: logos.

### fomo: Elysium Is Now Live

[prompt](https://www.eizoki.xyz/v/fomo-elysium-is-now-live-63c3ba32-9a98-43de-b7ee-5fb651638cb3) · [film](https://x.com/fomo/status/2119785458762952766) · — · 0:19 · 1.0 cuts in 10 s

**Idea.** Blooming light and liquid morphs carry the viewer from announcement type straight into the phone UI without visible cuts.  
**Hook.** Black 4 frames, navy gradient with violet glow arches down, 'Elysium is now live' fades in left to right.  
**Look.** Navy-to-indigo gradient #0A0A1A, #2A2350, #5A5CE0 bloom, #3B6BFF rim; small medium white Inter; dark trading UI.  
**Beats.** 0-1.3 s 'Elysium is now live' builds left to right under violet glow · 1.3-2.1 s White bloom bursts from top, partner logo appears centre · 2.1-3.3 s Bloom flips, 'on fomo' text merges into gooey blob · 3.3-4.4 s Blob becomes phone corner; phone rises with fomo balance screen · 4.4-7.7 s Chain list scrolls, Elysium ticked, Confirm pressed · 7.7-9.2 s Confirm button expands to panel, $0 rolls to $250 · 9.2-11.1 s Keypad pans into view, Slide to buy slider fills · 11.1-12.9 s 'buy successful' with fomo logo, partner coins float inward · 12.9-14.4 s 'earn 2x trader rewards' with tiny powered-by line · 14.4-17.2 s Rewards phone rises, Claim all pressed, balance counts up · 17.2-18.6 s 'on all Elysium tokens' · 18.6-19.4 s fomo wordmark holds  
**Handoffs.** Text becomes blob becomes phone; Confirm button expands into the counter panel; counter is already on the next phone screen.  
**Movement.** cubic-bezier(0.16,1,0.3,1); list rows every 0.25 s; button lightens 3 frames; black open 4 frames  
**Sound.** minimal electronic bed, whoosh on blooms, liquid sound on blob morph, ticks on list and counters, click on Confirm, swipe on slider, chime on success  
**What people remember.** The words 'on fom' stretch into two white blobs, pull into one, and become the corner of a rising phone.  
**Take from it.** Button-to-counter: pressed Confirm button scales into full panel, fades near-black, shows grey $0, digits roll vertically to target in 0.5 s, camera pulls back revealing it sits on the next phone screen.  
**In a brief.** `screen: phone`, style `spin`; `screen` with `scroll`; `screen` with `click`; `switch`; `screen` with `click`; `logo` with `cta`; `prompt` with `then`; `count` in %; `hub`; `split`; `fx: rise`. You need: pictures of the product (the script takes them), logos.

### FRGMT: One Library, Every Way to Deliver

[prompt](https://www.eizoki.xyz/v/frgmt-one-library-every-way-to-deliver-b74be25c-7f4a-442b-9581-ba5ba64bf344) · [film](https://x.com/1amanly/status/2120027063281451171) · — · 0:27 · 2.2 cuts in 10 s

**Idea.** State the tool sprawl in calm blurred-in type, then answer it with one mark and a single roller of everything it replaces.  
**Hook.** Black with drifting glass shards; 'Too many' resolves from strong blur, then 'tools'.  
**Look.** Black #030303, glossy graphite glass shards, faint grid; small white Inter with glow; blur-in reveals.  
**Beats.** 0-1.7 s 'Too many tools' resolves from blur, shrinks away · 1.7-3.1 s 'to deliver one project' · 3.1-5.1 s App icons pop into widening dark pill, blur away · 5.1-6 s 'Not anymore.' resolves from blur · 6-7.6 s Light sweep reveals glossy F icon tile on grid · 7.6-10.7 s Vertical word roller: five capabilities · 10.7-11.4 s 'One library.' · 11.4-12.9 s 'Every way to deliver it.' · 12.9-14.5 s Photo gallery grid scrolls with slow push · 14.5-17.9 s Video review player, comments slide in one by one · 17.9-19.8 s Cinema mode player, slow push, blurs out · 19.8-22 s 'Everything you make' splits for stacked product chips · 22-23.2 s 'finally in one system.' · 23.2-26.8 s Icon, spaced wordmark and URL type in  
**Handoffs.** Shards and grid persist across type beats; icon tile gives way to the roller; hard cuts into product shots.  
**Movement.** Blur-in 0.3 s with slight scale-down; roller step 0.55 s with blur; icon pop small overshoot  
**Sound.** deep minimal score, whoosh on blur reveals, ticks on icon pops, ticks on roller steps, low resolve on end card  
**What people remember.** A centred word roller with dim previous and next words clicks through every capability under the F mark.  
**Take from it.** Word roller: three rows, current large white, neighbours dim; step up every 0.55 s with motion blur; five items; last one scales up and brightens, then cut to the summary line.  
**In a brief.** `screen` with `scroll`; `chat`; `screen`; `wall`; `fx: blur`; `{one|two|three}`; `prompt`, `code`; `[icon:Label]`; `blur`. Not in the engine: icon pill. You need: pictures of the product (the script takes them), photos (`search:` or own files), footage (`clip`), logos.

### Grok Bot 1.0: Your New AI Teammates

[prompt](https://www.eizoki.xyz/v/grok-bot-1-0-your-new-ai-teammates-c711b12c-6c9d-458f-9d43-d1e2396b24fc) · [film](https://x.com/krocits/status/2120586736925557112) · — · 1:19 · 2.6 cuts in 10 s

**Idea.** Each AI agent is a squishy mascot with its own background colour, seen working inside a team's real launch.  
**Hook.** 'Introducing Grok Bot 1.0' with colourful bots orbiting and a huge black bot peeking in.  
**Look.** White #FAFAFA, per-bot backgrounds #B8A8F0 #D9E8FA #D6F5E8 #FBE3D6 #F8D6E0; small black Inter; blob mascots.  
**Beats.** 0-1 s Bots orbit intro line, giant bot peeks · 1-4.2 s Bot close-up shrinks into notification avatar · 4.2-7.6 s 'Introducing Grok Bot', beta flips to 1.0 · 7.6-12.6 s Voice widget, giant 'join the call', bot replies · 12.6-14.4 s Close-up Admit card, cursor clicks · 14.4-19.4 s Video call grid; blue bot shape-shifts · 19.4-21 s 'Learns and makes recommendations' slides in · 21-24.3 s Research Bot chat, avatar hops out · 24.3-28.4 s Bot runs along chart line, tooltip values tick · 28.4-33.4 s Feedback message, reactions, push into question · 33.4-40 s 'Works with other bots', bots hand off messages · 40-49 s Design tool: headline replaced, campaign layouts pan · 49-51.4 s 'Knows your business' · 51.4-61.3 s Deck Bot voice, revenue slide, sensitive warning, approve · 61.3-68.8 s Campaign live, ads fan in, reaction tooltip grows · 68.8-70.4 s Pink bot close-up bobbing · 70.4-74.5 s 'Say hi to your new teammates', bots pop · 74.5-79.1 s Bots merge into icon, 'Grok Bot' types  
**Handoffs.** Mascot close-up shrinks into avatar; call shrinks aside for chat; bots merge into the final icon.  
**Movement.** Squash and stretch, bounce on reactions; no curves or frame counts given  
**Sound.** bouncy track, message pops, notification chimes, Admit click, mascot boings, typing ticks, cheerful logo hit  
**What people remember.** A round blob bot fills the screen, then shrinks into the avatar on a work notification.  
**Take from it.** Agent chapter loop: white title card (1.5 s), tinted background per agent, widget or message with typing beat, push into the key line, one cursor or reaction action, pull back.  
**In a brief.** `chat`; `desk`, style `alerts`; `screen` with `click`; `[[word]]`; `chart`; `hub`; `screen` with `zoom` and `tag`; `spot`; `picture` with a list; `screen`. Not in the engine: slide in. You need: pictures of the product (the script takes them), photos (`search:` or own files), logos, a drawn figure (`cast`).

### Higgsfield SuperComputer: Launch an Entire Campaign

[prompt](https://www.eizoki.xyz/v/higgsfield-supercomputer-launch-an-entire-campaign-56ac28b8-ddb9-4bfc-a76c-ce5cca76f3fc) · [film](https://x.com/Hazene_Edit/status/2120547103348772919) · — · 0:29 · 3.4 cuts in 10 s

**Idea.** Ask one bold question, then show a single prompt fanning out into every campaign asset, approved with one click.  
**Hook.** 'What if one AI' types on white with a lime logo tile inline; product images float in around it.  
**Look.** White #FAFAF7, charcoal #161616 with dots, acid lime #C8F03C; tiny Inter; fashion imagery.  
**Beats.** 0-1 s 'What if one AI' types with logo tile · 1-3.4 s Asset collage rings the question, then tightens · 3.4-4.85 s Higgsfield wordmark, 'SuperComputer' types · 4.85-8.3 s Composer pushed in, request types, cursor sends · 8.3-10.4 s Agent activity feed builds with timer · 10.4-11.8 s Creative brief scrolls, Approve clicked · 11.8-13.6 s Liquid lime glow floods, image stack fans · 13.6-15.9 s Images drop into composer, second prompt types · 15.9-18.5 s Website blooms from card, camera glides down · 18.5-21.1 s Image, Video, Website output cards swing in · 21.1-23.5 s Pull back to mosaic, shrinks around logo · 23.5-26.8 s Logo and 'SuperComputer' types · 26.8-29.2 s Editor credit  
**Handoffs.** Approve pill spawns glow and image stack; stack drops into the next composer as thumbnails; mosaic shrinks to logo.  
**Movement.** cubic-bezier(0.16,1,0.3,1); no frame counts given  
**Sound.** driving track, typing ticks, clicks on send and Approve, liquid whoosh, pops on cards, resolve on logo  
**What people remember.** Clicking a small lime Approve pill floods the frame with liquid lime and a fan of campaign images rises out.  
**Take from it.** Question collage: type a question with inline logo tile; 15 asset thumbnails drift in from all sides into a ring (1.3 s), each rotating slightly; ring shrinks to centre; clear to wordmark.  
**In a brief.** `prompt`; `screen` with `click`; `prompt` with `then`; `screen` with `scroll`; `picture` with a list; `cards`, style `carousel`; `screen`; `wall`; `screen`, style `glide` or `laptop`. You need: pictures of the product (the script takes them), photos (`search:` or own files), footage (`clip`), logos.

### Meeting Ghost: It Joins Your Sales Calls

[prompt](https://www.eizoki.xyz/v/meeting-ghost-it-joins-your-sales-calls-0aa61442-afda-4bec-89a8-07282c303974) · [film](https://x.com/Shajareditx/status/2121575276081451174) · — · 0:14 · 2.1 cuts in 10 s

**Idea.** A cute ghost mascot that visibly attends the call makes an invisible note-taker tangible.  
**Hook.** Tilted floating phone seen from below, counters rising, purple stars drifting around it.  
**Look.** Near-black #050308, violet #3A0F80-#7A3BE0, lilac #C8A8FF; small white Inter; glassy cards, ghost mascot.  
**Beats.** 0-2.6 s Phone dashboard counters tick, camera swings oblique · 2.6-3.8 s 'It joins your sales calls' builds from blur · 3.8-5.8 s Video call window slides in, ghost floats beside · 5.8-7 s Audio player with waveform over faint transcript · 7-8.9 s 'Unqualified lead' pill over phone, push on ghost · 8.9-10.7 s Call control panel, push to red hang-up · 10.7-12.2 s Maker mark appears on black · 12.2-14 s Concept-product disclaimer types  
**Handoffs.** Ghost recurs across phone, call and status pill; black type card splits sections.  
**Movement.** cubic-bezier(0.16,1,0.3,1); slow ease-in-out camera tilts  
**Sound.** dreamy track, counter ticks, whoosh on tilt, notification chime, ghost pop, pause click, call-end tone  
**What people remember.** A white ghost floats next to the live video call window, listening.  
**Take from it.** Verdict pill: audio pill with animated waveform over faint scrolling transcript (1.2 s), then gradient pill rises, turns white status 'Unqualified', extends to 'Unqualified lead' with dot, 0.25 s steps.  
**In a brief.** `screen: phone`, style `spin`; `screen`, style `glide` or `laptop`; `desk`, style `alerts`; `screen` with `zoom` and `tag`; `spot`; `screen` with `click`; `logo` with `cta`; `prompt` with `then`; `fx: blur`; `count`; `prompt`, `code`. Not in the engine: audio waveform. You need: pictures of the product (the script takes them), footage (`clip`), 3D objects, logos, a drawn figure (`cast`).

### Opal: Better Marketing (Sound Redesign)

[prompt](https://www.eizoki.xyz/v/opal-better-marketing-sound-redesign-a95af50a-1a64-46b6-9a55-d3572c41480d) · [film](https://x.com/tvnxty/status/2119900321556443384) · — · 1:26 · 1.1 cuts in 10 s

**Idea.** Editorial serif statements alternate with visible UI proof of a memory layer, every action timed for a sound hit.  
**Hook.** Team photos and colour blocks stack into a collage as serif 'AI made every marketer faster' builds.  
**Look.** Light #EEF0F2 collage, then #141416 with aurora #7B3FE4 #E04FC8 #3A6BFF; editorial serif plus sans.  
**Beats.** 0-3 s Photo collage stacks, serif line builds around · 3-5.8 s 1-3 frame cut burst, stressed-worker panels slide · 5.8-8.4 s 'benefits of AI without losing control' · 8.4-10.2 s 'You need a memory layer' · 10.2-12.7 s Line collapses to mark, calendar rises · 12.7-18.2 s Thinking tree adds memory lines · 18.2-20.6 s 'Every marketer, every agent' inline images · 20.6-25.5 s Prompts type in turn, send clicked · 25.5-28.5 s Gem spinning, Thinking · 28.5-32.4 s Answer types, pull back to chat · 32.4-36 s Campaign bars sweep across calendar · 36-39.5 s 'Memory Layer combines two key parts' · 39.5-49.5 s Brand image dragged in, brief types, acknowledged · 49.5-52 s 'second part is living context', corner dots spread · 52-56.7 s Curved lines connect product photos while panning · 56.7-60.9 s Generated posts and dashboard along chain · 60.9-66.5 s Serif lines on shared intelligence · 66.5-72 s Chip rows slide, cursor selects two · 72-78.5 s Customer logos pop and shuffle · 78.5-84.3 s 'Better marketing, faster, for less, brand' · 84.3-85.6 s Opal logo over glow  
**Handoffs.** Line collapses into mark; gem carries thinking to answer; one continuous pan links product shots.  
**Movement.** cubic-bezier(0.16,1,0.3,1); pop 95% over 4 f; burst cuts 1-3 f; tree line every 0.8 s  
**Sound.** calm bed, foley per keystroke, send and click hits, chip hits, line-draw sound, logo pop hits  
**What people remember.** Thin white curves draw photo to photo as the camera pans along one connected chain of marketing work.  
**Take from it.** Memory tree: agent glyph plus 'Thinking...' then verb-object lines appear every 0.8 s along a thin vertical guide, list scrolls up, ending 'Everything's in sync'.  
**In a brief.** `prompt`; `screen` with `click`; `[[word]]`; `chat`; `prompt` with `then`; `screen`; `hub`, `flow`; `wall`; `split`. You need: pictures of the product (the script takes them), photos (`search:` or own files), logos.

### Proto: The Designer's IDE

[prompt](https://www.eizoki.xyz/v/proto-the-designer-s-ide-ff417128-5eaf-420d-a28e-95b245b60701) · [film](https://x.com/bitmapstudio/status/2119785932501270946) · — · 0:38 · 2.6 cuts in 10 s

**Idea.** Each feature gets its own frame colour and matching giant cursor, separated by white type cards.  
**Hook.** Coloured specks fall, 'Introducing the' builds, crystal cluster drops in with a bounce.  
**Look.** White #FAFAFA, halftone crystals; frames #E8B83A #E0257A #3DA0F0 #7A3CE8; small near-black Inter.  
**Beats.** 0-2.1 s 'Introducing the Designer's IDE', crystals drop · 2.1-3.3 s Crystals swing to bottom, 'Proto' · 3.3-4.9 s 'The shape of' plus inline Cursor logo · 4.9-6.2 s Mustard frame app, push to chat input · 6.2-8 s Prompt types, giant cursor clicks send · 8-9.3 s Agent response appears beside calendar · 9.3-10.8 s Calendar events rearrange into grid · 10.8-12.2 s 'creative exploration of' Midjourney logo · 12.2-18.5 s Magenta: Alternates prompt, variants build · 18.5-22.5 s Variant tree with connectors, dive into one · 22.5-23.8 s 'See all the states' · 23.8-30 s Blue: state map nodes switch app states · 30-31.1 s 'and share instantly' with named cursors · 31.1-34.8 s Violet: copy link, paste in new tab · 34.8-35.2 s Multiplayer cursors over shared calendar · 35.2-38.2 s 'Get early access' URL, crystals rise  
**Handoffs.** Calendar app persists across all sections; frame and cursor colour change; white type cards between.  
**Movement.** cubic-bezier(0.16,1,0.3,1); crystals gentle springs; grid slight stagger  
**Sound.** playful track, cursor clicks, key ticks, pops on variants and nodes, sparkle hit on crystals  
**What people remember.** A dangling cluster of faceted crystals bookends giant section-coloured cursors reshaping a calendar.  
**Take from it.** Feature section template: white card with one coloured keyword (1.2 s), hard cut to app in thick same-colour border, matching giant cursor, zoom to target, click, pull back to result building progressively.  
**In a brief.** `screen` with `click`; `prompt`; `screen` with `click`; `logo` with `cta`; `screen`; `hub`, `flow`; `screen` with `zoom` and `tag`; `spot`; `[[word]]`; `desk`, style `alerts`; `chat`. Not in the engine: multiplayer cursors. You need: pictures of the product (the script takes them), logos, 3D objects.

### Rerun: Open-Source AI Coworkers

[prompt](https://www.eizoki.xyz/v/rerun-open-source-ai-coworkers-7dbae605-ec1e-4c08-9cbc-4ce95cab8f61) · [film](https://x.com/cleeeeeeeeement/status/2119121130095046910) · Claude Fable 5.2 · 0:46 · 0.7 cuts in 10 s

**Idea.** One slow camera glides through a single space, UI to map to laptop to isometric floor, where agents are 3D tiles.  
**Hook.** Huge blurred 'Introducing' slides across, shrinks to centre and sharpens.  
**Look.** Off-white #F6F5F3, violet glows #B9A8FF #6B4EFF, Inter Display, glossy 3D tiles, isometric floor, shallow focus.  
**Beats.** 0-1.6 s Giant blurred 'Introducing' focuses · 1.6-2.2 s Cube logo with light streak rises · 2.2-7.5 s 'open-source alternative to' then three rival icons · 7.5-11.6 s Provider settings panel, focus moves rows · 11.6-13.6 s Model picker, 'or any model you like' · 13.6-17.3 s Map screen with search and pins · 17.3-21.6 s Pull back to laptop floor, tiles pop up · 21.6-26.8 s Sales zone lead cards then email draft · 26.8-30 s 'Imagination is the limit' laptop tile grid · 30-34.3 s Invite menu, 'no extra cost' · 34.3-36.1 s Members dialog, invite typed, Pending row · 36.1-39.1 s 'Get Rerun completely free', search pill · 39.1-41.8 s URL types, cube draws, arrow clicked · 41.8-44.8 s Violet rings ripple from cube · 44.8-45.5 s Cut to black  
**Handoffs.** Continuous camera through one space; screen content shrinks into laptop, camera pushes back into it.  
**Movement.** words 0.25 s apart, 6-8 px drift; cards 2-3 f stagger; rings 1 s, 0.3 s apart; ease-out 0.16,1,0.3,1  
**Sound.** calm track, tile and card pops, key ticks, clicks on Invite and arrow, swell on rings  
**What people remember.** A map screen pulls back into a laptop showing an isometric office floor of labelled 3D agent tiles.  
**Take from it.** URL outro: line builds, search pill rises, URL types, logo outline draws then fills, cursor clicks arrow, concentric rings ripple every 0.3 s for 3 s.  
**In a brief.** `screen` with `click`; `screen` with `scroll`; `[[word]]`; `hub`, `flow`; `desk`, style `alerts`; `wall`; `prompt`; `screen` with `zoom` and `tag`; `spot`; `screen`. Not in the engine: tile popup. You need: pictures of the product (the script takes them), 3D objects, logos.

### Rerun: Your Self-Hosted Coworkers, in Your Pocket

[prompt](https://www.eizoki.xyz/v/rerun-your-self-hosted-coworkers-in-your-pocket-50d0defb-8def-4c13-bc42-b902dc6eb7b6) · [film](https://x.com/rerun_build/status/2120135088977424805) · — · 0:21 · 0.0 cuts in 10 s

**Idea.** Device choreography tells the story: localhost on a laptop, then the phone slides up and connects to it.  
**Hook.** Browser fills frame and 'localhost:3000' types into the address bar.  
**Look.** Off-white #F3F2F0, lavender #B7A8FF, then #06060C stage, violet #6B4EFF; small Inter Display; devices.  
**Beats.** 0-1.3 s 'localhost:3000' types in browser · 1.3-3.1 s Page shrinks into MacBook, 'You host Rerun yourself?' · 3.1-4.4 s iPhone slides up with coworkers list · 4.4-6.4 s 'fits in your pocket' · 6.4-7.7 s Close on list; pendulum knocks tile · 7.7-8.2 s Black circle iris wipes to dark · 8.2-10.8 s Server address types on phone, Connect tapped · 10.8-12.4 s 'on the same network', line links devices · 12.4-14.2 s Chat asks status, agent replies, voice bar · 14.2-15.8 s 'right from your phone' · 15.8-18.1 s App icon and TestFlight icon, 'on TestFlight' · 18.1-20.1 s 'The link is below', arrow, cube draws · 20.1-20.5 s White cube holds, fades  
**Handoffs.** Laptop and phone persist across light and dark; iris grows from phone; robot icon circle opens the CTA.  
**Movement.** cubic-bezier(0.16,1,0.3,1); gentle drift on holds; no frame counts given  
**Sound.** calm track, key ticks, whoosh on phone, Connect tap, rise on iris, chime on cube  
**What people remember.** The browser page shrinks into a laptop, then a phone slides up in front showing the same coworkers.  
**Take from it.** Device pairing: phone slides beside laptop on dark stage, server address types, tap ripples, thin accent line draws laptop to phone (0.5 s), phone shows welcome, headline 'same network' above.  
**In a brief.** `screen`; `screen: phone`, style `spin`; `chat`; `hub`, `flow`; `screen` with `click`; `screen` with `scroll`; `screen` with `click`; `logo` with `cta`; `prompt`, `code`; `fx: blur`. Not in the engine: device slide. You need: pictures of the product (the script takes them), logos, 3D objects.

### RISE V2: MemeFi Redefined

[prompt](https://www.eizoki.xyz/v/rise-v2-memefi-redefined-cdb4011f-9d71-4d6e-84dc-07751ee98018) · [film](https://x.com/risedotrich/status/2120155423135371444) · — · 0:41 · 0.5 cuts in 10 s

**Idea.** Glowing dots and rims of light are the one material that builds numbers, logo, menus and panels in black space.  
**Hook.** Black; '3/' flashes 0.2 s, then '$300M' resolves from glowing white dots into a dot-matrix figure.  
**Look.** Near-black #050507, dot-matrix textures, rim glow #F5B49A #E2607E #8A6BF0, bloom; clean white sans, tiny lines, huge figure.  
**Beats.** 0-1.5 s $300M resolves from blurred glowing dots into dot-matrix number · 1.5-3.1 s Camera pulls back; number shrinks into '$300M traded on RISE V1' · 3.1-7.4 s Camera tracks filter menu; glowing outline glides item to item · 7.4-8.8 s 'Introducing' with small particles orbiting and leaving trails · 8.8-12.1 s Dot multiplies, draws R emblem, then RISE V2 wordmark · 12.1-15 s Tilted browser panel, token card gallery, zoom into purple token · 15-19.3 s Camera sweeps candlestick chart; 'Protected downside', 'Exponential upside' · 19.3-23 s Stock tile carousel Google, Apple, NVIDIA; 'Paired with your favorite stocks' · 23-26.6 s Vertical verb selector rolls: borrow, then leverage · 26.6-28.8 s Glowing rim draws into portfolio panel with value and gain · 28.8-30.5 s Panel dissolves into 'Earn simply by Holding' with tiny pill · 30.5-33.5 s 3D coin rotates between 'A whole new' and 'way to trade' · 33.5-36 s Coin breaks into dots that reform R and wordmark · 36-37.8 s 'LIVE NOW' glows rose-violet · 37.8-41 s rise.rich underlined; pointer clicks; lockup fades to black  
**Handoffs.** Number shrinks into proof line; menu outline persists between items; panel rim becomes portfolio; panel dissolves to type; coin dots become logo.  
**Movement.** Slow ease-in-out camera; crisp ease-outs for UI; '3/' flash 0.2 s.  
**Sound.** original audio or dark premium electronic, shimmer on dot resolves, ticks as outlines move, whooshes on panels, low pulse on coin, click on link  
**What people remember.** A 3D coin bursts into bright dots that reassemble into the handwritten R and RISE V2 wordmark.  
**Take from it.** Particle canvas: sample text/logo pixels as dot targets; scatter, lerp to targets over 0.6 s, hold 1 s, explode (0.3 s), retarget to next glyph. Reuse for hook number and logo.  
**In a brief.** `screen` with `click`; `screen`; `screen`, style `glide` or `laptop`; `chart`; `cards`, style `carousel`; `fx: blur`; `prompt`, `code`; `{one|two|three}`; `[icon:Label]`. Not in the engine: glow outline, 3d coin, logo dots, particle dissolve. You need: pictures of the product (the script takes them), logos, 3D objects.

### RunInfra: Open Models, Built for Agents

[prompt](https://www.eizoki.xyz/v/runinfra-open-models-built-for-agents-938d5674-f520-49c1-aec2-454bc485621a) · [film](https://x.com/Hazene_Edit/status/2119822326552555895) · — · 0:37 · 0.8 cuts in 10 s

**Idea.** One lime highlighter block is every object: highlight, selection frame, wipe, pill, button and logo.  
**Hook.** White canvas; 'You' types with lime newest letters, then a lime block and corner brackets snap around 'Your agent'.  
**Look.** White #FAFAFA, faint grid, lime #7AC70C, charcoal #232323; small grotesk plus mono; lime highlight blocks and corner brackets.  
**Beats.** 0-1.2 s 'Your agent' types; lime block wipes behind; brackets snap on · 1.2-3.2 s Bracket frame becomes editor/chat window; 'Sends the same context.' · 3.2-4.4 s Window shrinks; 'Every turn'; lime pixel wipe enters · 4.4-6.3 s Lime pixel wipe fills frame, collapses into R logo mark · 6.3-7.4 s 'Keep your session warm' with 'warm' highlighted · 7.4-9.7 s Card grows into replica routing diagram with dashed lines · 9.7-11.1 s 'Up to 98% cache hits' with lime block behind · 11.1-13.3 s Model card from pixels; 10x10 grid fills 98 squares · 13.3-15.3 s 'Optimized down to GPU kernel'; code panel types, stat chips · 15.3-17.4 s Pricing table builds row by row; '$0.01 per million token' · 17.4-18.4 s Lime arrow slams into bar; '→ Introducing' types · 18.4-20.3 s 'Coding Plans' becomes code tag, then brackets delete · 20.3-24.6 s Block becomes pill: Claude Code, Codex, opencode, 20+ agents · 24.6-26.3 s Block stretches into 'See plans' button; cursor clicks · 26.3-27.6 s Three pricing cards; middle lifts, cursor clicks · 27.6-29 s Two outlined pills: 'Your agents' linked to 'One connection' · 29-31.6 s Curl panel with model tabs; cursor clicks copy · 31.6-33.4 s Pixel wipe fills frame, shrinks into logo mark · 33.4-37.1 s Logo holds centred on white  
**Handoffs.** Bracket frame expands into window; card grows into diagram; lime block morphs tag to pill to button; pixel wipe to logo.  
**Movement.** cubic-bezier(0.16,1,0.3,1); highlight wipe 4-5 frames; one impact compression on arrow; no fades or blur.  
**Sound.** original audio or crisp electronic, digital ticks on typing and wipes, pixel crumble on dissolve, thump on arrow, clicks on buttons  
**What people remember.** A jagged lime pixel staircase sweeps the frame, then the lime field shrinks into the logo mark.  
**Take from it.** One persistent accent rect: highlight behind word (5 frames), then FLIP-animate its bounds into tag, pill, CTA button. Finale: staircase grid of squares covers screen (0.6 s), collapses to logo size, wordmark appears.  
**In a brief.** `screen` with `click`; `hub`, `flow`; `cards`, style `carousel`; `screen` with `click`; `logo` with `cta`; `[[word]]`; `screen`; `chat`; `wall`; `prompt` with `then`; `count` in %. Not in the engine: pixel wipe. You need: pictures of the product (the script takes them), logos.

### SendShort: Clip, Edit and Publish on Autopilot

[prompt](https://www.eizoki.xyz/v/sendshort-clip-edit-and-publish-on-autopilot-d111efb4-db56-46b1-add3-4fd746f57f32) · [film](https://x.com/isaacedits_/status/2119777033509110012) · — · 0:20 · 4.0 cuts in 10 s

**Idea.** The film walks one video through the pipeline, each click or progress bar triggering the next stage.  
**Hook.** A URL input over yellow bokeh; cursor dot clicks as huge 'COPY & PASTE' stacks in.  
**Look.** White #FAFAF8, lemon #F2EA5A, lime #C8F09A, black bokeh; heavy condensed sans plus italic serif.  
**Beats.** 0-1.85 s URL input swings in; click; huge 'COPY & PASTE' · 1.85-2.6 s Extreme close-up upload button presses in · 2.6-2.85 s Grey circle loader mask fills frame · 2.85-4 s Podcast frame tilts in; 'ANALYZING' and progress bars · 4-4.8 s Grid of 40 clips populates left to right · 4.8-6.2 s Sliding pills; one types 'Clipped ✓'; stutter cuts · 6.2-8.3 s Speaker cutout; yellow auto tags pop; circle wipes · 8.3-9.8 s Timeline with voice, music, caption tracks and playhead · 9.8-12.6 s Phone mockup; 'Built to go viral. Every Time.' · 12.6-13.9 s Thumbnails cluster in 3D; 'Automate clips with AI' · 13.9-15.2 s Publish clicked; button morphs to 'Completed' · 15.2-16.9 s Social toggles flip on in turn, rows highlight · 16.9-20 s Black mask wipe reveals yellow-heart logo, holds  
**Handoffs.** URL input leads to its button; button to loader mask; analysed video to clips; Publish button becomes status pill.  
**Movement.** Snappy ease-in-out with motion blur; small overshoots; stutter cuts 1-2 frames; camera swing 0.3 s.  
**Sound.** original audio or upbeat track, whooshes on slides, clicks, tag pops, glitch hits, toggle clicks, final logo hit  
**What people remember.** A yellow Publish button is clicked and morphs into a dark pill that types 'Completed' over a lime bloom.  
**Take from it.** Button-morph state machine: blur-in button (0.3 s), cursor click, width shrinks to dark pill, types 'Complete' then 'Completed' with check, glow blooms (0.8 s); then toggles flip with 0.3 s stagger.  
**In a brief.** `screen` with `click`; `prompt`; `screen` with `click`; `logo` with `cta`; `screen`, style `glide` or `laptop`; `prompt` with `then`; `count` in %; `wall`; `screen: phone`, style `spin`; `switch`; `screen` with `scroll`. Not in the engine: italic accent. You need: pictures of the product (the script takes them), footage (`clip`), photos (`search:` or own files), logos.

### Shipper: Your AI Team

[prompt](https://www.eizoki.xyz/v/shipper-your-ai-team-4709a7e5-7dc0-4bac-805e-5e521bc71826) · [film](https://x.com/chhddavid/status/2080788252425150535) · Claude Opus 5.5 · 0:50 · 2.6 cuts in 10 s

**Idea.** AI agents are shown as named coworkers who chat, finish work overnight and cost nothing.  
**Hook.** Green gradient; 'Meet your' with a slot picker scrolling Engineer, Copywriter, Designer, Marketing.  
**Look.** White with mint-emerald glow #E9FBF3 #3FD3A0 #1FB884, deep green #0E5A43, red #E5243B counter; clean sans.  
**Beats.** 0-3 s 'Meet your' beside slot picker of roles · 3-4.4 s Prompt box types store request; cursor approaches send · 4.4-5.4 s Push on send; click triggers radial green wipe · 5.4-7.5 s Scrolling research text, giant 'RESEARCH', code braces · 7.5-8.4 s Selection box straightens outlined 'DESIGN' into solid · 8.4-10.1 s App install list; glow lands on 'Your App' · 10.1-13.5 s Agent chat cards stack; Thinking flips to Ready · 13.5-14.4 s Mint diagonal shape wipe · 14.4-17.1 s 'Top 5% talent for every Skill' with slot word · 17.1-22.5 s Avatar ring; red cost counter races to -$694607 · 22.5-24 s Ring collapses into logo with expanding ripples · 24-28 s Desktop app: channel messages, charts; camera pans · 28-30.8 s 'AI Employees work for free'; salary cards float away · 30.8-33.9 s Phone lock screen; dive into overnight agent messages · 33.9-36.6 s Photo dragged into prompt; product page generates · 36.6-41.3 s 'Startups pay millions'; 3D coins fly past · 41.3-43.9 s 'You just got it for free'; giant 'free' · 43.9-45.4 s 'Brilliant team is ready to start' with chat bubble · 45.4-49.9 s Logo, 'What will you build first?', cursor clicks send  
**Handoffs.** Send click wipes to green world; avatar ring becomes logo; phone screen becomes app channel; prompt box returns on end card.  
**Movement.** cubic-bezier(0.16,1,0.3,1); slot step 6 frames; push 1.0-1.3; card stagger 2-3 frames; radial wipe 5, diagonal 6 frames.  
**Sound.** original audio or energetic electronic, hits on cuts, counter ticks, coin sounds, clicks, whoosh on wipes  
**What people remember.** A ring of avatars around a runaway red cost counter collapses into the logo with rippling rings.  
**Take from it.** Cost orbit: 14 avatars pop in ring (overshoot, stagger), slow rotate, red counter tweens to large negative over 4 s, then avatars tween to centre, swap to logo, 3 ripple rings.  
**In a brief.** `screen` with `click`; `[[word]]`; `prompt`; `screen` with `click`; `logo` with `cta`; `cards`, style `carousel`; `screen` with `scroll`; `chat`; `prompt` with `then`; `screen`. You need: pictures of the product (the script takes them), photos (`search:` or own files), logos, 3D objects.

### Slidefy: Startup Marketing on Autopilot

[prompt](https://www.eizoki.xyz/v/slidefy-startup-marketing-on-autopilot-5152c497-1102-4520-96ec-2a8da19ce8c1) · [film](https://x.com/Dusyantkmr/status/2107013486001951009) · Claude Opus 5.5 · 0:36 · 2.8 cuts in 10 s

**Idea.** A clay founder character feels the marketing chaos on screen, then visibly relaxes as the product takes over.  
**Hook.** Dark space with orange planet; 'Most startup founders don't fail because of the product' builds word by word.  
**Look.** Dark #0A0605 with orange planet #FF5A12; cream #F4EFE9 peach glow; accent #FF6A1A; bold geometric sans; grain.  
**Beats.** 0-3.1 s Hook line builds; 'product' lands in orange pill · 3.1-5.4 s Cream wipe; 'nobody knows it exists'; worried mascot, cards · 5.4-6.4 s 'Marketing' then 2-3 frame meme stab montage · 6.4-7 s 'Marketing is HARD.' holds · 7-11.6 s Icons and question chips orbit stressed mascot · 11.6-13.5 s Orange sphere squashes into Slidefy icon · 13.5-16 s 'Now you don't have to struggle'; mascot smiles · 16-19.1 s URL typed, Analyze clicked; four check chips · 19.1-23 s Idea cards flip to hooks; carousel fan springs open · 23-26.4 s App icons pop into centred row with labels · 26.4-28 s Autopilot toggle on; posts swap; week checks fill · 28-32.2 s Phone on planet; follower counter to 12,480; line chart · 32.2-33 s 'Without spending hours'; chip 3h20m becomes 5 min · 33-35.6 s Spark becomes icon, wordmark, tagline, Start free pill  
**Handoffs.** Mascot persists across cream beats; black circle from his face leads to sphere; sphere becomes icon; final spark becomes icon.  
**Movement.** Word: 6 px blur, 8 px rise, 5 frames, 0.3 s/word; back.out 1.6; stagger 2-5 frames; cubic-bezier(0.16,1,0.3,1).  
**Sound.** original audio or upbeat track, pops on icons and chips, click on Analyze, whoosh on world change, hit on meme stab, counter ticks  
**What people remember.** A fan of twelve colourful carousel thumbnails springs open from the centre in an arc.  
**Take from it.** URL-to-result: type URL (0.8 s), cursor clicks Analyze, mock site card drops with push-in, pull back while four green-check chips pop around it, 3-frame stagger.  
**In a brief.** `picture` with a list; `cards`, style `carousel`; `hub`; `screen` with `click`; `prompt`; `screen` with `click`; `logo` with `cta`; `switch`; `screen: phone`, style `spin`; `chart`. You need: a drawn figure (`cast`), logos, footage (`clip`), pictures of the product (the script takes them).

### Solana Cashtags: Tap It, Trade on fomo

[prompt](https://www.eizoki.xyz/v/solana-cashtags-tap-it-trade-on-fomo-4d376dc5-5bf7-4e11-8493-ab6fcde89c3d) · [film](https://x.com/solana/status/2120158301422055630) · — · 0:29 · 1.4 cuts in 10 s

**Idea.** Token cashtags are a physical object: they stream as a ribbon, form a sphere, open a chart and get traded.  
**Hook.** Black with purple glow; 'Introducing Solana' assembles, camera pushes and words split to corners.  
**Look.** White #FAFAFA and black #050508, purple gradient #5B2BE0 #9C7CF5 #E9E0FF, pixel grid; Inter; white token pills.  
**Beats.** 0-2.9 s 'Introducing Solana Cashtags on X' assembles; hard push · 2.9-3.5 s Purple wash rises and fades to white · 3.5-6.2 s Particle Solana emblem; token pill ribbon scrolls · 6.2-7.4 s Pills orbit $SOL and gather into sphere · 7.4-8.4 s 'Trade on [sphere] fomo'; bloom inside sphere · 8.4-9.8 s Orb expands to violet field; 'Now powered by Solana' · 9.8-11.3 s Mosaic of dark X posts; push toward one · 11.3-12.6 s 'the ticker is $SOL' posts; push into cashtag · 12.6-14 s Cashtag becomes token price panel with chart · 14-16.8 s 'Tap it'; iPhone rotates full turn into fomo app · 16.8-18.6 s 'Trade it'; keypad enters $1, $10, $100 · 18.6-19.3 s Close-up 'Slide to buy' knob slides · 19.3-21.1 s Phone with result among floating fomo marks · 21.1-23.8 s Cashtag ribbon sweeps through phone's middle · 23.8-25.2 s 'Cashtags on X' fades in on black · 25.2-26.1 s 'Powered by Solana'; glow rises · 26.1-28.6 s 'Trade on fomo' on pale lavender · 28.6-29.1 s Fade to black  
**Handoffs.** Ribbon pills become orbit then sphere then orb; post cashtag becomes panel; panel sits on phone which persists.  
**Movement.** cubic-bezier(0.16,1,0.3,1); slow ease-in-out phone rotation; subtle motion blur.  
**Sound.** original audio or confident electronic, particle shimmer, ribbon ticks, whoosh on rotation, key taps, swipe, end resolve  
**What people remember.** The camera dives into a blue $SOL cashtag in a post and it becomes a live price panel.  
**Take from it.** Dive into word: highlight a token in a post, scale scene around that word 1 to 30x in 0.6 s, cross-swap to the product panel growing from same point, chart draws.  
**In a brief.** `screen: phone`, style `spin`; `screen`, style `glide` or `laptop`; `chart`; `wall`; `hub`; `fx: blur`; `prompt`, `code`; `[icon:Label]`; `count`. Not in the engine: pill ribbon, keypad entry, slide control. You need: logos, pictures of the product (the script takes them), photos (`search:` or own files), 3D objects.

### Stop Hiring Developers: Start Building Now

[prompt](https://www.eizoki.xyz/v/stop-hiring-developers-start-building-now-7d758ecb-6f2c-49fa-b852-2531372d0a49) · [film](https://x.com/LordyVisuals/status/2119869799941439504) · — · 0:12 · 5.8 cuts in 10 s

**Idea.** Stop-motion zine collage makes an AI builder feel handmade, with a halftone wave turning prompt into product.  
**Hook.** Paper; 'Stop' appears while orange scribbled 'Hiri Hiri' fragments jitter as 'Hiring' is drawn badly.  
**Look.** Warm paper #F2EFE9 grain, black grotesk, orange #E88A2A, lime #C8F03A, green; halftone cut-outs, jitter on twos.  
**Beats.** 0-1.4 s 'Stop Hiring' builds with jittering orange scribbles · 1.4-2 s Collage tiles burst in five-cut stutter · 2-3.3 s Prompt box types running app request; send · 3.3-4.8 s Halftone dot wave sweeps frame; route line · 4.8-6.2 s Generated landing page resolves; chat panel appears · 6.2-7.8 s Suggestion chips; cursor picks Goal journeys · 7.8-8.5 s Night runner photo with Goal Journey card · 8.5-10.6 s Collage rearranges per new prompt pill · 10.6-12 s 'Start Building Now' jitters on twos, holds  
**Handoffs.** Orange arrow survives the collage exit; dot sweep carries prompt to page; page shrinks to admit chat; prompt pill anchors collages.  
**Movement.** Jitter on twos; tiles jump in steps; only typing and dot sweep smooth; sweep about 1.5 s.  
**Sound.** original audio or punchy beat, paper rustle and stamps, scribble scratch, typing ticks, whoosh on dots, chip clicks  
**What people remember.** A flowing wave of large halftone dots swallows the prompt box and resolves into the generated landing page.  
**Take from it.** Halftone transition: canvas dot grid, radius driven by a moving wave front left to right, colour bands orange-violet-lime (1.5 s); swap scene underneath, shrink dots to grey, reveal.  
**In a brief.** `screen` with `click`; `prompt`; `split`; `wall`; `chat`; `screen` with `zoom` and `tag`; `spot`; `prompt`, `code`; `{one|two|three}`, `roll`; `mosaic`. Not in the engine: jitter scribble. You need: photos (`search:` or own files), pictures of the product (the script takes them).

### Veeza AI: Visa Applications on Autopilot

[prompt](https://www.eizoki.xyz/v/veeza-ai-visa-applications-on-autopilot-a4b012df-e8a1-4861-95b8-817e83f731c8) · [film](https://x.com/mokshLNQ/status/2119852342665531438) · — · 0:18 · 2.2 cuts in 10 s

**Idea.** Every step is performed by a visible cursor, so the visa process looks as easy as pointing.  
**Hook.** Alpine valley with a floating macOS dock; cursor glides, dock magnifies, clicks the mascot icon.  
**Look.** Photo landscapes, white canvas, blue gradient #1030C8-#3A6BFF, primary #2D5BFF; Inter small dark; soft focus.  
**Beats.** 0-2.3 s Tilt to Alps; dock magnifies; cursor clicks Veeza · 2.3-4.6 s Destination cards float in 3D; hand lifts Croatia · 4.6-6 s Card dropped onto 'Where are you going?' row · 6-6.4 s Blue gradient wipe rises · 6.4-12.5 s Veeza cursor fills visa form fields from passport · 12.5-13.8 s 'book your [date card] appointment'; cursor clicks · 13.8-15 s Spinner becomes check; appointment booked, progress bar · 15-18 s Mascot head flies in; 'Veeza AI' types  
**Handoffs.** Dragged card becomes list thumbnail; branded cursor carries form and date beats; mascot icon becomes logo.  
**Movement.** cubic-bezier(0.16,1,0.3,1); pause before clicks; overshoot only on icon bounce and logo; fields about 1 s apart.  
**Sound.** original audio or light upbeat track, dock click, grab and drop, key ticks, button clicks, success chime  
**What people remember.** A grab hand lifts a watercolour destination card and drops it into a list row, shrinking to its thumbnail.  
**Take from it.** Autofill cursor: named cursor moves field to field every 1 s, value types, field flashes blue; source panel values appear first; ends clicking the confirm button.  
**In a brief.** `screen` with `click`; `[[word]]`; `cards`, style `carousel`; `split`; `screen` with `click`; `logo` with `cta`; `prompt` with `then`; `count` in %; `desk`, style `alerts`; `prompt`, `code`; `[icon:Label]`. Not in the engine: dock magnify. You need: photos (`search:` or own files), a drawn figure (`cast`), logos, pictures of the product (the script takes them).

### Weespy V2: Competitor Intel in One Extension

[prompt](https://www.eizoki.xyz/v/weespy-v2-competitor-intel-in-one-extension-dfb9a1c9-6e05-44eb-9d26-e1d56773ff04) · [film](https://x.com/mathiaschpl/status/2119878412181676283) · Claude Fable 5.2 · 0:37 · 0.3 cuts in 10 s

**Idea.** Open with a competitor's revenue to sting, then show one extension click revealing their whole strategy.  
**Hook.** Hills backdrop; 'Your competitor makes' types and a huge serif counter spins to '$300K MRR'.  
**Look.** Halftone rolling hills #B9C940 #6E8B2E #7A5BA8, near-white #F3F3F6, red #E8222F; white sans, huge italic serif.  
**Beats.** 0-2.9 s Huge rolling counter lands on $300K MRR · 2.9-5.1 s 'Still wondering how [screenshot pill] does it?' · 5.1-7.9 s Huge search bar types query; Search clicked · 7.9-9.4 s Blurred cards cascade; 'zero answers' · 9.4-12 s 'What if it all fit'; icon slot lands Weespy · 12-13.5 s Red icon drifts down, eyes blink · 13.5-15.1 s Pill stretches from icon; 'Weespy' and V2 badge · 15.1-16.6 s 'You visit your competitor's site' browser · 16.6-17.8 s Toolbar close-up; click; side panel slides in · 17.8-19.8 s Pull back; 'Weespy tells you all about' · 19.8-22.2 s Website visits card; counter and area chart · 22.2-24.1 s 3D globe geography card with callout · 24.1-25.9 s Traffic sources donut; AI row highlights · 25.9-27.7 s Three social cards fan out with callout · 27.7-29.5 s Meta Ads analytics card with bars · 29.5-31.6 s Data chips connect to central logo pill · 31.6-32.5 s Chips collapse into pill; fly up; wash · 32.5-34.4 s 'Their whole strategy. In plain sight.' · 34.4-36.5 s Logo pill, Add to Chrome clicked, fills red  
**Handoffs.** Icon slot lands on logo; icon becomes pill; side panel spawns data cards; chips collapse into pill; pill returns on end card.  
**Movement.** cubic-bezier(0.16,1,0.3,1); soft spring; card stagger 1-2 frames; social fan 2; card zoom 6 frames; slot 0.3 s/stop.  
**Sound.** original audio or modern upbeat, key ticks, click and red pulse, soft pops, counter ticks, final click  
**What people remember.** A red extension icon with blinking eyes is slung out into a logo pill amid bursting halftone dots.  
**Take from it.** Icon slot: white pill; vertical stack of app icons scrolls with blur, stops 0.3 s on each, lands on your logo; pill stretches and types product name, badge pops.  
**In a brief.** `screen` with `click`; `prompt`; `cards`, style `carousel`; `picture` with a list; `chart`; `screen` with `zoom` and `tag`; `spot`; `split`; `screen`; `hub`, `flow`. Not in the engine: spinning globe. You need: photos (`search:` or own files), logos, pictures of the product (the script takes them), 3D objects.

### Weespy: Your Competitors' Distribution, Decoded

[prompt](https://www.eizoki.xyz/v/weespy-your-competitors-distribution-decoded-6aae5db6-42ce-423a-a0f0-a81e6e975b50) · [film](https://x.com/Gregoirechp/status/2119879667457073355) · Claude Fable 5.2 · 0:40 · 0.2 cuts in 10 s

**Idea.** Turn competitor envy into a calm tour where each hidden metric pops out as its own card.  
**Hook.** Sky; a huge white slot counter rolls to $100,412 over a rising red line.  
**Look.** Blue sky #5E93B0-#9CC2D4 with hilltop chairs, off-white #F1F0EE, red #E8222F; small clean sans, mono timestamps.  
**Beats.** 0-1.4 s Slot counter scrambles; red chart rises; pull back · 1.4-3.4 s Number lands in pill in sentence; hill with chairs · 3.4-4.9 s 'And you're still googling how…' with corner dots · 4.9-6.9 s 'Twelve tabs later…'; windows scatter outward · 6.9-9 s Tabs collapse; huge search pill types question · 9-11.4 s 'It's a mess. What if one extension?' · 11.4-13 s Icon pill on halftone clouds; morphs to browser · 13-14.5 s 'You visit a competitor's site' · 14.5-15.6 s Toolbar close-up; cursor clicks red icon · 15.6-17.3 s Side panel slides out; 'tells you everything' · 17.3-19 s Traffic card with line chart and callout · 19-20.6 s Tech stack card builds; Stripe callout · 20.6-22.3 s X top tweet card with views callout · 22.3-24.1 s LinkedIn and Reddit cards with thread callout · 24.1-27 s 'All their organic traffic'; three counting chips · 27-29.9 s Meta Ads card, 34 ads callout · 29.9-32.7 s Ad Library window; camera glides creatives · 32.7-35.2 s SEO domain rating ring fills to 64 · 35.2-36.8 s Sky sharpens; 'distribution is no longer a secret' · 36.8-38.6 s Add to Chrome clicked, becomes Added · 38.6-40.2 s Icon flies up and scales into app icon  
**Handoffs.** Counter into sentence pill; tabs collapse into search pill; pill shrinks and becomes browser; panel spawns cards; sky returns.  
**Movement.** cubic-bezier(0.16,1,0.3,1); gentle spring; tab stagger 1-2 frames; callout 6-10 frames after card; one idea per 1.5-2 s.  
**Sound.** original audio or relaxed airy track, soft pops, key ticks, counter ticks, clicks  
**What people remember.** A giant ticking revenue number shrinks into a pill inside 'Your competitor just hit $100,412 in MRR'.  
**Take from it.** Feature loop (1.7 s each): headline with inline chip builds blur-to-sharp, card zooms from previous card, chart/ring/counter animates, red-dot callout pops 8 frames later, blur wash on.  
**In a brief.** `screen` with `click`; `prompt`; `screen`; `split`; `cards`, style `carousel`; `chart`; `screen` with `zoom` and `tag`; `spot`; `prompt` with `then`; `count` in %; `wall`. You need: photos (`search:` or own files), logos, pictures of the product (the script takes them).

### X Clipping: Clip It. Share It.

[prompt](https://www.eizoki.xyz/v/x-clipping-clip-it-share-it-4fa34fb4-a9c0-4391-aa3c-54a3ba5c34c0) · [film](https://x.com/XCreators/status/2119892170224074832) · — · 0:29 · 1.7 cuts in 10 s

**Idea.** Two-word command cards (Clip it, Share it) alternate with the exact control that performs them.  
**Hook.** Grey canvas with crosshair hairlines; 'Introducing' fades from light grey to black.  
**Look.** Flat grey #EFEFEF, 1 px black hairlines, black neo-grotesk, dark-mode iPhone, single accent blue #1D9BF0.  
**Beats.** 0-1 s 'Introducing' fades to black; crosshairs retract · 1-2.6 s 'Clipping' in rounded outline; rings roll outward · 2.6-4.6 s iPhone rises; feed scrolls; push to podcast · 4.6-6.6 s Podcast post plays; touch indicator taps video · 6.6-8.1 s 'Clip it.' inside rotating nested diamonds · 8.1-9.2 s Share menu; tap 'Clip Video' · 9.2-13.3 s Trim handles dragged; duration counts 57.9s to 8.4s · 13.3-14.4 s Clip Video screen with Next; phone slides down · 14.4-15.7 s 'Share it.' with radiating hairline rays · 15.7-18.1 s Compose screen; text types; tap Post · 18.1-20 s New post in feed with clip credit · 20-24.1 s Drag along timeline; blue Clip tag follows · 24.1-26.4 s 'Now live on iOS and Android' · 26.4-29.4 s X logo shrinks slightly and holds  
**Handoffs.** Hairlines retract into the phone rising; same phone and clip return across compose, feed and timeline.  
**Movement.** cubic-bezier(0.16,1,0.3,1); push 1.0-1.7 and 1.0-1.6 over 1 s; no bounce or glow.  
**Sound.** original audio or minimal electronic, ticks on taps and drags, swoosh on phone, chime on Post, logo resolve  
**What people remember.** The video scrubber expands into a filmstrip trim bar and the duration counts down as the handle drags.  
**Take from it.** Alternate: 1.3 s verb card (word plus animated SVG hairline geometry), hard cut, phone close-up with grey touch dot doing that verb, camera zoomed 1.6x on the control.  
**In a brief.** `screen: phone`, style `spin`; `screen` with `scroll`; `screen` with `click`; `[[word]]`; `split`; `screen` with `click`; `logo` with `cta`; `fx: blur`; `prompt`, `code`; `count`. Not in the engine: line geometry, trim bar. You need: pictures of the product (the script takes them), footage (`clip`), logos.

### Your Imagination, Finally in Action

[prompt](https://www.eizoki.xyz/v/your-imagination-finally-in-action-eaf8c360-4be2-48da-b8cb-714c86040bae) · [film](https://x.com/Shajareditx/status/2120109190467170314) · — · 0:18 · 4.9 cuts in 10 s

**Idea.** Soft words voice the builder's frustration until one Skip click leaps straight to finished websites.  
**Hook.** Violet-washed white; 'You have an' resolves from blur, then a giant cropped 'Idea' slides across.  
**Look.** Soft white with violet glow #B04FE0-#E6C7F7; small Inter dark grey, one giant deep-purple word; glossy 3D props.  
**Beats.** 0-0.6 s 'You have an' resolves from blur · 0.6-1.1 s Giant blurred 'Idea' slides across · 1.1-1.9 s 'Now What?' in arrow box; code snippets float · 1.9-3.8 s Devices drop in; 'Developers a Designers' · 3.8-5.1 s 'Endless tools' inside rotating app icon ring · 5.1-5.8 s '{suddenly}' as braces snap in · 5.8-7.9 s Portfolio card web pans; 'building feels harder' · 7.9-9.2 s 'But what if you could Skip'; cursor clicks · 9.2-10.5 s Pill expands into prompt box; types; send · 10.5-14 s Dot burst; five generated sites, hard cuts · 14-15.4 s Floating mockups; 'Refine it Launch it' · 15.4-18.4 s 'Your imagination finally in action' with corner dots  
**Handoffs.** Pill becomes prompt box; send explodes into dots revealing sites; site mockups float into outro.  
**Movement.** cubic-bezier(0.16,1,0.3,1), no bounce; montage cuts 0.5-0.7 s; blur reveal with slight scale-down.  
**Sound.** original audio or uplifting electronic, whoosh on Idea, typing ticks, click and ripple, dot burst, montage hits  
**What people remember.** A 'Skip' click expands the pill into a prompt, which explodes into pink dots revealing generated sites.  
**Take from it.** Skip bridge: pill types 'But what if you could', Skip chip pops, cursor click and ripple, pill FLIPs into prompt, types, send, particle burst, 5 results at 0.6 s each.  
**In a brief.** `screen` with `click`; `prompt`; `screen` with `click`; `logo` with `cta`; `hub`; `hub`, `flow`; `cards`, style `carousel`; `screen`; `fx: blur`; `style: giant`. Not in the engine: dot burst. You need: 3D objects, logos, pictures of the product (the script takes them), photos (`search:` or own files).

## UI Motion (14)

### Cross AI: Craving to Checkout

[prompt](https://www.eizoki.xyz/v/cross-ai-craving-to-checkout-8beac872-4100-4912-a27f-69ade5d20a66) · [film](https://x.com/0xCrosss/status/2103841408977150450) · After Effects, Claude Opus 5.5, Higgsfield · 0:16 · 1.9 cuts in 10 s

**Idea.** Go from a vague craving to an order, alternating blurred speed with calm UI and quiet type.  
**Hook.** A tilted search bar with rainbow glow rushes in mid-motion, already typing.  
**Look.** White #FCFCFC, rainbow edge glow #F05BD0 #B8F26A #F59A4A, lime #C8FF6A, dark food cards; geometric sans.  
**Beats.** 0-0.55 s 3D search bar swings in, settles flat · 0.55-2 s Craving query types in phone · 2-3.3 s Giant typed words scroll, tilt away · 3.3-6.1 s Finding card; bowl with bouncing lime dots · 6.1-7.3 s Lime panel; food cards stream past · 7.3-8.1 s One Fire Noodles card floats, bubble · 8.1-9.95 s Chat column scrolls; hand taps Order now · 9.95-11.4 s 'You were craving noodles' word by word · 11.4-13.6 s 'Now it's on the way' words drift together · 13.6-16.1 s 'Cross AI' resolves  
**Handoffs.** Query becomes giant type; card stream slows and one card stays, then sits inside chat.  
**Movement.** cubic-bezier(0.16,1,0.3,1); overshoot 2-3 deg; wipe 4-6 frames; word offset 3-4 frames; press 0.92 3 frames.  
**Sound.** key ticks, swing whoosh, text exit whoosh, dot pops, order click, sign-off chime  
**What people remember.** The typed query explodes into huge letters with a blue bar caret that the camera rides.  
**Take from it.** Kinetic typing: after typing in UI, cut to same words at 20% frame height, translate left so newest letter stays at right, gradient caret bar trailing, then rotate 20deg away with motion blur.  
**In a brief.** `prompt`; `screen: phone`, style `spin`; `prompt` with `then`; `chat`; `cards`, style `carousel`; `screen` with `click`; `screen` with `scroll`; `screen`, style `glide` or `laptop`; `prompt`, `code`. You need: photos (`search:` or own files), logos.

### Family: Your Crypto, Your Way

[prompt](https://www.eizoki.xyz/v/family-your-crypto-your-way-14a7c312-f5c5-4fb6-a4de-4b8a8c9c7fd7) · [film](https://x.com/hukamdesign/status/2119777143316255219) · — · 0:47 · 3.2 cuts in 10 s

**Idea.** Make crypto feel toy-like: bouncy props and serif lines, one pastel world per feature.  
**Hook.** Rippling wavy bands zoom through to off-white; props pop in with squash and serif words build.  
**Look.** Pastel world per section: #F6F4F2 #4DA6F5 #6A55C8 #FBE3C6; serif key words, soft 3D props and mascots.  
**Beats.** 0-0.7 s Wavy bands ripple, zoom through · 0.7-2.7 s 'Getting into crypto just got easier'; mascot bumps text · 2.7-4.6 s 'Sign up your way'; props drop and squash · 4.6-7.6 s Phone rises; email types, Continue · 7.6-10.5 s Verify; code types into phone · 10.5-13.5 s Pill rows 'Forget your secret phrase'; ball bounces · 13.5-16.4 s 'One self custody account'; wallets burst in · 16.4-21.8 s Browser window rises; wallet rows pop · 21.8-27.3 s Coin rolls; send 400 USDC · 27.3-28.8 s Progress ring becomes check; flower transition · 28.8-32.5 s NFT card flips; stepper ticks · 32.5-37.7 s Sign in with Family; connect and approve · 37.7-41.5 s 'One seamless experience'; mascot bounces across · 41.5-42.8 s Transaction, security code, confirmed · 42.8-44.4 s 'Your crypto, your control' · 44.4-47.3 s Dots gather into mark; name types  
**Handoffs.** Playful wipes (bands, growing bubble, badge pop, sliding pills) switch colour worlds; coin rolls through send scene.  
**Movement.** back.out about 1.6 props; cubic-bezier(0.16,1,0.3,1) UI; flow steps about 0.5 s.  
**Sound.** bouncy track, boings and pops, button clicks, coin roll, success chime, stepper ticks, section whoosh  
**What people remember.** Words part to let 'self custody' slide in, while a ball bounces across pills reading 'Forget your secret phrase'.  
**Take from it.** Parting words: serif line builds word by word, halves slide apart 0.4 s and new words drop into the gap, while 4-6 props pop around with squash and idle bob.  
**In a brief.** `screen: phone`, style `spin`; `screen`; `screen` with `click`; `prompt` with `then`; `count` in %; `screen` with `scroll`; `split`; `desk`, style `alerts`; `fx: blur`; `prompt`, `code`. Not in the engine: floating props, swipe approve. You need: a drawn figure (`cast`), pictures of the product (the script takes them), logos.

### Figma: Capture to Design (Sound Redesign)

[prompt](https://www.eizoki.xyz/v/figma-capture-to-design-sound-redesign-889479fb-15e5-4f29-b6aa-48f7e68d8960) · [film](https://x.com/tvnxty/status/2118325031977574862) · Figma, Sound design · 0:31 · 5.8 cuts in 10 s

**Idea.** Every frame follows the cursor: punch in on what it will touch, pull back on the result.  
**Hook.** Website window floating on grass settles in while a big black cursor explores it.  
**Look.** Green grass #3E7A5A, Figma grey #F0F0F0, black outro; real macOS Chrome UI, large black cursor, #0D99FF.  
**Beats.** 0-3.1 s Browser on grass; cursor explores site · 3.1-4.5 s Closer framing; page scrolls to cards · 4.5-7.6 s Extreme close-up chrome; pan to extension; click · 7.6-9.5 s Capture toolbar drops; click Capture code · 9.5-12.5 s Stutter cuts; capturing spinner; pull back · 12.5-13.8 s Window slides out, Figma canvas slides in · 13.8-17 s Frame placeholder resolves into captured page · 17-20.8 s Extract designs menu; pick Select element · 20.8-23.6 s Select card; it lifts out as component · 23.6-27.8 s Edit component title; hold · 27.8-30.3 s Flat colour shapes pop and swap · 30.3-31.2 s Shapes collapse into Figma logo  
**Handoffs.** Cursor continuity links shots; browser slides out as canvas slides in; shapes collapse into logo.  
**Movement.** cubic-bezier(0.16,1,0.3,1); UI 5-8 frames; press 0.9 3 frames; stutter 3-4 frames; slide 12 frames; pan 1 s.  
**Sound.** detailed UI sounds per click, hover, menu open, capture, import, shape steps  
**What people remember.** A card is clicked on the captured page and pops out beside it as an editable component.  
**Take from it.** Cursor-led camera: script targets; hard cut to 1.3-3x on next target, cursor decelerates, pauses, clicks (scale 0.9, 3 frames) with sound, then pull back to show result.  
**In a brief.** `screen` with `click`; `screen`; `screen` with `scroll`; `[[word]]`; `split`; `prompt` with `then`; `count` in %; `screen` with `zoom` and `tag`; `spot`; `push`; `recap`, then `logo`. Not in the engine: dropdown menu, stutter cuts. You need: pictures of the product (the script takes them), logos.

### Framebox: Opening Sequences Showreel

[prompt](https://www.eizoki.xyz/v/framebox-opening-sequences-showreel-e74627b0-7f66-42f3-9663-94627ca0e1a7) · [film](https://x.com/frameboxco/status/2120240760041902298) · — · 0:15 · 5.3 cuts in 10 s

**Idea.** Five equal 3-second openings, each a complete visual identity, hard cut together so contrast itself is the show.  
**Hook.** Extreme close-up of glossy black ribbons sliding over a grid as red then amber light sweeps.  
**Look.** Five looks: black ribbons red-amber; peach-blue blur serif; black map chart; icy grey #35B3A0 #A0182C; mint #6FE3B8 cards.  
**Beats.** 0-3 s Black 3D ribbons slide over grid, red-amber light sweeps emblem · 3-6 s Peach gradient, serif builds, calendar tiles slide Thursday to Monday · 6-9 s World map, 'New listing', push into live line chart · 9-12 s 'Introducing' on pale grey, candlesticks rise, lateral move · 12-15 s Emblem becomes card, cards cascade, notification slides in  
**Handoffs.** Nothing survives the section cuts; inside sections emblem becomes card, card becomes cascade.  
**Movement.** Exactly 3 s per block; ribbons rotate about 10 degrees; no curves given  
**Sound.** glossy drone, calendar chimes, chart data ticks, clean tone on Introducing, card whoosh, notification ping  
**What people remember.** A small emblem turns into a mint payment card that multiplies into a diagonal cascade under a notification.  
**Take from it.** Date carousel: headline builds word by word over blurred gradient while glass date tiles slide left; the centred tile always scales up; headline swaps 'Your post went live' to 'Now it's Monday' as tiles land.  
**In a brief.** `screen`, style `glide` or `laptop`; `cards`, style `carousel`; `desk`, style `alerts`; `chart`; `{one|two|three}`, `roll`; `flash`; `zoom`, `dive`. Not in the engine: carousel slide. You need: 3D objects, logos.

### From Prompt to Marketing Dashboard

[prompt](https://www.eizoki.xyz/v/from-prompt-to-marketing-dashboard-bd816361-18f0-4831-ae81-e0bfc0fa164a) · [film](https://x.com/acevisuals0/status/2120154509397635168) · — · 0:10 · 6.1 cuts in 10 s

**Idea.** One prompt typed in extreme close-up pays off as a finished dashboard after a single click and flare.  
**Hook.** Frosted glass prompt panel floating in blue sky; large black cursor enters from left.  
**Look.** Blue sky #4C9DE8 to #9CCBF2, frosted glass, yellow #F7D23A button, warm skeleton glows; grey Inter.  
**Beats.** 0-0.8 s Glass prompt panel in sky, cursor enters · 0.8-2.3 s Push in close, prompt types, camera tracks caret · 2.3-4 s Pull back, sentence finishes on two lines · 4-5.8 s Camera to Build button, cursor clicks, button pulses · 5.8-6 s Warm orange-pink flare washes frame · 6-7.6 s Glowing skeleton cards resolve into dashboard content · 7.6-9.2 s Polished hero dashboard with charts, slow drift · 9.2-9.9 s Pull back to full workspace with builder chat  
**Handoffs.** Click triggers flare; skeleton layout positions become the real cards; final pull back keeps the preview.  
**Movement.** cubic-bezier(0.16,1,0.3,1); press scale 0.95 for 3 frames with spring; flare 5 frames  
**Sound.** optimistic bed, typing ticks, whoosh per camera push, click on Build it, warm swell on flare, pops as cards resolve  
**What people remember.** Glowing orange-pink skeleton blobs sharpen into a finished dashboard.  
**Take from it.** Type-and-reframe: push into prompt panel top-left, type per character while camera follows caret, pull back mid-sentence, track to button, click (0.95, 3 frames), 5-frame flare, hard cut to skeletons resolving over 1 s.  
**In a brief.** `prompt`; `screen` with `click`; `screen` with `click`; `logo` with `cta`; `chart`; `screen`; `prompt`, `code`; `flash`; `zoom`, `dive`. Not in the engine: skeleton resolve. You need: pictures of the product (the script takes them), photos (`search:` or own files).

### Gemini: Think It. Prompt It.

[prompt](https://www.eizoki.xyz/v/gemini-think-it-prompt-it-da80919b-f491-4d45-a3d6-29c10a005e5e) · [film](https://x.com/Alf_Motion/status/2121307432580513893) · — · 0:12 · 1.7 cuts in 10 s

**Idea.** Light itself draws the prompt bar, and one click collapses the interface into the brand sparkle that wipes into the answer.  
**Hook.** Black; 'Where should we start?' assembles word by word, each word violet turning white.  
**Look.** Near-black #030308, violet glow #2A1A7A, send #5B4BFF; small white Google Sans; luminous rims.  
**Beats.** 0-1.1 s 'Where should we start?' builds word by word · 1.1-2.2 s Light streak draws prompt bar, controls fade in · 2.2-3.7 s Trip prompt types, rim highlight circles, cursor rises · 3.7-4.9 s Push in, cursor clicks send, rim flashes · 4.9-5.7 s UI collapses into large Gemini sparkle, shrinks · 5.7-6 s Sparkle stretches into violet diagonal wipe · 6-7 s Response card with itinerary, push then clear · 7-9 s 'Think it' then 'Prompt it' · 9-10.1 s Gradient sparkle pulses and shrinks left · 10.1-11.7 s Spaced letters slide together into wordmark  
**Handoffs.** Streak becomes bar; bar becomes sparkle; sparkle becomes wipe; sparkle returns beside the wordmark.  
**Movement.** cubic-bezier(0.16,1,0.3,1); rim light one lap per 1.5 s  
**Sound.** airy track, shimmer as bar draws, key ticks, click on send, whoosh on sparkle and wipe, resolve on wordmark  
**What people remember.** The clicked interface collapses into a sparkle that stretches into a violet wipe revealing the answer.  
**Take from it.** Click-collapse-wipe: cursor clicks send, flash; UI scales into brand glyph (0.8 s), glyph shrinks, stretches horizontally into diagonal colour bar sweeping 0.3 s, revealing result card.  
**In a brief.** `prompt`; `screen` with `click`; `screen` with `click`; `logo` with `cta`; `split`; `fx: blur`; `*word*`; `prompt`, `code`; `recap`, then `logo`; `flood`, `iris`. Not in the engine: rim light, tracking close. You need: logos.

### Goose: Your AI Coworker Across Apps

[prompt](https://www.eizoki.xyz/v/goose-your-ai-coworker-across-apps-2625fd14-b632-4538-8c3e-5c76fb541f83) · [film](https://x.com/BenkZ_edits/status/2120429350550212888) · After Effects · 0:18 · 0.0 cuts in 10 s

**Idea.** One white canvas where each object transforms into the next app, led by a single pointer.  
**Hook.** Grey 'Meet' and 'Goose' far apart turn black; a fan of cards grows between them.  
**Look.** White #FAFAFA, large negative space, tiny black Inter, illustrated rounded cards, blue Compose, soft shadows.  
**Beats.** 0-0.8 s 'Meet Goose' fades in wide apart · 0.8-1.4 s Card fan grows between words, pushing them out · 1.4-3.4 s Push in, split sentence builds both sides of cards · 3.4-4.2 s Cards collapse to dock, pointer clicks Slack · 4.2-6 s Slack icon expands to composer, message types · 6-7.2 s Pull back to full workspace, which shrinks · 7.2-10.2 s Dock again, pointer magnifies communication apps · 10.2-13.9 s iPhone slides up, message bubbles, input types · 13.9-14.4 s Phone leaves; blue Compose button appears · 14.4-15.7 s Click Compose, sky panel and window slide in · 15.7-17.8 s Email fills in, pointer nears Send  
**Handoffs.** Cards to dock, icon to composer, composer inside workspace, workspace back to dock; pointer survives everything.  
**Movement.** cubic-bezier(0.16,1,0.3,1) with small overshoots on springy elements  
**Sound.** friendly track, pointer clicks, typing ticks, message pops, whoosh as phone leaves, swoosh on sky panel  
**What people remember.** A fan of mascot cards collapses into a macOS dock whose icon opens into the app.  
**Take from it.** Dock hub: icons magnify as pointer glides; click expands icon into app window (0.4 s); finish action, shrink window back into dock; repeat for next app.  
**In a brief.** `picture` with a list; `screen` with `click`; `split`; `screen: phone`, style `spin`; `chat`; `screen`; `screen` with `click`; `logo` with `cta`; `prompt`, `code`; `{one|two|three}`, `roll`. Not in the engine: dock magnify, split words. You need: pictures of the product (the script takes them), a drawn figure (`cast`), logos.

### Instagram: From File to Reel

[prompt](https://www.eizoki.xyz/v/instagram-from-file-to-reel-3b282ad1-5499-4a56-b4e4-83a78d96ee88) · [film](https://x.com/DeyanVFX/status/2121494293240246483) · — · 0:07 · 0.0 cuts in 10 s

**Idea.** Every element transforms into the next, so posting a file reads as one unbroken pointer gesture.  
**Hook.** 'Ready to make a post?' builds word by word from blur with pink washes.  
**Look.** Off-white #F2F1F2, pink washes #F7D6EE, grey chips #E4E4E8, Instagram gradient; small black SF Pro.  
**Beats.** 0-1.2 s 'Ready to make a post?' builds word by word · 1.2-1.5 s 'post?' replaced by Instagram icon · 1.5-2.8 s Icon becomes app tile, tooltip, file chips stack · 2.8-3.6 s Pointer picks first file, pink wash · 3.6-4.1 s Chip becomes gradient loading pill · 4.1-5.1 s Spinner rotates alone · 5.1-5.8 s 'Success!' then pink wash, pill blurs out · 5.8-7 s Illustrated avatar scales in and holds  
**Handoffs.** Word to icon, icon to app tile, chip to gradient pill, spinner to label.  
**Movement.** cubic-bezier(0.16,1,0.3,1); chips stagger 1-2 f; washes 3-6 f; spinner one turn 0.4 s  
**Sound.** minimal track, whoosh per wash, pop on icon, chip ticks, click on file, loader tick, success chime  
**What people remember.** A grey file chip morphs into an Instagram-gradient pill that spins and resolves to 'Success!'.  
**Take from it.** Upload-success chain: chips stack (1-2 f stagger), pointer clicks one, chip morphs to brand-gradient pill (0.4 s), white arc spins 1.3 s, arc becomes 'Success!', 4-frame tinted wash.  
**In a brief.** `screen` with `click`; `cards`, style `carousel`; `screen` with `zoom` and `tag`; `spot`; `prompt` with `then`; `count` in %; `split`; `fx: blur`; `{one|two|three}`, `roll`; `[icon:Label]`; `flash`. You need: logos, a drawn figure (`cast`).

### Little UI Cards, Animated

[prompt](https://www.eizoki.xyz/v/little-ui-cards-animated-84433333-cd09-43cd-99df-3478bf00cc02) · [film](https://x.com/creatoroly/status/2120131417132675425) · — · 0:07 · 0.0 cuts in 10 s

**Idea.** A gooey chain of tiny UI cards, each springing in or morphing from the last on one glowing shelf.  
**Hook.** 'Just animated this!' with gradient word; letters spring from uneven heights into line.  
**Look.** Light grey #E6E6E6, white 24px-radius cards, gradient #F5B08A #F28AB0 #B79AF0 #6A4CF0, Inter semibold.  
**Beats.** 0-0.9 s Words spring into line, then blur down · 0.9-1.5 s Avatar tile springs in, shelf line slides · 1.5-2.2 s Folder card joins, row slides left · 2.2-3.7 s 9:41 widget with notification typing, row exits up · 3.7-4.8 s Pill morphs to dark tile with pulsing orb · 4.8-5.6 s Orb pinches into four-petal sparkle · 5.6-6.1 s Tile stretches into pill, sparkle smears · 6.1-7 s Booking widget, 'Book a Call' pressed  
**Handoffs.** Row slides to admit each card; then one shape morphs continuously into the next.  
**Movement.** back.out 1.7 over 8-10 f; scale 0.6-1.05-1.0 in 8 f; goo morph 6 f; press 0.94  
**Sound.** pops on card springs, typing tick, liquid morph sound, click on Book a Call  
**What people remember.** A small pill goo-morphs into an orb tile, a sparkle, a wide pill, then a booking button.  
**Take from it.** Card shelf: card springs in (back.out 1.7, 9 f) at right, row shifts left, gradient shelf line stretches under; after three cards, row accelerates up and out with blur.  
**In a brief.** `screen` with `click`; `logo` with `cta`; `desk`, style `alerts`; `screen` with `click`; `fx: wave`; `accent` with two colours, then `*word*`; `prompt`, `code`; `push`; `blur`. Not in the engine: card row, spring align. You need: a drawn figure (`cast`).

### Marv: SaaS Motion Design Showreel

[prompt](https://www.eizoki.xyz/v/marv-saas-motion-design-showreel-45418141-607a-4ded-949d-400b50df3aee) · [film](https://x.com/creatormarv/status/2120788679278862754) · — · 1:21 · 2.8 cuts in 10 s

**Idea.** Three product films back to back, each owning one colour world, all driven by precise cursor actions and tile morphs.  
**Hook.** 'Now everyone' with orange 'everyone', an orange lock tile pops inline before 'can build'.  
**Look.** Off-white #F6F3EF, orange #F24A1E, violet #5A3BE0-#A890F5, lavender #E6E0FA, lime #C8F04A; small black Inter.  
**Beats.** 0-2.7 s 'Now everyone can build' with inline lock tile · 2.7-3.8 s Tile expands into tumbling tile grid · 3.8-6.4 s Tiles merge into Replit logo, name types · 6.4-9 s 'What will you build?' then prompt types · 9-11.4 s Send becomes arrow on line; working status · 11.4-13.9 s Dashboard skeletons resolve into charts · 13.9-16.5 s 'Build with your team', cursors fly into dashboard · 16.5-18.9 s 'Secure with enterprise controls' pills stack · 18.9-20.6 s Customer logo strips scroll opposite ways · 20.6-23 s 'but not anymore... Meet' · 23-25.6 s Black prompt bar types, cursor sends · 25.6-28.2 s Giant outlined arrow flies past into mobile screens · 28.2-33.3 s Landing page edited: font menu, colour picker · 33.3-36.7 s Phone form fills, feature pills float · 36.7-40.8 s Language columns scroll, $0.05/min · 40.8-42.6 s x.ai/voice then klyra design intro · 42.6-49.6 s Purple 3D box opens, site thumbnails fan out · 49.6-54 s CRM dashboard, exploded screen stack · 54-63.7 s Tilted kanban, tasks, contacts list views · 63.7-66.3 s 'Need to follow up with someone?' · 66.3-73 s Chat reply types and sends · 73-74.7 s 'share an update instantly' · 74.7-81 s Drag PDF into upload modal, file listed  
**Handoffs.** Inline tile to grid to logo; send button to travelling arrow; sections separated by hard cuts.  
**Movement.** cubic-bezier(0.16,1,0.3,1); small overshoots on tiles and pills  
**Sound.** upbeat track, cursor clicks, typing ticks, tile and pill pops, reframe whooshes, box-open sound, PDF drop  
**What people remember.** A small inline lock tile expands into a tile grid that merges into the product logo.  
**Take from it.** Inline-tile-to-logo: sentence builds around an icon tile; tile expands into tumbling rounded tiles (1 s); camera pushes through; tiles merge into huge logo, which shrinks left as name types.  
**In a brief.** `prompt`; `screen` with `click`; `[[word]]`; `screen`, style `glide` or `laptop`; `picture` with a list; `cards`, style `carousel`; `chart`; `chat`; `screen`. You need: pictures of the product (the script takes them), 3D objects, logos.

### NotebookLM: From Folders to Anything

[prompt](https://www.eizoki.xyz/v/notebooklm-from-folders-to-anything-52e41360-0ce8-4764-9304-ecd62a2431c5) · [film](https://x.com/Shajareditx/status/2119648217092497821) · — · 0:41 · 2.7 cuts in 10 s

**Idea.** A folder of references is physically dragged into a chat and comes out as finished slides and other formats.  
**Hook.** Thin glowing pins rise like a waveform while 'AI transforms daily' types in scattered.  
**Look.** Off-white #F4F2F0, glows #C68BF0 #E77BE8 #A9C8F8, dark grey Google Sans, pastel cards, charcoal type beats.  
**Beats.** 0-1.9 s Waveform pins, 'AI transforms daily' types · 1.9-3.2 s App icons slide into the line · 3.2-4.8 s Prompt bar with AI icons orbiting · 4.8-6.4 s Wall of sliding 'So many AI models everywhere' · 6.4-8.8 s Surreal statue, 'But today', search types · 8.8-10.1 s Folder drops between 'from' and 'Folders' · 10.1-15.3 s Prompt types, cursor drags folder to dock · 15.3-18.7 s Folder dropped into chat, request sent · 18.7-20.4 s NotebookLM logo, tilted app window swings in · 20.4-22.9 s Camera along window to Finished thinking · 22.9-27.6 s Feature cards orbit status words, cascade · 27.6-30.7 s Generating pill, slides fill preview · 30.7-32.3 s 'Just show the slides' types on charcoal · 32.3-34 s Giant send button pressed, squashes · 34-36.5 s Generated slides fan out · 36.5-38 s 'You build this!' bands · 38-39.2 s 'Yeah. You did' · 39.2-41.2 s Logo, name types, fade  
**Handoffs.** Folder survives from title to drag to chat message; cards pile up and the app reappears from them.  
**Movement.** cubic-bezier(0.16,1,0.3,1); no frame counts given  
**Sound.** dreamy electronic, icon pops, typing ticks, drag whoosh, send click, warm swell on slides  
**What people remember.** A cursor grabs a translucent folder full of files and drags it into the chat.  
**Take from it.** Drag-the-input: folder icon sits between title words; prompt bar types; cursor drags folder across to chat card (1.4 s), camera follows; it drops into the message and send is clicked.  
**In a brief.** `prompt`; `screen` with `click`; `[[word]]`; `hub`; `screen` with `click`; `logo` with `cta`; `picture` with a list; `cards`, style `carousel`; `screen`, style `glide` or `laptop`; `chat`. You need: pictures of the product (the script takes them), photos (`search:` or own files), 3D objects, logos.

### SaaS Product Motion Showreel

[prompt](https://www.eizoki.xyz/v/saas-product-motion-showreel-62dd7c60-792f-43cc-91a7-9bbe4045f5fd) · [film](https://x.com/1zakariahq/status/2120077188909137996) · — · 0:60 · 8.3 cuts in 10 s

**Idea.** A beat-cut reel where each 0.6-3 s snippet shows one idea in its own palette, unified by identical easing.  
**Hook.** Grey studio; a phone tumbles in, grows, camera pushes into iMessage 'We launch in 72 hours ... still need a video'.  
**Look.** Per-snippet palettes: #ECECEC studio, navy #0D1F5C-#1F3FA0, sky #3FA8F5, forest #0B1A10, black; clean sans, shimmer accents.  
**Beats.** 0-4.7 s Phone tumbles in; push into iMessage thread; 'Say less' · 4.7-6.8 s Glitch sweep; blue phone rotates showing car booking app · 6.8-9 s Two live football shots, then dark video call · 9-10 s G-Class card rides in with popping price tags · 10-12 s Arrow sweeps up, car slides; 'the real problem' trust line · 12-14 s Blue shield scans face; mascot beam; shield turns red · 14-17 s Calendar, document, chat, analytics dashboard quick cuts · 17-18.5 s 'Set it [toggle] Once, Cashback [card] forever' · 18.5-20 s 'your [toggle] is like a … drawer' stacks · 20-20.9 s Budget card over budget; cursor clicks red chip · 20.9-21.8 s Green glow 'grow your wealth' with bar shape · 21.8-24 s Lips illustration; checklist ticked by hand cursor · 24-25.7 s 'Getting started is simple'; prompt typing over search bar · 25.7-27.6 s Spinning glossy globe; then 'Ad Factory' with screenshots · 27.6-30.7 s Invoice, +13,000 counter, price cards, creator with chips · 30.7-32 s 3D crypto coins orbit 'to work' · 32-33.6 s Pipeline cards reorder; hand cursor drags one · 33.6-35.6 s 'It lives exactly where you already are' with pills · 35.6-36.6 s Gradient orb 'AI is Changing'; New Campaign click · 36.6-40.8 s UGC checklist, coins, 'forever', 'faster', 'smarter' type beats · 40.8-42.4 s Black phone rotates; 'No API keys' chips pop · 42.4-45 s Documents, Zero Risk Setup, green security shield · 45-47.8 s Car map, trading card, phone, globe 'Every trader' · 47.8-51.6 s AI training 38%; document validate; thumbs up at 100% · 51.6-54 s 'Extraction is just the beginning'; +249 counter; Europe map · 54-58.4 s Phone chat assistant, voice language settings, launch bar click · 58.4-60 s Infinity logo small on black, holds  
**Handoffs.** Mostly beat cuts with no surviving object; glitch and swoosh shapes occasionally bridge; phone is a recurring device.  
**Movement.** cubic-bezier(0.16,1,0.3,1); small spring overshoots; snippets 0.6-3 s; no static holds.  
**Sound.** original audio or driving beat with hit on every cut, clicks, whooshes on phone rotations, counter ticks, final logo hit  
**What people remember.** A small phone tumbles in, rights itself and the camera dives into its chat thread.  
**Take from it.** Snippet engine: list of self-contained scenes, each with palette and one move, 1-2 beats long, hard cut on beat grid, every scene keeps drifting; end on logo 1.6 s.  
**In a brief.** `screen: phone`, style `spin`; `screen`, style `glide` or `laptop`; `chat`; `screen` with `click`; `[[word]]`; `screen`; `chart`; `switch`; `cards`, style `carousel`. Not in the engine: glitch sweep, swoosh shape. You need: pictures of the product (the script takes them), photos (`search:` or own files), footage (`clip`), 3D objects, logos, a drawn figure (`cast`).

### Save Reminders: That Photo of Her

[prompt](https://www.eizoki.xyz/v/save-reminders-that-photo-of-her-550eac87-ba88-4c9b-8ec7-4e18d8b7980a) · [film](https://x.com/dpratyush02/status/2118184366593757489) · — · 0:30 · 1.0 cuts in 10 s

**Idea.** A playful fake feature pitch that ends by slowing on the one saved photo the viewer secretly revisits daily.  
**Hook.** Mid-whip onto an Instagram post; a red handwritten 'Save it.' scribble draws an arrow to the save icon.  
**Look.** Light grey #ECECEC post UI; dark gradient #1B1B1F #5B2A6E #E07A2A; heavy wide sans, pink-orange gradient; scribbles, grain.  
**Beats.** 0-2 s Post settles; 'Save it.' scribble points to save icon · 2-2.7 s Fast whip pan through blurred strip · 2.7-4.5 s 'And just like that… You lose [post]' · 4.5-5.1 s Huge gradient 'IN YOUR…' whips across · 5.1-6.1 s Endless saved grid scrolls; 'COLLECTION' slides in · 6.1-6.8 s 'COLLECTION' holds and drifts · 6.8-8 s 'But, what if [Instagram icon]' builds on halftone glow · 8-10.2 s Clock badge pops onto bookmark; push in; click · 10.2-11.5 s Reminder sheet pops; toggle on; Apply pressed · 11.5-12.4 s Bookmark swings in 3D; 'And done..!' · 12.4-14.9 s 'Instagram's gonna [notification] you'; push into banners · 14.9-15.3 s Notification cards whip off with blur · 15.3-16.4 s Saved reference post; 'We've all pressed this Button' · 16.4-18.8 s Feed scrolls to tutorial post; 'Ummm…' scribble · 18.8-25.2 s Punchline photo 'every day (forever)'; slow push, vignette · 25.2-27 s Tilt to reminder line; 'Forever <3' scribble writes · 27-30.4 s Hold spotlight with slow push and flicker  
**Handoffs.** Save icon persists post to feature to sheet; notification inline grows full; feed scrolls card to card; punchline photo stays.  
**Movement.** Whip 6-8 frames; push about 20% over 6 s; ease-in-out scroll; small overshoot pops; per-character typing.  
**Sound.** original audio or light comedic track, whooshes, click taps, toggle, notification chime, soft emotional music at end  
**What people remember.** The frenetic UI stops on a warm photo of a woman labelled '[that photo of her?]', reminder every day forever.  
**Take from it.** Fast-then-still: 15 s of whips and UI pops under 2 s each, then one 6 s push-in (1.0 to 1.2) on a single image with growing vignette and hand-drawn SVG scribble payoff.  
**In a brief.** `screen` with `click`; `[[word]]`; `switch`; `desk`, style `alerts`; `screen` with `scroll`; `wall`; `screen` with `click`; `logo` with `cta`; `screen` with `zoom` and `tag`; `spot`; `prompt`, `code`. You need: pictures of the product (the script takes them), photos (`search:` or own files), logos.

### Stack: The Easy Way to Code

[prompt](https://www.eizoki.xyz/v/stack-the-easy-way-to-code-b3c9889c-a51e-4115-aab2-247895d2b90b) · [film](https://x.com/thednyx/status/2121476143819735439) · — · 0:11 · 6.1 cuts in 10 s

**Idea.** Each shot's object becomes the next shot's layout, so a question turns into a finished design in one chain.  
**Hook.** Charcoal; a white strip widens as 'Can you design my landing page?' types with underscore caret.  
**Look.** Ivory #F8F5EB, charcoal #221F1E, burgundy #6B173D, one orange accent; condensed display, thin serif, clean sans.  
**Beats.** 0-1.45 s Strip expands as question types with caret · 1.45-2.1 s Assets fly into collage; ivory mosaic blocks fill · 2.1-2.85 s Burgundy flower collage settles with cards · 2.85-4.05 s Vertical page scroll to NATIVE PLANTS menu · 4.05-4.65 s Gallery view; cursor travels to flower thumbnail · 4.65-6.2 s Selected image becomes offset stack, shrinks to attachment · 6.2-7.3 s Composer types; thumbnail dropped; orange mosaic sweep · 7.3-8.55 s Three mobile variations slide in as columns · 8.55-9.35 s Columns slide left; Stack wordmark on ivory · 9.35-11.4 s Creator credit on charcoal with halo  
**Handoffs.** Loose assets become collage; lower blue page becomes next shot; menu tiles become gallery; flower becomes attachment; columns overtake composer.  
**Movement.** cubic-bezier(0.16,1,0.3,1); stagger 2-3 frames; mosaic 8-12; scroll 10-15; columns 10-14, offset 2-4; handoffs 0.25-0.45 s.  
**Sound.** original audio or typing, click, pick-up, drop, block-sweep and page-swipe accents  
**What people remember.** The selected flower photo shrinks into a prompt attachment while its enlarged blurred copy becomes the backdrop.  
**Take from it.** Variations reveal: after prompt sweep, three full-height columns slide in from right (12 frames each, 3-frame offset), cover composer and backdrop, hold 0.5 s, slide off left to wordmark.  
**In a brief.** `screen` with `click`; `[[word]]`; `prompt`; `picture` with a list; `cards`, style `carousel`; `screen` with `scroll`; `screen`; `prompt`, `code`; `fx: wave`. You need: photos (`search:` or own files), pictures of the product (the script takes them), logos.

## Kinetic Typography (6)

### AdMazing: Full Attention in Mobile Gaming

[prompt](https://www.eizoki.xyz/v/admazing-full-attention-in-mobile-gaming-e43a73d4-afb8-41c0-8402-e8ad0695fba5) · [film](https://x.com/Osmbproduction/status/2119876779708240297) · — · 0:43 · 6.7 cuts in 10 s

**Idea.** One word or short phrase per beat, each on its own background, so the edit itself demands attention.  
**Hook.** Magenta field of drifting arrows; 'Attention' fades in and the arrows rotate to point at it.  
**Look.** Magenta, violet, white and one green flash; #E8126A #6A0DDB #FAFAFA #2E6B1F; bold geometric sans, gradient key words, caret.  
**Beats.** 0-1.25 s 'Attention' fades in; drifting arrows rotate toward it · 1.25-2 s 'is getting' on drifting pink-white gradient blob · 2-3.1 s 'harder to capture' types; corner brackets snap around 'capture' · 3.1-3.8 s Huge 'capture' with outlined echo copies sliding in opposite directions · 3.8-7 s Line types and scrolls; line grows into glossy ribbon wave · 7-9.6 s Scrolling faint word rows; centre phrase swaps with background colour · 9.6-10.8 s 'it's being shared' on blob, then curved-screen bands · 10.8-13.2 s 'nobody watches'; eye opens between words, grows past camera · 13.2-14.1 s Pupil circle with 'any more' expands to fill frame · 14.1-17.1 s 3D phone, laptop, TV tumble in as words swap · 17.1-18.2 s Sunburst explodes; phone shows 'MOBILE GAMING', game icons fly · 18.2-19.1 s Huge 'is', then 'different' over pulsing wavy shape · 19.1-23.6 s One screen, sound toggle to ON, phone becomes 'Full Attention' card · 23.6-26.7 s White pill slides in; question types inside and scrolls · 26.7-27.7 s 'does it' large then smaller on gradient · 27.7-28.1 s Gradient 'add' with cursor clicking · 28.1-29.5 s 'to the' then 'experience?' · 29.5-30 s 'When it feels' fades in · 30-31.2 s Words light up inside drifting grid of game tiles · 31.2-36.8 s Slot-reel lines: engage, results, measured · 36.8-38.4 s Magenta bubbles float around small 'Attention' circle · 38.4-39.8 s 'is getting harder to get' hard cuts on beat · 39.8-43.3 s Hand-lettered logo scales 0.9 to 1 and holds  
**Handoffs.** Eye pupil becomes filling circle; graphic motifs (ribbon, rays, tiles) bridge scenes; otherwise hard cuts on beat.  
**Movement.** cubic-bezier(0.16,1,0.3,1); word every 0.4-0.6 s; logo scale 0.9 to 1.0; 30 fps; no crossfades.  
**Sound.** beat-driven track, key clicks, ribbon whoosh, eye whoosh, sunburst burst, toggle click, slot-reel ticks  
**What people remember.** An eye opens between 'nobody' and 'watches', grows huge, and its pupil becomes the next scene's circle.  
**Take from it.** Full-frame word per beat: give each a new flat/gradient/pattern background, hard cut every 0.5 s; on long lines type with caret and translate line left to keep caret centred; gradient-fill keywords.  
**In a brief.** `screen` with `click`; `switch`; `wall`; `screen: phone`, style `spin`; `screen`, style `glide` or `laptop`; `prompt`, `code`; `style: giant`; `accent` with two colours, then `*word*`; `style: rows`. Not in the engine: device swap, slot reel. You need: 3D objects, logos.

### dots: Handle Your Emails

[prompt](https://www.eizoki.xyz/v/dots-handle-your-emails-f21a89fa-4060-4052-8305-af24c3de366e) · [film](https://x.com/Varcyyyy/status/2119820234236596709) · — · 0:13 · 0.0 cuts in 10 s

**Idea.** Bouncy mascots hop from scene to scene and literally deliver the eye to each feature.  
**Hook.** Giant 'd' swings in with mascots tumbling; letters land with heavy squash-and-stretch.  
**Look.** White canvas; #2E8BF0 #F21CA6 #F2559C; chunky rounded black display face, flat mascots, iMessage bubbles.  
**Beats.** 0-1.4 s Wordmark letters swing in with mascots · 1.4-2.1 s Letters and mascots scatter off frame · 2.1-3.3 s 'handle your emails'; black bar sweeps behind 'your' · 3.3-5.3 s Lock screen; notification expands, reply types · 5.3-6.2 s Calendar blocks snap into grid; wallpaper mosaics in · 6.2-9.1 s Blob hops between calendar events · 9.1-9.5 s Huge chat bubble grows over calendar · 9.5-11.3 s Chat bubbles; pull back; reply pops · 11.3-13.4 s Wordmark reassembles with bouncing mascots  
**Handoffs.** The blue mascot survives every scene; chat bubble grows to wipe; ending rebuilds the opening wordmark.  
**Movement.** Stretch 120%, squash 85%, 2 overshoots over 8 frames; scatter 8 frames ease-in; bar 6 frames; 1-frame stagger.  
**Sound.** pops and boings, bar swoosh, notification ding, key ticks, calendar clicks, final hit  
**What people remember.** A blue blob hops from the headline onto the phone, across calendar events and into the chat.  
**Take from it.** Hopping guide: mascot moves in parabolic arcs every 0.5 s between UI elements (event blocks), squash 85% on landing; letters of logo arrive 0.25 s apart on curved paths.  
**In a brief.** `screen: phone`, style `spin`; `desk`, style `alerts`; `chat`; `prompt`; `wall`; `fx: wave`; `==word==`; `prompt`, `code`; `style: giant`. Not in the engine: hopping mascot. You need: a drawn figure (`cast`), photos (`search:` or own files), logos.

### ElevenLabs Agents Architect

[prompt](https://www.eizoki.xyz/v/elevenlabs-agents-architect-23f4aba5-aebe-45d8-bb23-538e05168dbc) · [film](https://x.com/KreateX27914/status/2117598489005986117) · — · 0:11 · 4.8 cuts in 10 s

**Idea.** Extreme restraint: the two-bar mark morphs, flickers through states and ends on one click.  
**Hook.** Two short bars rotate into the tall 'II' mark, then split apart into dots around typed text.  
**Look.** Warm off-white #F2F0EE, black, small textured squares #B0186E #1A7FE0; grotesk and tiny mono labels.  
**Beats.** 0-0.55 s Bars rotate and grow into II mark · 0.55-2.2 s Mark splits to dots; 'Your agents' types · 2.2-4.2 s Texture square cuts through states; mono status labels · 4.2-4.85 s Square expands full frame with mark tile · 4.85-7.5 s Tile pattern; 'IIEleven Agents Architect' types · 7.5-9 s Macro prompt card; question types · 9-10.5 s Pull back; cursor clicks send  
**Handoffs.** Mark becomes dots; central square grows to full frame and carries the mark tile.  
**Movement.** cubic-bezier(0.16,1,0.3,1); scale moves 4-6 frames; texture cuts every 0.4-0.5 s; press 0.9 3 frames; push 3%.  
**Sound.** typing and label ticks, rise into full square, send click  
**What people remember.** The two logo bars split, shrink to dots and frame the words 'Your agents'.  
**Take from it.** State ticker: centre square swaps texture by hard cut every 0.45 s, growing slightly each time, mono status labels flicker around it, then square expands to fill frame in 6 frames.  
**In a brief.** `prompt`; `screen` with `click`; `screen` with `zoom` and `tag`; `spot`; `prompt`, `code`; `zoom`, `dive`. Not in the engine: texture swap, label flicker. You need: logos.

### Every Great Product Starts with a Great Video

[prompt](https://www.eizoki.xyz/v/every-great-product-starts-with-a-great-video-937f86ff-b7f7-4157-92dd-3b21cbdacd72) · [film](https://x.com/gohrabbas/status/2120034886308532507) · Claude Fable 5.2 · 0:18 · 9.8 cuts in 10 s

**Idea.** One sentence keeps changing its physical form, texture by texture, so type is the whole film.  
**Hook.** 'In 2025' with the last digit rolling like an odometer to 6 beside a blinking underscore.  
**Look.** Paper white #EFEEEC and black, scan lines, dot-matrix, ASCII, neon pixels; clean grotesk, medium, centred.  
**Beats.** 0-0.7 s Year digit rolls 5 to 6 · 0.7-1.4 s Year warps on ribbon, glitches to ASCII · 1.4-3.4 s Prompt boxes rapid-cut; one typed line continues · 3.4-4.4 s 'Thousands of products' types; pan and pull back · 4.4-5.5 s Screenshots swirl out of dot noise · 5.5-6.4 s Giant dot-matrix 'BUT' builds · 6.4-7.4 s Glitch footage, eye close-up; 'Most will fail' · 7.4-7.8 s ASCII 'fail' flickers · 7.8-8.9 s App logo cards cut behind fixed phrase · 8.9-9.4 s 'starts with' over ASCII swirl · 9.4-10.6 s Dot 'a', then 'Good' with light beam · 10.6-11.9 s 'Launch' with pixel rocket trail · 11.9-13.1 s Neon pixel ring around 'every great launch' · 13.1-15.2 s 'starts with a great video'; post cards swap · 15.2-16.5 s Stripe logo draws on black · 16.5-18.3 s Flips to white, black logo holds  
**Handoffs.** The typed sentence survives the cuts; line breaks into dot noise that releases screenshots; logo inverts background.  
**Movement.** Burst cuts every 0.1-0.4 s; card swaps every 0.25 s; no curves given.  
**Sound.** punchy electronic, glitch hits, odometer tick, typing clicks, final hit  
**What people remember.** The same prompt line keeps typing continuously while the prompt boxes around it cut to different apps.  
**Take from it.** Match-typed cut burst: keep one typewriter line at identical position and progress while swapping the surrounding prompt-box skin every 0.3 s, each rack-focusing from blur to sharp.  
**In a brief.** `prompt`; `picture` with a list; `screen`; `hub`; `prompt`, `code`; `count`; `fx: decode`; `{one|two|three}`, `roll`; `style: giant`. Not in the engine: neon ring, ascii art, dot matrix, path warp, glitch split. You need: footage (`clip`), photos (`search:` or own files), pictures of the product (the script takes them), logos.

### Pinterest: Discover It. Save It. Create It.

[prompt](https://www.eizoki.xyz/v/pinterest-discover-it-save-it-create-it-447ed31d-9e51-479a-a77b-8be82d8eecba) · [film](https://x.com/ShumoshitaLNQ/status/2119854013126750600) · — · 0:15 · 3.3 cuts in 10 s

**Idea.** Photos act as words: sentences open up to hold image cards that flip, fan, orbit and stream.  
**Hook.** Red 'Still' resolves from blur, 'searching for' builds, words spread to admit a photo.  
**Look.** White #FCFCFC, Pinterest red #E60023, small grey sans, rounded photo cards, two full-frame landscapes.  
**Beats.** 0-1.2 s 'Still searching for' builds, words spread · 1.2-2.5 s 'Inspiration [card] everywhere?', card flips, fans · 2.5-4 s Train cabin scene, Pinterest lockup pops in · 4-5.8 s 'Brings millions of ideas' with orbiting cards · 5.8-7.1 s 'Designs' between diagonal card streams · 7.1-9 s 'Inspirations', faster streams, burst · 9-12 s 'Discover it. Save it. Create it.' over landscape · 12-15 s P logo shrinks left, wordmark fades in  
**Handoffs.** Hard cuts; the centred text position and photo cards persist from scene to scene.  
**Movement.** cubic-bezier(0.16,1,0.3,1); triplet lines 1 s each; nothing bounces  
**Sound.** airy track, whooshes on flips and streams, logo pop, hit per Discover/Save/Create  
**What people remember.** A photo card inside the sentence flips through images and then fans into a stack.  
**Take from it.** Inline photo slot: words spread apart, rounded card appears between them, flips on Y-axis swapping image every 0.15 s, then splays into a fanned stack.  
**In a brief.** `screen`, style `glide` or `laptop`; `picture` with a list; `hub`; `fx: blur`; `*word*`; `[icon:Label]`; `{one|two|three}`, `roll`; `whip`. Not in the engine: card stream. You need: photos (`search:` or own files), logos.

### Solaris: AI Pilots That Don't Fail

[prompt](https://www.eizoki.xyz/v/solaris-ai-pilots-that-don-t-fail-cd7050d0-9977-4f8c-b772-9b4cae126bda) · [film](https://x.com/aftermagics/status/2081278603447455746) · Claude Opus 5.5 · 0:20 · 1.0 cuts in 10 s

**Idea.** Calm editorial type narrates the problem while the same logos and shards physically turn into the answer.  
**Hook.** Two AI-tool logo marquees scroll opposite ways while 'You bought the AI tools' builds word by word.  
**Look.** Off-white #FBFAF8 grain, wildflower riso photo, charcoal #3A3A3A; neo-grotesk plus italic serif, orange #F07A3A.  
**Beats.** 0-1.95 s Two logo marquees; 'You bought the AI tools' · 1.95-4.25 s Logos scatter; '90% of AI pilots fail' · 4.25-8.3 s Chat bubble types; 'Thinking…'; 'Or not at all…' · 8.3-12.3 s Prompt box over wildflowers; push, type, send · 12.3-14.2 s App windows drift; 'takes organization wide change' · 14.2-16 s Pixel dissolve; squares join into eight-point star · 16-17.6 s Star changes colour; 'Solaris' types, 'powered by' · 17.6-19.6 s Dashboard rises and pushes logo out  
**Handoffs.** Marquee logos become scattered cluster then bottom row; squares to polygon to star logo; dashboard pushes logo up.  
**Movement.** Word 5 frames, 0.25 s apart, 6-8 px drift; push 1.0-1.8 in 0.6 s cubic-bezier(0.16,1,0.3,1); press 0.9 3 frames.  
**Sound.** original audio or soft key ticks, chime on Thinking, send click, digital crumble, logo swell  
**What people remember.** Shattered squares connect with thin lines into a polygon that simplifies into an eight-point star and fills with colour.  
**Take from it.** Shatter-to-logo: slice scene into squares, scatter and fade (10 frames), keep N as vertices, draw lines, interpolate polygon to logo outline (1 s), fill colour, type wordmark.  
**In a brief.** `chat`; `prompt` with `then`; `prompt`; `screen` with `click`; `screen` with `click`; `logo` with `cta`; `hub`, `flow`; `split`; `screen`; `fx: blur`. Not in the engine: italic accent. You need: logos, photos (`search:` or own files), pictures of the product (the script takes them).

## 3D & Experiments (4)

### amani/studio: Chrome Logo Reveal

[prompt](https://www.eizoki.xyz/v/amani-studio-chrome-logo-reveal-6323237b-0f07-453d-a40e-96b4354b4ccd) · [film](https://x.com/hello_amani/status/2119873980786237842) · Claude Fable 5.2 · 0:36 · 0.3 cuts in 10 s

**Idea.** Watch the logo be engineered from guide lines into liquid chrome in one patient camera move.  
**Hook.** Black grid floor in perspective; a single dashed line draws itself diagonally as the camera glides.  
**Look.** Near-black #060606 with faint grid; strictly monochrome; thin white lines, mono labels, clean white sans wordmark.  
**Beats.** 0-3.2 s Dashed guide lines draw on black grid; orbit starts · 3.2-6 s Corner curve and edge draw with travelling flare · 6-9.2 s Notch arcs and radius guides draw; camera pulls back · 9.2-12.6 s Blueprint completes; dimension labels type; view straightens · 12.6-15.2 s Dot grid densifies into solid flat white mark · 15.2-18.2 s Liquid chrome wave spreads diagonally across mark · 18.2-21 s Mark extrudes to 3D; camera orbits · 21-29.2 s One continuous macro glide across chrome surfaces · 29.2-32.2 s Pull back to front view of chrome icon · 32.2-33.4 s Icon shrinks and moves up · 33.4-36.1 s 'amani/studio' fades in from blur  
**Handoffs.** No cuts; the same mark persists from guide lines to dots to white to chrome to small icon above wordmark.  
**Movement.** Ease-in-out camera moves of 1.5-3 s; shrink 0.8 s; pull-back ease-out; no bounce.  
**Sound.** low ambient drone, metallic shimmers, rising tone on chrome wave, deep resolve  
**What people remember.** A flat white mark turns into mirror liquid chrome by a diagonal reflective wave, then extrudes into 3D.  
**Take from it.** Blueprint logo reveal: stroke-dashoffset dashed guides, then outline and dimension labels (9 s), dot-pattern fill densifies to solid (1 s), clip-path wave swaps fill to chrome gradient, shrink, wordmark blur-in.  
**In a brief.** `screen` with `zoom` and `tag`; `spot`; `chart`, `flow`; `fx: blur`; `prompt`, `code`. Not in the engine: dimension labels, material wave. You need: 3D objects, logos.

### SaaSWAVE: 3D Course Launch

[prompt](https://www.eizoki.xyz/v/saaswave-3d-course-launch-7d785c23-fe97-4f84-ba71-b5bbaf4c5631) · [film](https://x.com/motionstashco/status/2117585135142920583) · Blender, After Effects · 0:26 · 4.2 cuts in 10 s

**Idea.** A course desk goes weightless, turning study materials into a lush 3D world the camera flies through.  
**Hook.** Top-down lilac desk; chat bubbles pop from a phone and objects start floating as if gravity switched off.  
**Look.** Pastel 3D lilac #B98CF0 #D7B8F7, pink #F37BC0 #E8268A, magenta wipes; rounded and balloon type; halftone grain, shallow focus.  
**Beats.** 0-3.2 s Desk objects and question bubbles lift off; camera rolls, descends · 3.2-5.5 s Camera swoops through pink room past chair to cursor · 5.5-7.5 s Letterbox; push on 3D Publish button; cursor presses it · 7.5-9.2 s Laptop and accessories float apart; 'IT'S LIVE!!!' · 9.2-9.5 s Torn hot-pink paper wipe sweeps diagonally · 9.5-11.4 s Gradient marker draws loops on marble; rack focus · 11.4-11.7 s Magenta marker slash wipe · 11.7-13.6 s Storyboards; red ribbon unfurls, papers spin upward · 13.6-15.5 s Ribbon, sticky notes, balloon letters 'many', umbrella covers · 15.5-15.7 s Magenta flash with speed lines · 15.7-17.4 s Umbrella in sky; big 'Answers' behind, slides off · 17.4-18.8 s Course card slides up with thumbnails and feature list · 18.8-20.4 s Pink ribbon arc; yellow .aep folder tumbles through · 20.4-21.6 s Course website; tag pills pop; gentle push · 21.6-22.1 s Magenta frame then 'start!!!' on halftone · 22.1-23.2 s 'Building' slides; giant pink 'Real' bursts in · 23.2-26.4 s Word shrinks into stroke that writes signature logo  
**Handoffs.** Violet 3D cursor recurs across shots; graphic wipes carry between worlds; ribbon and umbrella persist; final word becomes logo stroke.  
**Movement.** Speed ramps fast in, slow landing; wipes 5-8 frames; letterbox 4 frames at 12%; signature about 1 s.  
**Sound.** original audio or bright bouncy track, whooshes on swoops, Publish click, paper rustle, marker squeak, balloon pop, hit on 'Real'  
**What people remember.** The word 'projects' shrinks into a pink stroke that hand-writes the signature logo.  
**Take from it.** End sign-off: last keyword scales to centre (0.4 s), turns into SVG path stroke, stroke-dashoffset writes logo signature (1 s), social icons and URL fade in, hold 2 s.  
**In a brief.** `screen` with `click`; `screen` with `click`; `logo` with `cta`; `split`; `cards`, style `carousel`; `screen`, style `glide` or `laptop`; `style: giant`; `style: rows`; `fx: rise`; `((word))`. You need: 3D objects, logos, pictures of the product (the script takes them), a drawn figure (`cast`).

### Sanctum INF: Recreated with Opus 5.5

[prompt](https://www.eizoki.xyz/v/sanctum-inf-recreated-with-opus-5-5-833ec62a-4d53-49f7-9d4d-a20226dcfa1e) · [film](https://x.com/arjunkshah21/status/2109046822429934022) · Claude Opus 5.5 · 0:17 · 4.2 cuts in 10 s

**Idea.** A hero coin flies through the camera and every scene change is an object passing into the next space.  
**Hook.** Blue sky full of floating glossy coins; 'INF is for everyone' builds word by word, then doubles in size.  
**Look.** Sky #4FA3F0-#43C7D8 and navy #05081A stage; glossy black coins, neon-green stars #3DFF4A; small white sans.  
**Beats.** 0-2.4 s Coins float; 'INF is for everyone' builds, scales 2x · 2.4-3.7 s Coin rushes camera, fills frame, flies into depth · 3.7-3.9 s White flash, scene ghosted · 3.9-5.4 s Hyperspace light tunnel with coins tumbling past · 5.4-6.3 s Hero coin lands on spotlit navy stage, bounces · 6.3-8.7 s LST tokens snap into orbit cluster; glass bubble rolls · 8.7-10.2 s Bubble fills frame; green beam blasts to white · 10.2-13.2 s Tilted glass monitor with yield chart; headline builds · 13.2-14.4 s Cloud mascot pops in with overshoot · 14.4-15.7 s Cloud shrinks left, 'sanctum' wordmark appears · 15.7-16.6 s Fade to navy then black  
**Handoffs.** Hero coin survives sky, tunnel, stage, bubble; beam white-out becomes chart; cloud shrinks into logo lockup.  
**Movement.** Text 0.25 s/word, scale-up 12 frames; coin fill 6 frames; flash 3-4; token stagger 1-2 frames; mascot 8 frames.  
**Sound.** original audio or upbeat electronic, whoosh on coin, rising tunnel rush, landing impact, chimes, zap on beam, pop on mascot  
**What people remember.** A spinning coin rushes the camera, a white flash drops into a light tunnel, and the coin lands on a stage.  
**Take from it.** Flythrough cut: scale hero sprite from 0.2 to 12x in 0.4 s with motion blur, swap scene while it covers frame, shrink it in new scene, bounce-land; one flash only.  
**In a brief.** `chart`; `fx: blur`; `style: giant`; `zoom`, `dive`; `flash`. Not in the engine: coin flythrough, token cluster, glass refraction. You need: 3D objects, logos, a drawn figure (`cast`).

### useless.html: Make Something Useless

[prompt](https://www.eizoki.xyz/v/useless-html-make-something-useless-afaa85a8-eb3e-44ac-be32-57c2f676a95b) · [film](https://x.com/Nexoxh/status/2119823326080065850) · Claude Opus 5.5, onetake · 0:19 · 0.0 cuts in 10 s

**Idea.** A tiny cube mascot hops through a 3D desktop and its hops are the whole edit.  
**Hook.** Low view of a 3D dock; a terracotta cube drops onto an app icon, squashes it, impact lines radiate.  
**Look.** Peach ground #F6C3A6-#F2A685 to grey-blue sky #DCE3EA, terracotta #C86A4F; mono terminal; very shallow focus.  
**Beats.** 0-1.3 s Mascot drops onto starburst icon, squash and lines · 1.3-3.9 s Mascot hops icon to icon; camera tracks dock · 3.9-5.7 s Jumps into terminal; types 'make something useless' · 5.7-7.3 s Spinner verbs cycle; output lines type · 7.3-8.9 s Leaps off; useless.html file icon pops up · 8.9-10.2 s Lands on Safari; browser with 'do nothing' button · 10.2-12 s Rides button; notification 'Did nothing' · 12-14.2 s Wide pull-back over floating windows; hops between · 14.2-15.9 s Camera races back along dock following mascot · 15.9-18.2 s Types '> made with onetake'; mascot rocks · 18.2-19 s Mascot hops out of frame; empty dock  
**Handoffs.** No cuts; mascot and camera carry every change: dock to terminal to file to browser and back.  
**Movement.** Ease-in-out camera; hop about every 0.25 s; squash to 80% height; small overshoot pops.  
**Sound.** original audio or playful track, plastic taps per hop, key clicks, pop, button click, notification chime  
**What people remember.** A small clay cube hops along a macOS dock, every icon dipping under its weight.  
**Take from it.** Hop mascot: parabola between UI targets every 0.25 s, squash 80% on land, target dips 6 px; camera is one world container eased to follow; typing happens under its feet.  
**In a brief.** `desk`, style `alerts`; `prompt` with `then`; `screen` with `click`; `logo` with `cta`; `screen`; `prompt`, `code`; `{one|two|three}`, `roll`. Not in the engine: dock hops, continuous camera. You need: 3D objects, a drawn figure (`cast`), logos.

## Cinematic & Visual Stories (3)

### A Little Creature's Trip Through the Cosmos

[prompt](https://www.eizoki.xyz/v/a-little-creature-s-trip-through-the-cosmos-7b6824df-98d8-48e4-93bb-ca0d2ccc712d) · [film](https://x.com/devteamdrew/status/2119892540950241283) · Claude Fable 5.2 · 0:32 · 0.6 cuts in 10 s

**Idea.** One unbroken chain of shape matches travels from a creature's eye through the universe and back.  
**Hook.** Blank grainy paper with a ground line; a boxy orange creature walks in with a bouncy step.  
**Look.** Off-white grainy paper and navy cosmic plates; #ECE9E2 #C8674A #140F33; coloured-pencil boil; no type.  
**Beats.** 0-3 s Creature walks in from left, stops at centre · 3-6.5 s It breathes, blinks, smiles; concentric ripples start · 6.5-7.4 s Speed lines; crash zoom into left eye · 7.4-8.4 s Galaxy inside eye; star becomes glowing cell · 8.4-9.8 s Neuron spark becomes lightning from storm cloud · 9.8-11.7 s Prism splits beam into rainbow bands · 11.7-13.6 s Bands twist into DNA helix, spiral tunnel, dots · 13.6-15.8 s Dots form sunflower seed spiral, petals grow · 15.8-17.6 s Seeds scatter into starling murmuration at dusk · 17.6-21.2 s Birds curl into black-hole disk, shrinks to flare · 21.2-22.3 s Flare bursts into rings rushing past camera · 22.3-25.2 s Light beam becomes rocket with curved trail · 25.2-27.8 s Trail becomes Moon horizon; Earth rises · 27.8-29.2 s Push into Earth, back to galaxy, pull out of eye · 29.2-30 s Fast pull back to creature on paper · 30-32 s Creature smiles, raises arms, holds  
**Handoffs.** Each shape becomes the next: eye-galaxy-star-neuron-lightning-rainbow-helix-dots-seeds-birds-disk-rings-rocket-horizon-Earth-eye.  
**Movement.** Boil jitter every 2-3 frames; step bounce 3-4 px at 4 steps/s; squash every 1 s.  
**Sound.** orchestral or music-box score, soft footsteps, zoom whooshes, lightning crackle, prism shimmer, black-hole hum, rocket rumble  
**What people remember.** Camera dives into the creature's eye, tours the cosmos, and comes back out of the same eye.  
**Take from it.** Shape-match chain: end each scene on a simple shape (circle, line, dots) and start the next on the identical shape, morph SVG paths about 0.4 s, camera always drifting; bookend with the opening frame.  
**In a brief.** choose two pictures with the same form, `cut`; `zoom`, `dive`; `iris`. You need: a drawn figure (`cast`).

### Config India 2026

[prompt](https://www.eizoki.xyz/v/config-india-2026-ee3e525c-b304-4d6e-8d42-d38bf7bd14eb) · [film](https://x.com/sethihq/status/2111541735663046749) · — · 1:04

**Idea.** Recap an event as if a team is building the photo board live on a whiteboard.  
**Hook.** Dotted canvas with toolbar and drifting cursors; chunky 'CONFIG' appears and 'India 2026' types beside it.  
**Look.** Light grey dotted canvas, FigJam-like chrome, coloured stickies and cursors, pink underline, purple Share button, chunky black wordmark.  
**Beats.** 0-6 s Title, underline, heart, date stickies and sticker collage · 6-56 s Seven tinted sections: photos, typed notes, arrows, stickers · 56-59 s Zoom out to whole board; reaction chats · 59-64 s Zoom to title; sticky types 'that was the wrap'  
**Handoffs.** One canvas, no cuts; sections persist and the camera travels between them, returning to the title.  
**Movement.** Back-out easing pops; blinking caret typing; countdown from 05:00.  
**Sound.** soft pops, typing ticks, camera whooshes  
**What people remember.** The camera zooms out to show the whole board the viewer watched being built.  
**Take from it.** One big canvas div: per section (about 7 s) pan/zoom to it, drop photos with selection box, fade tinted label, type sticky, draw arrow, pop sticker; end by zooming out to everything.  
**In a brief.** `[[word]]`; `chat`; `desk`, style `notes`; `prompt`, `code`; `style: follow`, `flow`, `picture` with `move: left`. Not in the engine: multiplayer cursors, sticker pop, drawn arrow, countdown timer, underline draw, canvas zoom. You need: photos (`search:` or own files).

### Gemini: For Every Step of Your Story

[prompt](https://www.eizoki.xyz/v/gemini-for-every-step-of-your-story-9938e689-9406-482c-aeaa-8e51135f35a2) · [film](https://x.com/laxmanacharyaa/status/2107901865845538867) · After Effects, Claude Fable 5.2 · 0:34 · 2.0 cuts in 10 s

**Idea.** One continuous camera over a chat canvas follows a single couple's trip from question to booking to memories to edit.  
**Hook.** Large multicolour Gemini wordmark; a hand cursor taps and it blurs away sideways.  
**Look.** Near-white #FDFBFE, pink-lavender glows #F3C6F0, send gradient #F27AD8-#B26CF0, Google Sans-like, warm photos.  
**Beats.** 0-0.95 s Gemini wordmark tapped away with sideways blur · 0.95-4 s Phone input rises, question types, push in on send · 4-4.4 s Send pulses, view whips right, pink line draws · 4.4-6.2 s Cafe cards fly in from depth along curve · 6.2-7.7 s Dive into one cafe card, sparkle spins in · 7.7-8.8 s Review cards spread, joined by drawn line · 8.8-10.4 s Detail card with rating, price, hours · 10.4-12.7 s Gradient answer types, camera follows down · 12.7-13.3 s 'Want me to book it?' types · 13.3-15.8 s Reply types in pill, push in, send tapped · 15.8-16.8 s Big pink 'Booked' scales in · 16.8-23.6 s Couple photos with vignette and prompt pills, hard cuts · 23.6-25.4 s Selfie shrinks into small chat card · 25.4-29.9 s Ask to remove truck; photo whites out, returns clean · 29.9-31.6 s 'For every step of your story' word by word · 31.6-34.1 s Wordmark letters fly in from left  
**Handoffs.** Send button launches the line that carries cards; one card dived into; selfie shrinks into chat attachment.  
**Movement.** cubic-bezier(0.16,1,0.3,1) over 0.8-1.2 s; push scale 1 to 2.6; cards 12-15 f, 3-4 f stagger; press 4-6 f  
**Sound.** taps on clicks, typing ticks, whoosh per send, warm music under montage  
**What people remember.** The user asks to remove the truck and the same photo whites out and returns without it.  
**Take from it.** Send-push: input pill types per character; scale 1 to 2.6 over 1.1 s, pan so text fills left; tap send; button 1-1.12-1 in 6 f; whip right with directional blur into results.  
**In a brief.** `prompt`; `screen` with `click`; `screen: phone`, style `spin`; `chat`; `prompt` with `then`; `hub`, `flow`; `screen` with `scroll`; `prompt`, `code`; `accent` with two colours, then `*word*`. Not in the engine: depth cards. You need: pictures of the product (the script takes them), photos (`search:` or own files), logos.

## AI Motion (2)

### Built with Claude

[prompt](https://www.eizoki.xyz/v/built-with-claude-c67bea55-c6c6-48f1-aff4-5c64ad926391) · [film](https://x.com/Nexoxh/status/2111446354996392321) · After Effects, Claude Fable 5.2 · 0:13 · 0.8 cuts in 10 s

**Idea.** A living amber flame and one continuous camera turn a prompt into a website and then recolour it.  
**Hook.** Amber smoke ribbons twist on black; the starburst blooms and 'Claude' builds letter by letter.  
**Look.** Black with amber flame; #000 #FF9A1F #FF6B1A #1F3BFF; dark glass UI, serif wordmark, clean sans.  
**Beats.** 0-1.25 s Flame ribbons; logo blooms, wordmark builds · 1.25-1.9 s Wordmark blurs out; five glass pills pop in · 1.9-2.8 s Cursor glides to Code and clicks · 2.8-4.45 s Huge prompt types; camera pulls back; send · 4.45-5.3 s Code streams toward camera in perspective · 5.3-6.7 s Website card swings in from code · 6.7-8.6 s Pan down; second prompt asks blue; send · 8.6-10.1 s Card gradient sweeps to blue, drifts out · 10.1-11.5 s 'Built with Claude.' letters unroll along curve · 11.5-13.05 s Glitch into barcode stripes, cut to black  
**Handoffs.** Constant flame links beats; prompt box falls into code stream; card swings out of code; glow recolours with card.  
**Movement.** cubic-bezier(0.16,1,0.3,1); 3-5% overshoot on card; pills stagger 2 frames; press 0.94 3 frames; card swing 18 frames.  
**Sound.** cinematic drone, card and code whooshes, button clicks, key ticks, glitch hit  
**What people remember.** Typed words arrive orange and fade to white as the camera pulls out from a giant prompt box.  
**Take from it.** Giant-prompt pull-back: start prompt box at scale 3 on its corner, type word by word with last two words accent colour, ease scale to 1 over 0.9 s to reveal controls, press send.  
**In a brief.** `prompt`; `screen` with `click`; `screen` with `click`; `logo` with `cta`; `screen`; `screen`, style `glide` or `laptop`; `fx: wave`; `fx: blur`; `prompt`, `code`; `*word*`. Not in the engine: pill row, code stream, glitch stripes. You need: logos.

### DeepSeek: The AI Monopoly Is Over

[prompt](https://www.eizoki.xyz/v/deepseek-the-ai-monopoly-is-over-d3f9e633-6f30-4447-a35b-0955054d1dd8) · [film](https://x.com/Varcyyyy/status/2120135888688775255) · Claude Fable 5.2 · 0:17 · 3.0 cuts in 10 s

**Idea.** Present price disruption as a cold terminal benchmark that ends in a verdict.  
**Hook.** Corner brackets collapse to a line and crosshair; 'AI IS OVERPRICED.' types with a price ticker.  
**Look.** Navy #06081A, blue #4D6BFE, periwinkle #7E8FE8, black/white; uppercase monospace in brackets, thin grids.  
**Beats.** 0-1.4 s Brackets collapse into line then crosshair · 1.4-3.1 s 'AI IS OVERPRICED.' types; price ticker climbs · 3.1-3.7 s Pixel-mosaic dissolve to periwinkle · 3.7-7.2 s Two terminals: fast results vs waiting · 7.2-8.4 s Blurred headline sweeps and settles · 8.4-9.1 s Rectangles punch in, inverting frame · 9.1-11.7 s Cost bars grow and count; 95% cheaper · 11.7-12.4 s Blue pixel-glitch wipe · 12.4-14.7 s 'Monopoly is over' in grid; cell steps, grows · 14.7-16.6 s Dotted line resolves into whale logo · 16.6-16.9 s Cut to black  
**Handoffs.** Highlight grid cell steps right, turns white, grows to fill frame and becomes logo canvas.  
**Movement.** Rectangle punches 3-4 frames; wipes 3-6 frames; bars ease-out; no soft fades.  
**Sound.** minimal electronic, key clicks, data ticks, glitch crunches, punch clicks, logo resolve  
**What people remember.** Side-by-side terminals: one finishes in 4ms while the other still says Thinking.  
**Take from it.** Race split-screen: two terminal panels, same command; left streams JSON and fills status bar in 1 s, right prints 'Thinking...' slowly; hold 3 s, then bar chart with counting values.  
**In a brief.** `chart`; `prompt` with `then`; `count` in %; `prompt` with `then`; `wall`; `split`; `prompt`, `code`; `count`; `mosaic`; `flood`, `iris`. Not in the engine: split terminal, pixel particles, blur fly-by. You need: logos.

## Creative Experiments (1)

### HEX: Website Launch Collage

[prompt](https://www.eizoki.xyz/v/hex-website-launch-collage-4a9bea54-b4e4-4dbd-a8c6-3658c1cbb8ef) · [film](https://x.com/helloHEX/status/2119927116083159441) · — · 0:16 · 12.8 cuts in 10 s

**Idea.** A stop-motion zine collage stamped together on hard cuts and looped three times so it never ends.  
**Hook.** A single red 'H' on black, then a torn blue card where 'HEX' types across an eye.  
**Look.** Black #050505, cobalt duotone #1E4FD8 #6AB8F0, red #E3262B, green rules #3FA046; condensed bold, grain, jitter.  
**Beats.** 0-1 s Red H, blue torn card, HEX types · 1-1.6 s Blue duotone eye with beam, HEX stamped · 1.6-2.9 s SD frame, city collage, galaxy tower builds · 2.9-3.8 s Red ink blooms, white marker scrawls · 3.8-4.3 s Circular frame, H E X stack on rules · 4.3-4.9 s Red figure floats in doorway, rays burst · 4.9-5.2 s Walker with loading bar, red H on black · 5.2-10.4 s Second cycle with small variations · 10.4-15.7 s Third cycle, last frame matches first  
**Handoffs.** The H E X letters recur in every shot; final red H matches the opening frame for a seamless loop.  
**Movement.** 8-12 fps, hold 2-3 frames, 1-3 px wobble; cuts every 0.25-0.5 s; 5.2 s cycle  
**Sound.** lo-fi glitch loop, paper rustles, stamp thuds per letter, crunchy cuts  
**What people remember.** Cut-paper red letters and ink blots stamping over blue photocopy collage in jittery stop-motion.  
**Take from it.** Zine loop: render at 10 fps, random 1-3 px offset per layer per drawing, stamp elements in one by one, hard cut every 0.25-0.5 s, design a 5 s cycle and repeat with swapped variants.  
**In a brief.** `prompt` with `then`; `count` in %; `prompt`, `code`; `fx: wave`; `style: giant`. Not in the engine: stamp in, frame jitter. You need: photos (`search:` or own files), a drawn figure (`cast`).
