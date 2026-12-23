# Lecture 11 — Video Generation II: Character References, Story Assembly and Interpolation

**Generative AI Full Course - Lecture 11: MiniMax H3 Talking AI Story With 4 Characters in ComfyUI** (57:49)

▶️ **[Watch Lecture 11](https://www.youtube.com/watch?v=wZFrQNxbqF0)** · 📝 **[Lecture page: notes, chapters and transcript](https://furkangozukara.com/videos/generative-ai-full-course-lecture-11-four-characters-three-voices-one/)** · 📺 **[Full course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)** · 🎓 **[Full course page](https://furkangozukara.com/playlists/generative-ai-full-course-comfyui-tutorial-for-image-video-audio-3d/)**

[Download the companion ZIP](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/raw/refs/heads/main/downloads/Lecture_11_Companion_Files.zip) · [Chapters](chapters.txt) · [Course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)

Make a six-clip story with recurring characters in ComfyUI. MiniMax H3 uses reference images for appearance, short voice samples for timbre, and the prompt for the action and dialogue. The supplied story is a fictional AI-generated parody.

## Set up the story kit

1. Extract the ZIP. Open the [story kit guide](story_kit/README.txt) and [reference map](story_kit/REFERENCE_MAP.txt). The map gives the order of image and voice slots for each clip. Use the [prompt index](Lecture11_prompts.txt) to find the six story prompts and the comparison variants.
2. Copy the files inside `story_kit/images/` and `story_kit/voice_samples/` directly into `ComfyUI/input/`. The clip workflows use the full sample filenames and trim the audio inside the graph. The trimmed WAVs are also supplied for building a fresh workflow.
3. Open the JSON files using Workflow → Open. Use the embedded notes in the [H3 reference template](workflows/video_minimax_h3_r2v.json), [LTX-2.5 template](workflows/video_ltx2_5_t2v.json) and [interpolation template](workflows/utility_video_frame_interpolation.json) to install their models. The recorded ComfyUI frontend was 1.59.15.

## Generate, join and interpolate

- Open [Clip 1](workflows/story_clip_1.json), [Clip 2](workflows/story_clip_2.json), [Clip 3](workflows/story_clip_3.json), [Clip 4](workflows/story_clip_4.json), [Clip 5](workflows/story_clip_5.json) and [Clip 6](workflows/story_clip_6.json) in order. Reselect any assets ComfyUI marks as missing. The [workflow index](workflows/WORKFLOWS.txt) lists the filenames and settings.
- For the Clip 1 comparisons, make one change per copy. Keep the seed while trying words alone, changing the image reference size, or bypassing the voice inputs. The [comparison workflow](workflows/lecture11_compare.json) plays two saved clips side by side. Use the LTX-2.5 template and the [LTX prompt](story_kit/prompts_comparisons/clip_1_ltx.txt) for the text-to-video comparison.
- Copy the generated clips into `ComfyUI/input/` and select their actual filenames in Load Video. The [story assembly](workflows/lecture11_story.json) is the lecture's starting point for joining clips. Add clips 1 and 2, connect the six clips in order to Concatenate Video, and add Save Video. If you queued the same clip more than once, choose the version you want to keep.
- Open the interpolation template and select a generated clip. In the lecture, RIFE v4.25 at 2× converts 24 fps to 48 fps. For 4× slow motion, keep the original playback rate by switching off Apply multiplier to FPS. Interpolate each clip before the join to preserve clean cuts. The [48 fps assembly workflow](workflows/lecture11_story_48fps.json) joins the separately interpolated clips.

The [VRAM monitor](tools/vram_monitor.py) and [recorded run log](tools/benchmark_log.csv) use the same CSV format as [Lecture 10](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/tree/main/lecture-10). The log includes first and later runs, changes to the reference inputs, and runs that shared the GPU. Match the conditions shown in the lecture before comparing times.

[MiniMax H3 models](https://huggingface.co/Comfy-Org/MiniMax-H3) · [Request LTX-2.5 access](https://huggingface.co/Lightricks/LTX-2.5) · [Frame interpolation models](https://huggingface.co/Comfy-Org/Frame-Interpolation)
