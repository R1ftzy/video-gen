# References

We compared these projects on 28 December 2026. The numbers of stars come from the GitHub API on that date.
We read the code or the documents of about 50 of them. We ran two of them (see [What we measured](#what-we-measured)). For the others, a verdict is about the design, not about the quality of a film.

1. [What we found](#what-we-found)
2. [What we measured](#what-we-measured)
3. [Picture and movement models](#picture-and-movement-models)
4. [Video editors and engines](#video-editors-and-engines)
5. [Skills for launch films and motion graphics](#skills-for-launch-films-and-motion-graphics)
6. [Skills for stories and explainers](#skills-for-stories-and-explainers)
7. [Clips from long recordings](#clips-from-long-recordings)
8. [B-roll](#b-roll)
9. [Launch films as a craft](#launch-films-as-a-craft)
10. [3D projects](#3d-projects)
11. [Before you install a skill](#before-you-install-a-skill)
12. [Sources of the facts in our films](#sources-of-the-facts-in-our-films)

## What we found

- Most new skills ask Claude to write the full film as code. One film then costs 10,000 to 25,000 tokens (our estimate from file sizes).
- An editor with a window needs a person. A film from a script needs no person.
- We found no project that makes a film of 90 seconds from a short brief, with a voice, on your own computer. For this reason we made one: one fixed engine, and one line for each scene.
- One agent is sufficient for one film. A fixed engine does the same work as many agents, with no tokens.

## What we measured

All our own numbers come from one computer without a graphics card (64 threads), on 28 December 2026.

| Who | Film | Time | Tokens | What we saw |
|---|---|---|---|---|
| [viral-hook-launch](https://github.com/atharvamhaske/viral-hook-launch), run by us | 7 s, 30 scenes, 60 fps, no sound | 13 s to read the site, 22 s to render | none for a first film | A very good opening: the logo stands still and flat scenes cut around it. The first words are placeholders |
| [launch-video-skill](https://github.com/SiddDevZ/launch-video-skill), run by us | its own demo: 7 s, 23 shots, with ticks | 4 s to check, 8 s to render | for each new film the agent writes about 60 lines of settings, 5 to 8 drawings and 3 to 6 scenes | The same form, with very clean pictures |
| ours, scene `pin` (format `hook`) | 11.7 s, 25 scenes, 60 fps, music and sounds | 14 s to render | one line of the brief | We had no such scene. Because of these two projects we made one, with our own code |
| [givemotion](https://github.com/givemotion/givemotion), [its own numbers](https://github.com/givemotion/givemotion/blob/main/docs/experiments/2026-12-styles-showcase.md) | 12 films of 12 s | 10 to 45 minutes for each | 111,000 to 157,000 in and 35,000 to 65,000 out for each | The agent writes each film as code |
| ours, a new Claude session that knew only the skill | 94 s with a voice | | 71,000 in total | |

A [public test](https://github.com/zhuyansen/agent-skills-hub/blob/main/ops/video-runs/RESULTS.md) gave one brief (15 seconds, five exact lines) to eleven skills, and to one agent with no skill. An agent needed from 2 minutes (explainroo) to 23.5 minutes (hyperframes). We made a film from the same brief with our script: the two drawn pictures took 267 seconds and the film took 68 seconds. That test found two faults in our work, a marked word that was hard to read on a picture and a row of cards with two kinds of drawings. Both are repaired.

## Picture and movement models

| Model | Made | Licence | What we did | Verdict |
|---|---|---|---|---|
| [MOSS-Image](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) with a [4-step LoRA](https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA) | 2026-10, 2026-11 | Apache-2.0 | Drew 8 scenes in 8 styles, 69 to 198 s for each | **In use** for all drawings |
| [Ming-Image 0.2](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design) | 2026-11 | MIT | Drew 4 of the same scenes, 241 to 584 s for each. It is the best open model on [Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/text-to-image/open-weights) | Equally good, 2 to 8 times slower. Not used |
| [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | 2026-01 | Apache-2.0 | Our first model. The same 8 scenes | Flat and empty beside the two above. Replaced |
| FLUX 3 Klein, Qwen-Image 2.1, Fibo 2.0, H3-Image | 2026 | with conditions, or not for commercial use | One scene with FLUX 3 Klein | Not used, because of the licences |
| [Wan2.2 TI2V 5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) with [FastWan](https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers) | 2025-07 | Apache-2.0 | Moved 18 drawings. Walking, running, waving, breathing and blinking hold together. A leap does not | **In use** for `live` |
| [LingBot-Video 1.3B](https://huggingface.co/robbyant/lingbot-video-dense-1.3b) | 2026-07 | Apache-2.0 | Read | The program that we use can start it only from words, not from a drawing |
| [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 2026-07 | its own | Read | The best open model for movement. The licence does not permit its use, or the showing of its results, in the EU, the UK, South Korea and the USA |
| [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | 2026-07 | its own | Read | At least 19 GB for one of its files: too large for a card with 12 GB |

## Video editors and engines

| Repository | Stars | Created | Licence | What it is | Verdict |
|---|---|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 114,919 | 2026-03 | Apache-2.0 | Page to film engine. Most new skills use it | Good engine. It does not write the film |
| [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 21,166 | 2026-05 | Apache-2.0 | Turns a reference film into motion graphics that you can edit | Needs a reference film |
| [palmier-io/palmier-pro](https://github.com/palmier-io/palmier-pro) | 14,894 | 2026-04 | GPL-3.0 | Video editor for macOS | macOS and GPL |
| [openfilm/openfilm](https://github.com/openfilm/openfilm) | 11,428 | 2026-10 | MIT | Makes a video agent of a coding agent, with editors | Large system with editors. Not run |
| [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5,078 | 2026-05 | Apache-2.0 | Page to film | Same idea as our engine |
| [0xsline/OpenChatCut](https://github.com/0xsline/OpenChatCut) | 3,840 | 2026-07 | AGPL-3.0 | Editor that you speak to | AGPL |
| [Forward-Future/scarlet](https://github.com/Forward-Future/scarlet) | 2,213 | 2026-11 | MIT | Editor for macOS and Windows | A window to work in |
| [pireel/pireel](https://github.com/pireel/pireel) | 1,619 | 2026-07 | AGPL-3.0 | Editor that an agent can drive: captions, cuts, b-roll | AGPL |
| [Hao0321/Editkin](https://github.com/Hao0321/Editkin) | 1,491 | 2026-09 | GPL-3.0 | Local editor with commands for an agent | GPL |
| [MartinDelophy/ai-video-editor](https://github.com/MartinDelophy/ai-video-editor) | 1,093 | 2026-07 | MIT | Editor in the browser | A window to work in |
| [ronak-create/FableCut](https://github.com/ronak-create/FableCut) | 875 | 2026-07 | MIT | Timeline that an agent changes | A window to work in |
| [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) | 843 | 2026-06 | MIT | Edits footage, adds graphics, voice and captions | Agent writes each film. Not run |
| [givemotion/givemotion](https://github.com/givemotion/givemotion) | 624 | 2026-10 | MIT | Engine for agents, motion graphics to MP4 | Agent writes each film. Not run |
| [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph) | 594 | 2026-10 | Apache-2.0 | Engine for agents, films from code | Agent writes each film. Not run |

## Skills for launch films and motion graphics

| Repository | Stars | Created | Licence | What it is | Verdict |
|---|---|---|---|---|---|
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 29,398 | 2026-07 | Apache-2.0 | 124 shot cards and a template (Remotion) | Good look. Claude writes each film |
| [latent-spaces/brag](https://github.com/latent-spaces/brag) | 24,982 | 2026-06 | MIT | A launch film from your project | Good sound. Claude writes the page |
| [SiddDevZ/launch-video-skill](https://github.com/SiddDevZ/launch-video-skill) | 146 | 2026-12 | MIT | Small brief, then a script deals the scenes | **Run by us.** Nearest to our aim. Films of 7 seconds |
| [atharvamhaske/viral-hook-launch](https://github.com/atharvamhaske/viral-hook-launch) | 335 | 2026-12 | MIT | One fixed film, only the words change | **Run by us.** Lowest cost, one look, 7 seconds |
| [Mort1d/motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills) | 105 | 2026-09 | MIT | Own engine and strong checks | Best checks. High cost for each film |
| [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | 2,459 | 2026-10 | Apache-2.0 | Gates against the machine-made look | Good rules |
| [talsiach/take-one](https://github.com/talsiach/take-one) | 593 | 2026-10 | MIT | Very careful film process | Says 0.4 to 0.7 million tokens for 30 s |
| [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 987 | 2026-09 | MIT | Page to film with a short Python script | One script needs a 21st.dev key |
| [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | 644 | 2026-07 | MIT | Springs and a list of traps | Good list |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 1,168 | 2026-09 | MIT | Prompts for one page of motion | Prompts only |
| [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) | 1,981 | 2026-09 | MIT | Scenes, music, checks | Base for our first scenes |
| [Sarthak-Sidhant/film-skills](https://github.com/Sarthak-Sidhant/film-skills) | 3 | 2026-12 | MIT | Films as code, the mix | Base for our sound mix |
| [blixvip/NullMotion](https://github.com/blixvip/NullMotion) | 1,505 | 2026-09 | MIT | Shows a film beside its drafts | To learn from |
| [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) | 1,549 | 2026-09 | MIT | Real music and sound measures | Good sound checks |
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 4,025 | 2026-09 | MIT | Openers, promos and seven explainer styles in one page | Agent writes each film |
| [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | 2,032 | 2026-06 | MIT | Remotion for Claude | Remotion has its own licence |
| [op7418/guizang-product-video-skill](https://github.com/op7418/guizang-product-video-skill) | 1,043 | 2026-09 | AGPL-3.0 | Product films from real screens | AGPL |
| [krisyangdev/motionboard](https://github.com/krisyangdev/motionboard) | 93 | 2026-07 | MIT | 120 shot pages | It fetches code when it runs |
| [heygen-com/hyperframes-launches](https://github.com/heygen-com/hyperframes-launches) | 784 | 2026-04 | Apache-2.0 | Finished launch films | To learn from |

## Skills for stories and explainers

| Repository | Stars | Created | Licence | What it is | Verdict |
|---|---|---|---|---|---|
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | 7,047 | 2026-12 | MIT | Explainer films from code | Good check for reading time |
| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 14,732 | 2026-08 | MIT | Script to stick-figure films, 20 styles | Mostly media files |
| [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | 7,881 | 2026-11 | MIT | Drawn figures in a 3D set | Values for blink and walk |
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,159 | 2026-11 | MIT | 16 styles, one command each | Short films, no sound in most |
| [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill) | 2,360 | 2026-11 | MIT | Voice first, then one camera over one board | Best base for true stories |
| [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) | 3,428 | 2026-09 | Apache-2.0 | Drawings, loops and films from code | To learn from |
| [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,328 | 2026-09 | PolyForm Noncommercial | Explainer from a text | Not for commercial use: read only |
| [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | 2,996 | 2026-08 | PolyForm Noncommercial | Graphics beside a speaker | Not for commercial use: read only |
| [petergyang/video-explainer](https://github.com/petergyang/video-explainer) | 993 | 2026-11 | MIT | One-minute explainer, three styles | Good, and a review page |
| [xiejunjie524/handdraw-story-video](https://github.com/xiejunjie524/handdraw-story-video) | 830 | 2026-07 | MIT | Lines first, then colour | The idea for `move: draw` |
| [deenukhan/animation-styles](https://github.com/deenukhan/animation-styles) | 540 | 2026-11 | MIT | 39 drawn styles | To learn from |
| [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill) | 550 | 2026-07 | MIT | Paper collage explainer by paid models | 3 to 8 dollars for a minute |
| [nocodehack/animation-engine](https://github.com/nocodehack/animation-engine) | 300 | 2026-12 | Apache-2.0 | Figures in Python | New |
| [deenukhan/story-animator](https://github.com/deenukhan/story-animator) | 64 | 2026-10 | MIT | Five-part picture book | The course of a small story |
| [EH-bitcoin/true-story-video](https://github.com/EH-bitcoin/true-story-video) | 202 | 2026-12 | MIT | A source for each claim | Good habit |
| [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) | 77 | 2026-10 | MIT | Cuts for a person who speaks | Values for our `clip.py` |
| [YildizDikme/claude-video-edit](https://github.com/YildizDikme/claude-video-edit) | 78 | 2026-11 | MIT | Graphics beside a face | Values for our `clip.py` |

## Clips from long recordings

| Repository | Stars | Created | Licence | What it is | Verdict |
|---|---|---|---|---|---|
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 25,402 | 2025-07 | MIT | Web app that cuts long films | Large system, Chinese prompts |
| [Anil-matcha/AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) | 6,893 | 2024-06 | MIT | Short clips from YouTube | Paid service by default |
| [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | 1,011 | 2026-02 | MIT | Claude chooses, script cuts | Right split of work |
| [ColinGPT9/clips-studio](https://github.com/ColinGPT9/clips-studio) | 941 | 2026-06 | Apache-2.0 | Clip studio | A window to work in |
| [NaufalRizqullah/opensource-clipping](https://github.com/NaufalRizqullah/opensource-clipping) | 684 | 2026-04 | MIT | Clips with captions | Gemini reads the full text |
| [xixihhhh/hotclip](https://github.com/xixihhhh/hotclip) | 631 | 2026-07 | AGPL-3.0 | Clip rules by kind of film | AGPL: ideas only |
| [kleZ799/clipmint](https://github.com/kleZ799/clipmint) | 105 | 2026-08 | not named | Clips | No clear licence |
| [GrepCut/OpenClipper](https://github.com/GrepCut/OpenClipper) | 86 | 2026-07 | MIT | Clips | Small |
| [WhiteTowerAI/cut-as-code](https://github.com/WhiteTowerAI/cut-as-code) | 64 | 2026-06 | MIT | Cuts as a text file | Good idea, used |
| [ghost1412/shortsflow](https://github.com/ghost1412/shortsflow) | 42 | 2026-03 | MIT | Small script chain | Good size |
| [nouverse/nouclip](https://github.com/nouverse/nouclip) | 22 | 2026-09 | MIT | Clips in TypeScript | Small |
| [RealAdii/clipper-skill](https://github.com/RealAdii/clipper-skill) | 15 | 2026-11 | MIT | Skill for clips | The upload makes links that anyone can open |

The best split of the work: a script writes down the speech, Claude chooses only the lines, and a script cuts. `clip.py` works in this way.

## B-roll

| Repository | Stars | Created | Licence | What it is | Verdict |
|---|---|---|---|---|---|
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 33,654 | 2026-07 | Apache-2.0, changed | Copies films that did well | Another aim |
| [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | 2,197 | 2026-07 | MIT | Collage pictures | Ideas only |
| [petergyang/video-short](https://github.com/petergyang/video-short) | 268 | 2026-10 | MIT | A raw recording to a short film with b-roll | Rules used |
| [edigeh/broll-mcp](https://github.com/edigeh/broll-mcp) | 82 | 2026-10 | MIT | Free footage from the Internet Archive, with a record of its source | Rules used |
| [engenheirodevideo/get-brolls](https://github.com/engenheirodevideo/get-brolls) | 66 | 2026-11 | AGPL-3.0 | Finds footage | AGPL: ideas only |
| [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) | 1,033 | 2026-11 | MIT | Text to a tall film in many styles | Agent writes each scene |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 18,930 | 2026-09 | MIT | ffmpeg for agents | Good reference |

- One shot has 1.5 to 4 seconds. A search needs 1 to 4 words for real things, not for ideas.
- NASA, Wikimedia Commons and the Internet Archive need no key. Pexels and Pixabay need a free key.
- We do not take films from YouTube. Mixkit and Videvo do not permit robots.

## Launch films as a craft

[eizoki.xyz](https://www.eizoki.xyz) shows 60 launch films, each with a prompt that describes it. We read all 60: [the 60 films, taken apart](eizoki-60-films.md).

- Half of the films have less than 26 seconds. A film has 13 beats of about 1.8 seconds, and 2.6 cuts in 10 seconds.
- 50 films start with a strong first picture. 41 films end with a logo or a request to act.
- The most frequent techniques: a slow push of the camera (54 films), typed text (50), a hard cut (48), a slow drift (48), a cursor that clicks (42), and one form that changes into another (38).
- A startup launch film has one founder, one clear sentence about the product, a real demo, and one request at the end.
- A story has one person or thing, one wish, one obstacle, a change, and a last picture that answers the first one.

## 3D projects

We looked at these projects for one question: do they make our films better? We tested what a computer without a card can run. For the others we read the requirements.

| Project | What it is | Verdict |
|---|---|---|
| [Poly Haven](https://polyhaven.com) | free (CC0) skies, surfaces and objects | **In use**: the light and the surfaces of realistic films. The [add-on](https://github.com/Poly-Haven/polyhavenassets) for Blender costs money, and we do not need it |
| [Blender](https://www.blender.org) as a [Python package](https://pypi.org/project/bpy/) | the 3D program itself | **In use**, only for films with `"real"` |
| [Depth Anything 3](https://github.com/ByteDance-Seed/Depth-Anything-3) | depth from one picture | **Tested** on 8 drawings against version 2, which we use. `small` and `base` lose figures and faces. `mono-large` is equally good, but 7 times larger and 5 times slower. Version 2 stays |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender), [Blender Skills](https://github.com/EL4CTEO/blender-skills), [Open 3D Skills](https://github.com/Moh4696/open-3d-skills) | an assistant writes the 3D scene with code | Not used. Each film costs many tokens. Our scenes are ready, and a brief has one line for each |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2), [TripoSG](https://github.com/VAST-AI-Research/TripoSG) | a 3D object from one picture | Not built in. TRELLIS.2 needs a card with 24 GB. TripoSG needs CUDA and 8 GB, and gives a form without colours. Save the object as `.glb`: `{"blender": "object.glb"}` shows it |
| [Infinigen](https://github.com/princeton-vl/infinigen), [Blosm](https://github.com/vvoovv/blosm), [HunyuanWorld](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0) | forests, cities, worlds | Not used. They make a world to walk through. A film shot of four seconds needs one good picture |
| [three-geospatial](https://github.com/takram-design-engineering/three-geospatial), [Spark](https://github.com/sparkjsdev/spark) | real skies, and scans of real places, in the browser | Not used now. Good for a film about a real place, when you have a scan of it |
| [Filament](https://github.com/google/filament), [MoonRay](https://github.com/OpenMoonRay/openmoonray), [Babylon.js](https://github.com/BabylonJS/Babylon.js) | other programs that draw 3D | Not used. They do the same work as Blender and three.js |
| [VGGT](https://github.com/facebookresearch/vggt), [MeshLab](https://github.com/cnr-isti-vclab/meshlab), [Dream Textures](https://github.com/carson-katri/dream-textures) | 3D from many photos, repair of 3D models, painted surfaces | Not used. Our films have no such step |
| [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app) | movements for 3D figures, in the browser | Works with our script. We gave one of its figures four movements, and it walks, runs, cheers and talks in the scene `blender`. Our own films do not use its figures, because they look like a game |
| [Kimodo](https://github.com/nv-tlabs/kimodo) | movements for 3D persons, from words | Not used. Our persons are drawings, and a video model moves them |

## Before you install a skill

- Look at the owner, the age and the code. We opened two repositories that looked strange, and we ran what they have:

| Repository | What is in it (28 December 2026) | Result |
|---|---|---|
| `binkljinokef/hyperframes` | Made on 17 December 2026, 784 stars, 9 files, 25 KB. The program is one line: `print("{}")`. The README describes tests that are not there, and it points to Telegram groups | It prints `{}`. There is nothing to compare. The real project is [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| `creaturegeckobreak/capcut-pro-video-editor-latest` | 92 stars, 2 files, no code. The download button goes through a short link to a site outside GitHub | We did not run the download, because nobody can read what it does |

- The number of stars is not a proof of quality.
- Search the scripts for uploads and for keys. A skill runs on your computer with your rights.
- Read the licence. "Noncommercial" and AGPL have conditions that can be a problem for a company.

## Sources of the facts in our films

| Film | Sources |
|---|---|
| Voyager 1 (`one-light-day`) | NASA: [Voyager 1](https://science.nasa.gov/mission/voyager/voyager-1/), [Golden Record](https://science.nasa.gov/mission/voyager/golden-record-contents/), [questions and answers](https://science.nasa.gov/mission/voyager/frequently-asked-questions/), [Pale Blue Dot](https://science.nasa.gov/mission/voyager/voyager-1s-pale-blue-dot/), [45 years](https://www.nasa.gov/history/45-years-ago-voyager-1-begins-its-epic-journey-to-the-outer-planets-and-beyond/). One light-day: [Smithsonian](https://www.smithsonianmag.com/blogs/air-space-museum/2026/11/18/nasas-voyager-1-has-reached-1-lightday-from-earth-it-is-the-first-humanmade-object-in-space-to-reach-that-distance/), [EarthSky](https://earthsky.org/space/voyager-1-1-light-day-from-earth-november-17-18-2026/) |
| Hubble (`hubble`) | NASA: [the release into orbit](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/deployment/), [the mirror flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/), [the first servicing mission](https://www.nasa.gov/history/30-years-ago-sts-61-the-first-hubble-servicing-mission/) and [its instruments](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1), [the first sharp picture](https://science.nasa.gov/asset/hubble/m100-wfpc2-image/), [the failure report of 1990](https://ntrs.nasa.gov/api/citations/19910003124/downloads/19910003124.pdf) |
| Carbon dioxide (`keeling`) | NOAA Global Monitoring Laboratory: [trends](https://gml.noaa.gov/ccgg/trends/), with the yearly data of Mauna Loa |
| Satellite navigation (`gps`) | [GPS.gov](https://archive.gps.gov/systems/gps/space/), [NIST](https://www.nist.gov/how-do-you-measure-it/how-do-you-measure-your-location-using-gps), [Ohio State University](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps), [Penn State](https://www.e-education.psu.edu/geog862/node/1714) |
| The blue sky (`reel1`) | [NASA Space Place](https://spaceplace.nasa.gov/blue-sky/en/), [Met Office](https://weather.metoffice.gov.uk/learn-about/weather/optical-effects/why-is-the-sky-blue) |
