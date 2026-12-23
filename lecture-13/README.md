# Lecture 13 · A mug in 3D and a character in motion

**Generative AI Full Course - Lecture 13: Pixal3D in ComfyUI • Follow a Photo Through the 3D Graph** (33:37)

▶️ **[Watch Lecture 13](https://www.youtube.com/watch?v=WeICHQ2kpLA)** · 📝 **[Lecture page: notes, chapters and transcript](https://furkangozukara.com/videos/generative-ai-full-course-lecture-13-pixal3d-in-comfyui-follow-a/)** · 📺 **[Full course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)** · 🎓 **[Full course page](https://furkangozukara.com/playlists/generative-ai-full-course-comfyui-tutorial-for-image-video-audio-3d/)**

Can a model recover the handle hidden behind a mug? Build a mesh from one photograph. Predict the shape of the back before you turn the model. Then check the prediction against a real photograph. In the final example, use pose and depth to guide the same character through one movement.

## Set up the nine starting files

Extract the ZIP and open `lecture-13`. This is the folder called `Lecture13_Files` on screen. Keep the extracted folder separate from ComfyUI. The lecture used ComfyUI **0.48.0**, frontend **1.61.17** and templates **0.11.134** on Windows. [Lecture 2](https://youtu.be/T2_z7ZaffyI?t=66) shows the update.

| Copy these files | Destination |
| --- | --- |
| Four mug photos inside `images/` | `ComfyUI/input/` |
| The character PNG and driving MP4 inside `motion/` | `ComfyUI/input/` |
| The GLB and both PLY files inside `3d/` | `ComfyUI/input/3d/` |

Create the `3d` folder if necessary. Keep the filenames and extensions. Press **R** in ComfyUI to refresh, then **Ctrl+O** to open a JSON from `workflows/`. Reselect a file in its loader if your version shows a missing input. The [model guide](MODELS.md) lists the separate downloads by workflow.

**Keep [results](results/) separate at the start.** To follow along from the beginning, make your own outputs. To join halfway through, copy just the required files from the matching step below. Back up any same-named files first. The numbers ComfyUI appends to your outputs may differ.

## Follow the graphs in this order

The 3D graphs use ComfyUI’s built-in nodes. The single-view and multiview graphs adapt the templates `3d_pixal3d_trellis2_image_to_model` and `3d_pixal3d_multi_views`. Install the model files in the [model guide](MODELS.md) before running them.

1. **Rotate the scan.** Open [01 Three representations](workflows/01_Three_representations.json). Drag inside each viewer. The mesh joins vertices with triangles. The point cloud shows 45,000 samples from the measured cloud. The 140,000 overlapping splats were built from samples on the scan mesh. The viewers work before you press Run.
2. **Test the mask.** Run [03 Single prepared](workflows/03_Single_prepared.json). Turn the mug and check the reverse and the base. Switch node 248 off and run again, or open [04 Single untreated](workflows/04_Single_untreated.json) for the same change. Compare both results with the same framing and seeds. When you change the switch in 03, both exports keep the 03 prefix.
3. **Propose four views.** Run [09 Qwen one photo](workflows/09_Qwen_one_photo_four_views.json). The only photograph going in is the front. The prompts suggest a handle. Check whether its opening and attachment points agree across views. Copy the four PNGs from `ComfyUI/output/lecture13/` into `ComfyUI/input/` and rename the copies using the table below. You can also copy the four `L13_generated_*.png` files from [the recorded images](results/images/).
4. **Check against observations.** Run [05 Generated views](workflows/05_Generated_views.json) and [06 Photographic views](workflows/06_Photographic_views.json). In the left view the loop appears on screen right. In the right view it appears on screen left. Compare both models with [the actual back](images/L13_mug_back.png). The generated set uses cropped views and an assumed 20° field of view. The four photographic crops share a common scale and a nominal horizontal field of view of 10.56°. The individual angles range from 10.514° to 10.561° because two crops sit slightly off the optical axis. Use the shared 10.56° setting in the node. Both graphs use the multiview checkpoint.
5. **Start with words.** Open [15 Qwen lantern](workflows/15_Qwen_exact_text_lantern.json) to read the prompt and generate the image. Copy the numbered `lamp_1301` PNG into `input/` as `L13_text.png`, or use [the recorded lantern](results/images/L13_text.png). Run [07 Text reference](workflows/07_Text_reference.json) and turn the lamp to inspect its loop.
6. **Clean up the photographed mug.** Run [08 Remesh and bake](workflows/08_Remesh_and_bake.json). This graph automatically saves a numbered GLB in `ComfyUI/output/3d/`. Keep the unscaled preview for the comparison after reopening the file. Compare the 256 and 512 wireframes, then check the reduced mesh and UV atlas. Look for gaps in the rim and around the handle. Hold the view still and change **Scene → Light → Intensity**. Inspect the base color and surface maps separately.

| Generated PNG prefix | Name in `input/` |
| --- | --- |
| `cup_front_1302` | `L13_generated_front.png` |
| `hyp_left_1301` | `L13_generated_left.png` |
| `hyp_back_1304` | `L13_generated_back.png` |
| `hyp_right_1304` | `L13_generated_right.png` |

## Reopen the exact export

Open the extracted [GLB Inspector](GLB_Inspector.html) in Chrome. You can repeat both comparisons with the four files in [results/3d](results/3d/). The two `QA_` previews are copies of ComfyUI's temporary viewer files. They have descriptive names here so you can identify them.

1. Choose **Open original GLB** and select `QA_Preview_00002.glb`. Choose **Compare second GLB** and select `L13_08_Remesh_and_bake_00002_.glb`. All eight checks matched in [the first report](results/3d/preview_to_export.json).
2. Copy the **numbered export** into `ComfyUI/input/3d/`. Open [09 Reload GLB](workflows/09_Reload_GLB.json), press **R**, select that file in node 501 and run. The graph starts with the selector empty. Check the loop, rim and base as you turn the model.
3. In the Inspector, open the numbered export as the original and compare `QA_Reopened_00002.glb` as the second file. [The second report](results/3d/export_to_reopened.json) shows seven matches. Bounds, positions, triangles, UVs, bindings, images and material factors survived. **Normals** checks the mesh normals and tangents. Both changed on reload. The normal-map image stayed the same. Use **Save measurements** to keep your comparison.

The numbered model has 199,996 triangles and stands about 0.711 m tall with Y up. **Save scaled GLB** scales the first file to the reference mug's height. The supplied `QA_Preview_00002_scaled.glb` came from the original preview and stands about 7.47 cm tall. Keep that display copy separate from the comparison pair. A static display model still needs separate checks for deformation or printing.

## Guide the character with pose and depth

1. Run [22 Motion maps](workflows/22_Motion_maps.json). Watch the original performance, the SDPose skeleton and the Depth Anything 3 grayscale sequence at the same point in the lunge.
2. Open [23 Pose control](workflows/23_Pose_control.json). The character starts disconnected. Connect **IMAGE** on Load Image 137 to the first picture input on MiniMax H3 Reference to Video 136. The prompt identifies the man in `<Picture 1>` as `<Subject 1>`. Keep SDPose Draw Keypoints 672 connected to **control_video** on 172.
3. **Before the pose run**, find Random Noise 129. Enter **1301** in **noise_seed** and set **control after generate** to **fixed**. Check the actual dropdown. It can show **randomize** even when the node title says “Fixed seed.” In that mode ComfyUI can change the seed for the next run. Run pose and note the numbered `L13_control` filename in `output/lecture13/`.
4. **Before the depth run**, drag **IMAGE** from Render Depth Anything 3, node 7, onto the same **control_video** socket on 172. Keep the character connected. Set **noise_seed** to **1301** again and confirm **control after generate** is **fixed**. Keep 4 steps, strength 1, the same prompt and 124 frames at 24 fps. Run depth and note the new filename. Both runs use the same prefix.

In [the recorded clips](results/motion/), `pose_result.mp4` is the recording's `L13_control_00001_.mp4` and `depth_result.mp4` is `L13_control_00003_.mp4`. Both used seed 1301. Compare the character's face at the start and end. At the lunge, follow the wrists across the jacket and check whether the front shoe slides. The original clip shows a real performer. The character is fictional. Ask a performer before using their movement this way and identify the generated performance when sharing it.

## Read the run log

The recording system ran Windows with an RTX 5090 32 GB and PyTorch 2.14.0+cu130 using CUDA. ComfyUI reported 95.67 GiB of system RAM. We did not test a smaller system.

[Recorded runs](runs.csv) lists backend time and the highest device memory reading sampled every 0.2 seconds. These runs shared a ComfyUI session. Cached stages can shorten later runs, other allocations count toward device memory, and a brief peak can fall between samples. Match the graph, inputs and settings before comparing times. The recorded PNGs, GLB checks and motion clips are included. Run the other mesh graphs to save their individual GLBs.

[Sources and preparation](sources.json) · [File checksums](SHA256SUMS.txt)
