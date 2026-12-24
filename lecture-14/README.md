# Lecture 14 · From a written brief to a clip someone else can check

**Generative AI Full Course - Lecture 14: Consistent Character AI Video: One Image, Three Shots, Qwen** (34:36)

▶️ **[Watch Lecture 14](https://www.youtube.com/watch?v=otXnM0u6m-s)** · 📝 **[Lecture page: notes, chapters and transcript](https://furkangozukara.com/videos/generative-ai-full-course-lecture-14-consistent-character-ai-video/)** · 📺 **[Full course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)** · 🎓 **[Full course page](https://furkangozukara.com/playlists/generative-ai-full-course-comfyui-tutorial-for-image-video-audio-3d/)**

Take one 15-second clip from a written brief to a finished file that another person can check and repeat. "Dawn at the lighthouse" has three shots of one fictional lighthouse keeper, Elias. Build it with seven graphs, repair only the stage that caused a fault, measure the result and hand over a record of the run.

## Set up the files

Extract the ZIP next to your ComfyUI folder, so that `lecture-14` and `ComfyUI_Week01` sit in the same parent folder. This is the folder called `Lecture14_Files` on screen, with the `reference` folder of the companion copy. The helpers in `tools/` look for `..\..\ComfyUI_Week01`. If your ComfyUI folder has another name, change that path in the `.bat` files, in [learner_model_paths.yaml](tools/learner_model_paths.yaml) and in the settings files. The lecture used ComfyUI **0.49.0**, frontend **1.62.3** and templates **0.11.142** on Windows. [Lecture 2](https://youtu.be/T2_z7ZaffyI?t=66) shows the update.

| Copy these files | Destination | When |
| --- | --- | --- |
| Your own voice sample, saved as `my_voice_00002.flac` | `ComfyUI/input/` | Before 06 Voice. Lecture 12 shows how to record it. You can also select your file in Load Audio. |
| `anchor_00001_.png` and the five `scene_*.png` files in [reference/stages](reference/stages/) | `ComfyUI/output/` | Only to start at 03 Scenes, 05 Shots or 09 Timed Guide without running the earlier graphs |
| `shot_3_00001_.mp4` from [reference/stages](reference/stages/), or your own accepted shot 3 | `ComfyUI/input/` | Before 08 Region Repair |

Install the model files in the [model guide](MODELS.md). Only the script model is new. Every other file comes from an earlier lecture. Press **R** in ComfyUI, then **Ctrl+O** to open a JSON from `workflows/`. A workflow file holds the graph, but not the model weights, the custom node code or your input files. That is why this README and the model guide travel with the workflows. Each graph also has a twin in `workflows/api/`: the same graph as plain inputs, which the record reads.

**Keep [reference](reference/) separate at the start.** These are the lecture's own outputs. They show what a run should produce, but your own run is separate evidence. The numbers ComfyUI appends to your outputs may differ. Back up any same-named files before you copy.

## Follow the graphs in this order

1. **Read the brief first.** Open [brief.txt](brief/brief.txt). It was written before anything was generated: three shots of 5 seconds, the destination (1344 × 768, 24 fps, -14 LUFS, true peak at most -1 dBTP, English captions), the acceptance rule for a scene image and the decision rule for the two image recipes. [stages.csv](brief/stages.csv) gets one row per stage. Ours holds the notes written during the lecture.
2. **Write the script.** Run [01 Script](workflows/01_Script.json). Sampling is off, so the model always picks its most likely next word. The text appears in `ComfyUI/output/lecture14/`. Read it against the brief. In our run the image line of shot 2 already had the telescope at his eyes, while the motion line asks him to raise it. Keep the raw file unchanged and correct a copy. [script_reviewed.txt](brief/script_reviewed.txt) is ours: line 7 now holds the telescope lowered at his chest.
3. **Start the VRAM monitor.** Run `tools/vram_monitor.bat`. It writes one row per run to `tools/benchmark_log.csv`.
4. **Make the anchor.** Run [02 Anchor](workflows/02_Anchor.json) with seed **1419**. It makes one picture of the keeper, cap to boots, that every scene uses as its reference. **control after generate** is set to **randomize**, so the seed field shows a new value after each run. Enter the saved seed again before you repeat a run.
5. **Make the scenes with recipe A.** Run [03 Scenes](workflows/03_Scenes.json). Each of the three branches takes one reviewed image line and saves four images with 25 steps. The anchor feeds **image_1** of every text encoder. Check only that each scene saved four images. In our run every scene 1 image walked toward the camera. Note this in the state column of the scenes row.
6. **Run recipe B.** [04 Scenes Recipe B](workflows/04_Scenes_Recipe_B.json) keeps the same anchor, prompts and seeds. Only the steps change, from 25 to 12. Our monitor rows read 112.4 seconds for recipe A's 12 images and 50.8 seconds for recipe B's, on an RTX 5090 with the model already loaded, at 1344 × 768. Judge the images later in the blind test.
7. **Animate the shots.** Press **F5** so Load Image from Outputs lists the new scenes, then run [05 Shots](workflows/05_Shots.json). Each branch animates one scene image as its first frame. The prompts ask for natural ambience only, with no speech. The 8-step turbo LoRA is connected. In our tests with the same noise seed, it kept the motion and framing of 20 steps in about half the time. That comparison used 14 pairs on A6000 cloud GPUs, at 1344 × 768 and 124 frames, 8 steps with the LoRA against 20 without. Play each shot against the brief.
8. **Make the voice and music.** Run [06 Voice](workflows/06_Voice.json). Chatterbox reads the three narration lines in the cloned voice of your sample, with seed **22**. Then run [07 Music](workflows/07_Music.json). ACE-Step 1.5 makes a 16-second instrumental bed of calm piano and strings in 8 steps.

[08 Region Repair](workflows/08_Region_Repair.json) and [09 Timed Guide](workflows/09_Timed_Guide.json) are for repairs. They follow below.

## Run the helpers

Each helper is a `.bat` launcher beside a Python file of the same name, and uses the Python of `ComfyUI_Week01`. Click the Explorer address bar in the named folder, type `cmd` and press **Enter**. Then copy the line from [commands.txt](commands.txt) into the prompt. The line numbers below are those of `commands.txt`. The helpers and lines 30 and 33 call FFmpeg and ffprobe, which Lecture 12 also used.

- **Assemble (line 5, in `tools`).** The helper joins the three shots, keeps their own sound as the effects track and places each voice line 0.6 seconds after its shot starts. Two loudness passes follow. It writes `delivery/dawn_final.mp4`, a clean copy without captions, the dialogue, music and effects stems and `delivery/captions/dawn_final.srt`. [dawn_settings.json](tools/dawn_settings.json) names the stage folder and every stage file. It lists our final files, so change the names to your numbered outputs. Our clip read -14.1 LUFS with a true peak of -1.5 dBTP.
- **Test the folder the way a learner would (line 8, in `ComfyUI_Week01`).** This starts the same install on port 8190 with a new base directory, `Lecture14_Learner_Home`, beside it. It shares only the model folders in `learner_model_paths.yaml`. The yellow warning only means the new base directory is still empty. Open port 8190 in a new browser page, load 01 Script and press Run. Our new text matched the reference on all 14 lines. Your test ComfyUI saves into its own base directory, not the course one.
- **Assemble from the reference files.** In `dawn_settings.json`, change `stage_folder` to `../reference/stages`. Because the location is relative, it works wherever you extract the folder. Run line 5 again. The result goes to `delivery/`. Compare it with [the reference clip](reference/final/dawn_final.mp4).

## Repair only the stage that caused the fault

1. **Find the stage.** Play shot 1. He walks toward the camera, away from the lighthouse. The shot only animates its first frame, and in scene 1 he already faces the camera. So the cause is the scene prompt. The brief's invalidation rule says a changed scene prompt invalidates that scene, its shot and the assembly. The anchor and the other two scenes stay valid.
2. **Read the job history before rerunning.** Open the Job Queue and hover a job to see its workflow, total time and job ID. A rejected request never gets an ID, because the graph did not validate. After a timeout the outcome is unknown, so look the job up by its ID before you submit it again.
3. **Run scene 1 again.** Open 03 Scenes and replace scene 1's prompt with the text in [scene_1_fix.txt](brief/scene_1_fix.txt): seen from behind, he walks up the path toward the lighthouse. Keep seed **1432** and 25 steps. Select only scene 1's Save Image node and click **Execute to selected output nodes** in the toolbox above it. Scenes 2 and 3 do not run again. Our run saved attempts 5 to 8. We used attempt 5, `scene_1_00005_.png`.
4. **Run shot 1 again.** Reload the page, open 05 Shots, select the new attempt in shot 1's loader, select shot 1's Save Video node and run only that output. Shots 2 and 3 are skipped because their scenes did not change.
5. **Assemble again.** Line 6 of `dawn_settings.json` names shot 1's file. Point it to the new render, `shot_1_00002_.mp4` in our run, and run line 5. In `stages.csv`, note each redone file in its row after the old file name, with the reason in brackets. One edited scene prompt meant one new scene, one new shot and one new assembly.

## Change one object, then pin one moment

**Replace the boat in shot 3.** Open [08 Region Repair](workflows/08_Region_Repair.json) and pick the accepted shot 3 in Load Video. SAM 3.1 tracks one object, **red fishing boat**, through every frame. Select only **Track Preview** and run just that output first. The mask should stay on the boat through the shot and never touch the keeper. Grow Mask adds a margin so the new boat and its wake fit inside. Then run the whole graph. The H3 Fun ControlNet uses the mask and the source video together and regenerates the white areas. The model redraws the whole frame, and Composite puts only the new region back over the original frames. Our full-frame redraw and the composited result are both in `reference/stages`. The compare node shows frame 62 of both videos. In the classic view its slider needs **Nodes 2.0**, which you can turn on from the Comfy menu. Check where the boat meets the water and the wake behind it. A denoise mask on the sampler is another route, which limits the change during sampling.

**Pin a composition at frame 72.** Open [09 Timed Guide](workflows/09_Timed_Guide.json). It makes the shot for scene 2 twice: the top row with a timed guide and the bottom row without one. The anchor goes on the reference node, so the prompt can call him Picture 1. MiniMaxH3AddGuide pins the accepted scene 2 composition at frame 72. The guide is not a reference picture. It is conditioning at one point in time. Both branches use seed **1501**, so the guide is the only difference. Compare frame 72 of both clips with the compare node. In ours, the guided side matches the scene 2 layout, with the keeper on the right at the railing and the open sea beside him. The unguided clip finds its own tighter framing past the lantern room's windows.

## Measure the clip

1. **Frames and SSIM (line 15).** The frame check compares the first, middle and last frame of every shot and the frames on both sides of each cut. It writes a [contact sheet](reference/final/dawn_final_frames.png). SSIM runs from 0 to 1. Inside a shot every score is above both cuts. Across a cut it drops because a new view begins.
2. **Shot 3 against its repair (line 18).** Predict the score before you run it. Ours averaged 0.978, although the boat is completely different. SSIM measures pixel differences, not whether the clip does what the brief asks.
3. **Blind test (lines 21 and 24).** `blind.bat make` collects 12 images from each recipe and shuffles them within each scene. The 24 attempts get numbers, and the key stays hidden. Judge each image only on the brief's acceptance rule. Write the numbers you accept in `evaluation/blind/ratings.txt`, then reveal the key. Ours: recipe A 58% (7 of 12), recipe B 42% (5 of 12), each with a 95% interval. The difference is scene 2, 4 of 4 against 2 of 4. Scene 1 failed for both. The intervals overlap almost entirely. One person rated, and the four attempts of a scene share its prompt, so they are not fully independent. A second rater (`blind.bat reveal` with `--second`) and more prompts would show whether the gap is real.
4. **Cost per accepted image (line 27).** [cost_settings.json](evaluation/cost_settings.json) names the monitor runs: run 1 is the anchor, which loaded the model, and runs 2 and 3 are the two recipes. Change the run numbers to your own rows. The table separates what was measured, what was counted and what was assumed. Power, electricity price and hardware price are assumptions. Storage, maintenance and your own time are not in it. Ours: 7.6 seconds of start-up, then 16.1 seconds per accepted image for recipe A and 10.2 for recipe B. Recipe B is faster per accepted image, but it has 5 against recipe A's 7, so the decision rule keeps recipe A.
5. **Delivery checks (lines 30 and 33, in `delivery`).** `ffprobe` reads what the file contains. Ours: H.264 video at 1344 × 768 and 24 fps, AAC stereo sound and 15.5 seconds. The loudness pass only measures: -14.1 LUFS and a true peak of -1.5 dBTP. Read each caption line against the reviewed script, then compare every measured value with the destination in the brief.

## Make the portrait copies

Run line 36 in `tools`. The helper makes two 720 × 1280 copies beside the final clip. The crop takes a 432 × 768 window from each shot, placed per shot by `portrait_crop_x` in `dawn_settings.json`. Check that the keeper stays in frame in all three shots. The pad copy keeps the whole picture between black bars, with the caption in the lower bar.

To generate in portrait from the start, open `story_clip_1.json` from the Lecture 11 companion files. Choose **9:16 (Portrait Widescreen)** in the resolution selector. Paste [clip_1_9x16.txt](portrait/clip_1_9x16.txt) into the Input Text node over the old prompt. Its opening is the same, and only the framing lines change. Our render is `reference/stages/story_clip_1_00001_.mp4`. Cropping is quick and keeps every accepted stage, but it only shows what the wide frame contains. Padding keeps the whole picture, but it is small on a phone. Native portrait composes for the tall frame, at the price of a full new render and a new review. The native clip and the dawn copies are different films, so compare the methods, not the scenes. A portrait copy has to pass the same delivery checks as the wide version.

## Write the reproducibility record

Save a ComfyUI-Manager snapshot with line 42. It prints nothing. Then run line 39. The helper asks the running ComfyUI for its versions and writes `REPRODUCIBILITY.md` in this folder. This replaces [ours](REPRODUCIBILITY.md), so keep a copy. The record lists every model file with its folder, size and the graph that uses it, then every node pack with its commit and version. The parameters come from the API workflows. Then follow the software, the hardware, the snapshot name and the monitor rows. Ours lists 17 model files, 1 node pack and 103 settings. Our server used port 8189, as in `vram_monitor.bat`, `evaluation/record_settings.json` and line 42. Change the port in all three if yours differs. The usual ComfyUI address is `http://127.0.0.1:8188`.

The record makes repeatability testable. Rerun a workflow in the recorded setup and check whether the outputs, measurements and failures repeat. Other hardware or drivers can change pixels, so the record names the full setup. Our runs used Windows, an RTX 5090 with 32 GB, Python 3.12.10 and PyTorch 2.14.0+cu130.

## What the reference folder holds

| Folder | Files |
| --- | --- |
| [reference/stages](reference/stages/) | The raw script, the anchor, the first attempt of each scene and the redone scene 1, the first shots and the redone shot 1, the three voice lines and the music bed. The full-frame redraw and the composited shot 3 come from 08 with their frame comparison sheet. `guided_00001_` and `unguided_00001_` come from 09. The native portrait clip is also here. |
| [reference/final](reference/final/) | The captioned clip, the clean copy, the dialogue, music and effects stems, the captions folder, the frame contact sheet and both portrait copies |
| [reference/evaluation](reference/evaluation/) | The monitor rows, the blind sheet with our ratings, key and accepted counts, and the cost table |

ComfyUI stores the prompt and workflow inside its PNG and MP4 files, so these outputs carry their settings. The 24 numbered blind attempts are not included. `blind.bat make` builds them again from your scene images, and [the sheet](reference/evaluation/blind/sheet.png) shows ours.

## Notes on content credentials, detection tools and energy

- **Content Credentials (C2PA).** A manifest attached to a file records what made it, what was done to it and which files went into it. An identified signer signs it. Attach credentials after the final edit, then inspect them. Re-encoding, screenshots or a platform's processing can strip or invalidate an embedded manifest, so test your own encoder and platform. A valid signature shows who signed. It does not show that the pictured event happened. Keep your own record either way.
- **Embedded workflows.** Decide whether a delivered file keeps its embedded workflow. Lecture 7's client launcher adds `--disable-metadata`.
- **Detection tools.** Tools that score whether an image or text was generated make mistakes in both directions. They flag real work and pass generated work. A score is not provenance. Provenance is a chain of custody: the brief, the stage files and the record. Where viewers could mistake a synthetic person or performance for a real recording, say so in the caption or in the file itself.
- **Measuring energy.** The cost table uses an assumed system power from `cost_settings.json`. To measure GPU energy, sample board power with `nvidia-smi` during an idle baseline and during at least three equivalent runs. Subtract the idle power, integrate over time and report the median and range with the sampling interval. This covers the GPU board only, not the CPU, memory, storage, cooling or network. Label it as GPU-board Wh for that run, not as total environmental impact.

**Before you share a ComfyUI server:** ComfyUI has no login by default. Pin the versions in the record and add an authenticating proxy.

[Models](MODELS.md) · [Commands](commands.txt) · [Reproducibility record](REPRODUCIBILITY.md) · [Chapters](chapters.txt) · [File checksums](SHA256SUMS.txt)
