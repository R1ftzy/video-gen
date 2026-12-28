# Credits

What is inside this folder, what the scripts fetch, and whose ideas it uses. All parts permit commercial use.
Licences were read on 28 December 2026.

## Inside this folder

| Part | From | Licence |
|---|---|---|
| `engine/lib/` | [three.js](https://github.com/mrdoob/three.js) | MIT, `engine/lib/LICENSE-three.txt` |
| `engine/icons.json`, `icon-tags.json`, `icon-old.json` | [Lucide](https://lucide.dev) | ISC, and MIT for the parts from Feather, `engine/LICENSE-lucide.txt` |
| `engine/fonts/` | Geist, Geist Mono, Hanken Grotesk, Instrument Sans, Instrument Serif, Bricolage Grotesque, Caveat | SIL OFL 1.1, `engine/fonts/OFL-*.txt` |
| `engine/face.onnx` | [YuNet](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet), a model that finds faces | MIT, `engine/LICENSE-others.txt` |
| `engine/land.json` | Natural Earth (public domain) by [world-atlas](https://github.com/topojson/world-atlas) | ISC, `engine/LICENSE-others.txt` |
| `engine/grounds/` | six landscapes that MOSS-Image drew for this project | MIT, as this project |
| `engine/notes/` | [VCSL](https://github.com/sgossner/VCSL) and [VSCO 2 CE](https://github.com/sgossner/VSCO-2-CE), notes of real instruments | CC0 |
| `engine/sfx/` | [Kenney](https://kenney.nl) and Freesound: qubodup 60013, adh.dreaming 671105, ethernel0 776016, BeaconStudio 859482, peoplearehappy 841274, Squirrel_404 683048, Jummit 528561, benzix2 467951, dave.des 127197, Sadiquecat 816262, florianreichelt 683096, DeVern 524817, syntheffects 685256, Breviceps 447909 | CC0 |

The MIT and ISC texts permit use, change and sale. They ask only that the copyright line and the permission stay with the copies, as they do here.

## Fetched when it is needed

| Part | For | Licence |
|---|---|---|
| [Playwright](https://github.com/microsoft/playwright-python), Chromium | drawing the frames | Apache-2.0, BSD |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) by [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) | the voice | Apache-2.0, MIT. It uses espeak-ng (GPL-3.0) as a library on your computer. The sound that comes out is free of that licence |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper), Whisper | the time of each word | MIT |
| [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) | runs the picture models | MIT |
| [MOSS-Image](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) ([small file by Unsloth](https://huggingface.co/unsloth/MOSS-Image-SFT-GGUF)), [4-step LoRA](https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA), [Qwen3.5 9B](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF) | drawn pictures | Apache-2.0 |
| [BiRefNet lite](https://huggingface.co/onnx-community/BiRefNet_lite-ONNX) | cuts a thing out of its picture | MIT |
| [SigLIP 2](https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX) | looks at found pictures and footage, and chooses | Apache-2.0 |
| [Blender](https://www.blender.org) as the Python package [bpy](https://pypi.org/project/bpy/) | realistic films only | GPL-3.0. The script starts it as a separate program. The pictures that come out are free of that licence |
| [Poly Haven](https://polyhaven.com) | surfaces and skies of realistic films | CC0 |
| [Depth Anything V2 Small](https://huggingface.co/depth-anything/Depth-Anything-V2-Small) | depth in a picture | Apache-2.0. The larger models are not free for commercial use |
| [Wan2.2 TI2V 5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B), [FastWan](https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers) (small file by Kijai), umT5 XXL | pictures that move | Apache-2.0 |
| [taehv](https://github.com/madebyollin/taehv) | fast decoder for moving pictures | MIT |
| [simple-icons](https://github.com/simple-icons/simple-icons) | `brand:` icons | CC0. The logos are trademarks of their owners |
| NASA, Wikimedia Commons, [Prelinger Archives](https://archive.org/details/prelinger), [Art Institute of Chicago](https://www.artic.edu/open-access/open-access-images), Pexels, Pixabay | found pictures and footage | each file has its own: see `credits.txt` in the folder of the film |

Do not use FLUX.2 klein 9B, FLUX 3 Klein, Qwen-Image-2.1, Fibo 2.0, H3-Image, or Wan2.2-TI2V-5B-Turbo by quanhaol in this skill. Their licences do not permit commercial use, or permit it only with conditions.

## Ideas

The craft comes from the 60 prompts of [eizoki.xyz](https://www.eizoki.xyz) and from these skills. No code was copied from them, except where the licence is named.

- [film-skills](https://github.com/Sarthak-Sidhant/film-skills) (MIT): the mix, and films as code
- [motion-graphics](https://github.com/Barty-Bart/motion-graphics) (MIT, `engine/LICENSE-others.txt`): the first scenes and the way to check them
- [cinematic-skill](https://github.com/Moh4696/cinematic-skill) (MIT): the voice before the picture, words to a minute, the shape of a true story
- [video-editing-skill](https://github.com/social-media-skills/video-editing-skill), [claude-video-edit](https://github.com/YildizDikme/claude-video-edit) (MIT): where to cut a person who speaks
- [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts), [story-animator](https://github.com/deenukhan/story-animator) (MIT): the course of a small story
- [handdraw-story-video](https://github.com/xiejunjie524/handdraw-story-video) (MIT): a picture that is first drawn in lines and then gets its colour, written new here
- [viral-hook-launch](https://github.com/atharvamhaske/viral-hook-launch), [launch-video-skill](https://github.com/SiddDevZ/launch-video-skill) (MIT): a logo that stands still while scenes cut around it, written new here
- [gl-transitions](https://github.com/gl-transitions/gl-transitions) (MIT): torn paper, printed dots and ink as cuts, written new here
