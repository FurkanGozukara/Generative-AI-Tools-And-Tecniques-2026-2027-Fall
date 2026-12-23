# Lecture 10 — Video Generation I: Foundations and GPU Performance

**Generative AI Full Course - Lecture 10: Wan 2.2 5B, Wan 2.2 14B and MiniMax H3 - Three Video Models** (56:24)

▶️ **[Watch Lecture 10](https://www.youtube.com/watch?v=ZbUltqw81Qk)** · 📝 **[Lecture page: notes, chapters and transcript](https://furkangozukara.com/videos/generative-ai-full-course-lecture-10-ai-video-on-your-own-pc-local/)** · 📺 **[Full course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)** · 🎓 **[Full course page](https://furkangozukara.com/playlists/generative-ai-full-course-comfyui-tutorial-for-image-video-audio-3d/)**

[Download the companion ZIP](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/raw/refs/heads/main/downloads/Lecture_10_Companion_Files.zip) · [Chapters](chapters.txt) · [Course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)

Generate a first clip with Wan 2.2, then make video with sound in MiniMax H3. The lecture works through video latents, the frame count for a requested duration, and the effects of precision, fewer sampling steps and different memory settings.

## Open the workflows

Extract the ZIP, then open the JSON files in ComfyUI using Workflow → Open. Update ComfyUI using the [Lecture 2 guide](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/tree/main/lecture-02). The recorded setup used ComfyUI 0.46.0 with frontend 1.59.6. The template notes identify the required models and their folders.

| Start here | What to do |
|---|---|
| [Wan 2.2 5B template](workflows/video_wan2_2_5B_ti2v.json) | Run the lantern prompt at 1280 × 704 with 121 frames, 20 steps, CFG 5, shift 8 and seed 1010. |
| [Time-axis starter](workflows/lecture10_time_axis.json) | Build the duration-to-frames and frames-to-latents expressions with the [prompt and formula sheet](Lecture10_prompts.txt). |
| [MiniMax H3 template](workflows/video_minimax_h3_t2v.json) | Run text-to-video with sound, then use the supplied images for the image-to-video and first-and-last-frame exercises. |
| [Wan 2.2 14B template](workflows/video_wan2_2_14B_t2v.json) | Try the snow-fox prompt and inspect the separate high- and low-noise stages. |
| [Precision comparison](workflows/lecture10_precision_grid.json) and [block swap](workflows/wan5b_block_swap.json) | Compare saved clips on the grid and try Wan 2.2 5B with block swap. |

Copy the [workshop](inputs/explorer_workshop.png), [platform](inputs/explorer_platform.png) and [hilltop](inputs/explorer_hilltop.png) images into `ComfyUI/input/`. Use the workshop image for the directed shot and the platform and hilltop images as the first and last frames. Select the images in the load nodes after opening the workflow. The [start](workflows/lecture10_start.json), [comparison](workflows/lecture10_compare.json) and [decode](workflows/lecture10_decode.json) files are empty tabs for building those examples during the lecture.

## Track memory and time

The [VRAM monitor](tools/vram_monitor.py) samples NVIDIA GPU memory and reads job times from the local ComfyUI server. Open Command Prompt in your ComfyUI folder and run the script with its Python environment. This example assumes the extracted `lecture-10/` folder is beside your ComfyUI folder. Set the server address to the one shown by your installation and use a fresh CSV for your own results.

```cmd
venv\Scripts\python.exe "..\lecture-10\tools\vram_monitor.py" --url http://127.0.0.1:8188 --csv my_benchmark_log.csv
```

The [recorded CSV](tools/benchmark_log.csv) holds individual runs on an RTX 5090 with 32 GB VRAM. Use the lecture's model, precision, resolution, seed and cache conditions when comparing rows. The [monitor launcher](tools/vram_monitor.bat) and [small-VRAM launcher](tools/run_comfyui_small_vram.bat) show the recorded Windows setup. Edit their relative ComfyUI folder and port before running them on a different installation. The small-VRAM example reserves 24 GB on a 32 GB card to leave about 8 GB for the lesson's test. Adjust that value for your GPU.

[Wan 2.2 model files](https://huggingface.co/Comfy-Org/Wan-2.2) · [MiniMax H3 model files](https://huggingface.co/Comfy-Org/MiniMax-H3) · [MiniMax H3 eight-step turbo LoRA](https://huggingface.co/lightx2v/Minimax-h3-Turbo)
