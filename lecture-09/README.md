# Lecture 9 — Personalization: LoRA Training, Datasets and Captioning

**Generative AI Full Course - Lecture 9: From a Stranger to a Clear Likeness: LoRA Training in ComfyUI** (21:14)

▶️ **[Watch Lecture 9](https://www.youtube.com/watch?v=QSnsfBXjMJY)** · 📝 **[Lecture page: notes, chapters and transcript](https://furkangozukara.com/videos/generative-ai-full-course-lecture-9-train-your-own-lora-in-comfyui/)** · 📺 **[Full course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI)** · 🎓 **[Full course page](https://furkangozukara.com/playlists/generative-ai-full-course-comfyui-tutorial-for-image-video-audio-3d/)**

[Download the complete companion ZIP](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/raw/refs/heads/main/downloads/Lecture_09_Companion_Files.zip) · [Full course playlist](https://www.youtube.com/playlist?list=PLUMEJUep1hiI) · [Course overview](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall)

Train your own LoRA inside ComfyUI, with its built-in training nodes and no other application. The lecture decides when training is the right tool, examines a bad dataset and a good one, captions every photograph with the single trigger word `ohwx`, trains Z-Image Base for 200 epochs in eight saved stages, and compares the base model with every checkpoint on the same prompt and seed to choose the best one. These are the workflows and prompts used in the recorded lecture.

Extract the ZIP and open `lecture-09/README.md`. Keep this companion folder separate from your ComfyUI installation. The dataset photographs, the trained LoRA files and all model weights are not included: bring your own photographs, of yourself or of someone who gave you permission. Every workflow uses core ComfyUI nodes only.

## What you build

1. A training graph: Load Image (from Folder) → a one-word caption → Make Training Dataset → Resolution Bucket → Train LoRA → Save LoRA Weights and Plot Loss Graph.
2. Eight checkpoints of one LoRA, saved every 25 epochs, from 25 to 200 epochs.
3. A comparison workflow that draws one prompt with one seed on the base model and on all eight checkpoints, labelled and combined into one grid.
4. A clean inference workflow that shows the base model and your chosen LoRA side by side.

## Choose a starting point

| File | What you can do with it |
|---|---|
| [Baseline workflow](workflows/zimage_turbo_lecture2.json) | Lecture 2's Z-Image Turbo graph with the baseline prompt: four images of `ohwx man`, seed 2026, eight steps, CFG 1. The model has never seen the man in the dataset, so it invents a stranger. |
| [Training starter](workflows/lora_training_start.json) | The three loaders only (Z-Image Base, the text encoder as `lumina2`, the VAE). Build the training graph on it as the lecture does. |
| [Training graph](workflows/ohwx_lora_training.json) | The complete graph exported in the lecture: dataset folder `ohwx_man`, caption `ohwx` and every stage 1 setting. In the video the export comes before checkpoint depth is changed; this copy already has depth 2, the value the recorded training ran with. Choose your own dataset folder before Run. |
| [Checkpoint grid](workflows/checkpoint_grid.json) | One prompt, one seed, nine samplers: the base model and eight checkpoints through Load LoRA, each labelled with its epochs, combined by Make Image Grid into a 3 × 3 grid. Choose your own eight files in the Load LoRA nodes, then paste a test prompt. |
| [LoRA use](workflows/ohwx_lora_use.json) | The final comparison: the same prompt and seed with the base model alone on the left and with your chosen LoRA on the right, stitched into one image. |
| [Prompts](Lecture09_prompts.txt) | The baseline prompt, the three test prompts and the final prompt, one line each. |

## Should you train at all?

Prompting cannot draw a person the model has never seen: the baseline workflow asks for `ohwx man` and gets four different strangers. Before you train, check whether an earlier technique already solves the task.

| You need | Use | Taught in |
|---|---|---|
| One image of a person you have a photo of | Reference editing | [Lecture 4](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/tree/main/lecture-04) |
| A logo or product detail that must be exact | Compositing | [Lecture 5](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/tree/main/lecture-05) |
| A pose or a layout | Control maps | [Lecture 6](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/tree/main/lecture-06) |
| The same subject again and again, in any scene, clothing and style, with no reference images to carry around | Train a LoRA | This lecture |

## Build the dataset

A LoRA learns whatever the photographs share. Make the subject the only thing they share.

- **Variety in everything except the subject.** Change the clothing, the background and the light from photo to photo. Include the expressions you want (a serious face, a big laugh), the distances you want (a close shot of the face, the full body from head to toe) and several angles.
- **What repeats is memorized.** The lecture's bad example holds twelve photographs of one man from one shoot: the same white background, the same black tank top, the same studio light. A LoRA trained on them gives a man who always wears a tank top in front of a white wall. Lettering or a poster that appears behind him in several photos can be learned the same way.
- **No duplicates.** An exact copy, or the same photo with a slightly different crop, adds no information; it only gives one picture more influence.
- **No upscaled images.** A photo enlarged from a tiny copy has the right size in pixels and no real detail, and the model learns that softness as part of the person. Crop from larger originals; never enlarge small ones.
- **Square 1024 × 1024 images, sharp and well lit.** All 28 photographs of the lecture's dataset are 1024 × 1024, so Resolution Bucket makes a single bucket.
- **Check every image before training.** The lecture's set is good, not perfect: three photographs come from one event, with the same wall behind him and the same suit.

Place the dataset as one folder inside ComfyUI's `input` folder, for example `ComfyUI/input/ohwx_man`. Load Image (from Folder) lists the sub-folders of `input`; take the node that says "from Folder", not "from Outputs".

## Caption with one rare word

Every photograph gets the same caption: the single word `ohwx`, typed into a Text node and connected to the `texts` input of Make Training Dataset. No descriptions, no keywords. The model already understands what it sees, so a rare word with no meaning of its own becomes the name of what all the photographs share: the man in the dataset.

Detailed captions help with thousands of images or several concepts. For one person and a consistent dataset they reduce the likeness. At inference do the opposite: write detailed prompts that contain `ohwx man`, like the ones in [Lecture09_prompts.txt](Lecture09_prompts.txt).

## Install the base model

Train on Z-Image Base, not on Turbo. Turbo is distilled to draw in eight steps, and training on it directly breaks that ability. Base is the full model, built for fine-tuning.

| File | Folder inside ComfyUI | Source |
|---|---|---|
| `z_image_bf16.safetensors` (Z-Image Base, 12,309,866,400 bytes) | `models/diffusion_models/` | [File page](https://huggingface.co/Comfy-Org/Z-Image/blob/main/split_files/diffusion_models/z_image_bf16.safetensors) in the Comfy-Org Z-Image repository |
| `qwen_3_4b.safetensors` | `models/text_encoders/` | The Lecture 2 file ([pinned file](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/6fc90a3b1b653e935a0d175e260736de25b84df5/split_files/text_encoders/qwen_3_4b.safetensors)); Load CLIP type `lumina2` |
| `ae.safetensors` | `models/vae/` | The Lecture 2 file ([pinned file](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/6fc90a3b1b653e935a0d175e260736de25b84df5/split_files/vae/ae.safetensors)) |

SHA-256 of `z_image_bf16.safetensors` as shown on its file page: `996a67d3ff666946b1c25cbc16d1b1918b6cc0ac166309e23fe3b3d830263dee`. The text encoder and the VAE are the files Turbo uses, so the base model is the only new download. The workflows select `ae.safetensors` directly in `models/vae/`; if your copy sits in a sub-folder, select it there. After placing a file, press R in ComfyUI so the loaders list it.

Recorded software: ComfyUI core `0228a9d73cd7c2daf8f61fe13d56b12efe307171` (version 0.45.0) with frontend 1.58.5, after the lecture's update. The training nodes are marked experimental and still receive fixes, so update first with the Lecture 2 routine: in the ComfyUI folder, activate `venv\Scripts\activate`, run `git pull --ff-only`, then `python -m pip install -r requirements.txt`.

## The training recipe

| Node | Setting |
|---|---|
| Load Diffusion Model | `z_image_bf16.safetensors`, weight dtype `default` |
| Load CLIP | `qwen_3_4b.safetensors`, type `lumina2`, device `default` |
| Load VAE | `ae.safetensors` |
| Load Image (from Folder) | `folder`: your dataset folder in `input` (the lecture's is `ohwx_man`) |
| Text | `ohwx` |
| Make Training Dataset | `images`, `vae`, `clip` and `texts` (the Text node) connected |
| Resolution Bucket | `latents` and `conditioning` from Make Training Dataset |
| Train LoRA | `model` from Load Diffusion Model; `latents` and `positive` from Resolution Bucket; the settings below |
| Save LoRA Weights | `lora` and `steps` from Train LoRA; `prefix` `loras/ohwx_man` |
| Plot Loss Graph | `loss` from Train LoRA's `loss_map` |

| Train LoRA input | Value | Why |
|---|---|---|
| `batch_size` | 1 | One image per step gives the best quality |
| `grad_accumulation_steps` | 1 | Default |
| `steps` | 700 | 25 epochs × 28 images: one stage |
| `learning_rate` | 0.0011 | See [the learning-rate translation](#translate-a-learning-rate-from-another-trainer) |
| `rank` | 128 | The node's maximum |
| `optimizer` | AdamW | Default |
| `loss_function` | MSE | Default |
| `seed` | Default | |
| `training_dtype` | bf16 | Default |
| `lora_dtype` | bf16 | Default |
| `quantized_backward` | Off | Default |
| `algorithm` | LoRA | Default |
| `gradient_checkpointing` | On | Saves memory |
| `checkpoint_depth` | 2 | Every block is checkpointed on its own. Depth 1 checkpoints the whole model as one block, and this training ran out of memory on a 32 GB card |
| `offloading` | Off | Switch it on if memory still runs out: slower, same quality |
| `existing_lora` | `[None]` in stage 1, then the newest checkpoint | See [Train in stages](#train-in-stages) |
| `bucket_mode` | On | The latents arrive from Resolution Bucket |
| `bypass_mode` | Off | Default |

A LoRA never changes the big weight tables of the model. It learns two narrow tables whose product is added on top: W′ = W + (alpha ÷ rank) · B · A, and rank says how narrow they are. One layer of this model holds 3,840 × 3,840 ≈ 14.7 million numbers; at rank 128 the LoRA trains 128 × (3,840 + 3,840) = 983,040 for it. That is why a LoRA file stays small and trains on one GPU.

Train LoRA runs only when an output node follows it, here Save LoRA Weights and Plot Loss Graph. The trainer keeps its result in memory; Save LoRA Weights writes it into `output/loras/` as `ohwx_man_<total steps>_steps_<counter>_.safetensors`. Plot Loss Graph shows the loss of every step inside the node as a preview; it does not save a file to `output`, so keep a copy of the preview yourself if you need it.

### Memory, time and disk

- Close every program that uses the GPU before Run: training holds the whole model in memory together with its gradients.
- If memory runs out, switch `offloading` on before shrinking the images.
- The console shows a progress bar named Training LoRA with the step count, the speed and the loss. Wait about 100 steps before you trust the remaining time. In the recorded run (a 32 GB RTX 5090 with the settings above), one 700-step stage took about 20 minutes.
- Every checkpoint is a full copy of the LoRA, so eight of them need eight times the space. Remove the ones you do not need afterwards. In the recorded run each checkpoint (rank 128) is 703,648,368 bytes, about 704 MB (Windows shows 687,157 KB), so all eight take about 5.6 GB.
- This trainer makes no sample images while it runs. The grid after the training compares the checkpoints far more clearly.

## Train in stages

The trainer saves only when a run ends, so checkpoints come from training in stages. One epoch trains every image once: 28 steps at batch size 1. Each stage of 700 steps adds 25 epochs; eight stages make 5,600 steps, 200 epochs.

1. Stage 1: `existing_lora` `[None]`, then Run.
2. Stages 2 to 8: press R to refresh the lists, set `existing_lora` to the newest file (the one with the highest step count) and Run again.
3. Keep the generated file name. The trainer reads the step count from the number before `_steps_` and adds the new steps, so the second file says 1400 steps. A file renamed without `_<number>_steps_` cannot be continued. The five-digit counter at the end continues from the numbers already in the folder and can jump; choose files by their step count.

| Stage | `existing_lora` | Epochs after the stage | Total steps in the file name |
|---|---|---|---|
| 1 | `[None]` | 25 | 700 |
| 2 | the 700-step file | 50 | 1400 |
| 3 | the 1400-step file | 75 | 2100 |
| 4 | the 2100-step file | 100 | 2800 |
| 5 | the 2800-step file | 125 | 3500 |
| 6 | the 3500-step file | 150 | 4200 |
| 7 | the 4200-step file | 175 | 4900 |
| 8 | the 4900-step file | 200 | 5600 |

Between stages the LoRA weights continue while the optimizer starts fresh, so eight stages come very close to one long run without being identical.

## Translate a learning rate from another trainer

Many LoRA trainers scale a LoRA by alpha ÷ rank and set alpha equal to rank, so the scale is 1. ComfyUI's Train LoRA has no alpha input: alpha is fixed at 1, so at rank 128 the LoRA is scaled down 128 times.

With an Adam-type optimizer each of the two tables moves by about one learning rate per step, whatever the scale, and the change to the weight is the scale times the product of the two tables. To learn at the same pace, the learning rate goes up by the square root of 128, about 11.3:

`0.0001 × √128 ≈ 0.0001 × 11.3 ≈ 0.0011`

A trainer that uses 0.0001 with alpha = rank therefore becomes 0.0011 here. This is a calculation, not a measurement, and it covers only the scale: other differences between trainers, such as weight decay and how noise levels are sampled, remain. Use it as the starting point whenever you move a recipe from one trainer to another, then judge by the checkpoint grid.

## Read the checkpoint grid

Choose by pictures, never by the loss alone. The loss graph jumps up and down because each step uses a different image and a different amount of noise, and the last stage's graph is as noisy as the first. A low loss can belong to an overtrained LoRA that only repeats its photographs.

The grid workflow draws one prompt with one seed nine times, at 1024 × 1024 with 25 steps, CFG 4, `res_multistep` / `simple`, ModelSamplingAuraFlow shift 3, an empty negative prompt and seed 2026. Top left is the base model; then 25, 50, 75 epochs and so on in reading order, until 200 epochs in the bottom right corner. The settings are the same everywhere, so the checkpoint is the only difference. Nine images at 25 steps each take a few minutes.

1. **Resemblance** (test prompt one, a close studio portrait). Follow the face from picture to picture. Early checkpoints show some resemblance and are not him yet. Find the first checkpoint where you would recognize him at once.
2. **Details.** Look past the face: the skin, the suit, the background. When a LoRA is overtrained these details get worse, and pieces of the training photos begin to appear.
3. **Flexibility** (test prompt two, a winter portrait in a city park with an overcoat, a scarf and a knit beanie, nothing like the dataset). A good checkpoint keeps his face and still follows the prompt. A late checkpoint that drops the beanie or brings back a background from the dataset has memorized the dataset; an early one that follows the prompt and loses the face needs more training.
4. **Style** (test prompt three, a 3D animated film character). Early checkpoints usually stylize more freely, while late ones pull the picture back to a photograph. A stylized prompt that comes out fully realistic is a sign of overtraining.
5. Go through the three grids again and follow one checkpoint across all of them: resemblance, prompt following and style.

## Choose a checkpoint, and what to change next time

Choose the checkpoint that resembles him in every grid and still obeys the prompt. This choice is subjective, and it changes with every dataset; there is no single rule for everyone.

| What the grids show | What to change |
|---|---|
| Even the first checkpoints look overtrained | Lower the learning rate and train again |
| The last checkpoint is still not him: undertrained | Raise the learning rate, or continue with more stages |
| The chosen checkpoint is slightly too strong or too weak | No new training: set `strength_model` in Load LoRA a little lower for an overtrained look, a little higher for a weak one |

## Use the LoRA

Open `workflows/ohwx_lora_use.json`. In Load LoRA, choose your checkpoint; the files from `output/loras` are listed there after pressing R. Paste a detailed prompt that contains `ohwx man`, such as the final prompt in [Lecture09_prompts.txt](Lecture09_prompts.txt), and click Run. The workflow draws the prompt twice with one seed: on the left with the base model alone, on the right with your LoRA. A LoRA works only with the model family it was trained on, and only with its trigger word in the prompt.

## Work through the lecture

Times follow the video's [chapters](chapters.txt); a row between two chapters starts where the video introduces that step.

| Time | Topic | Companion material |
|---|---|---|
| 0:00 | The result: one grid, nine models | [Read the checkpoint grid](#read-the-checkpoint-grid) |
| 0:47 | Update ComfyUI before the training | [Install the base model](#install-the-base-model) (recorded software) |
| 1:54 | Should you train at all? | `workflows/zimage_turbo_lecture2.json`, [decision table](#should-you-train-at-all) |
| 2:48 | Dataset autopsy: what a bad dataset teaches | [Build the dataset](#build-the-dataset) |
| 3:56 | The real dataset: variety in everything except the subject | [Build the dataset](#build-the-dataset) |
| 5:23 | Z-Image Base: download and place the model | [Install the base model](#install-the-base-model) |
| 6:23 | Build the training graph: dataset and caption | `workflows/lora_training_start.json`, [caption](#caption-with-one-rare-word) |
| 8:15 | Train LoRA and its settings | [The training recipe](#the-training-recipe), [learning-rate translation](#translate-a-learning-rate-from-another-trainer) |
| 10:08 | Save the LoRA, plot the loss and start the training | `workflows/ohwx_lora_training.json` |
| 12:21 | Continue from a checkpoint, stages 2 to 8 | [Train in stages](#train-in-stages) |
| 15:21 | Loss is not the judge; the comparison workflow | `workflows/checkpoint_grid.json` |
| 16:16 | Three test prompts: resemblance, flexibility, style | `Lecture09_prompts.txt`, [Read the checkpoint grid](#read-the-checkpoint-grid) |
| 18:35 | Choose a checkpoint, and what to change next time | [Choose a checkpoint](#choose-a-checkpoint-and-what-to-change-next-time) |
| 19:28 | Use the LoRA in a clean workflow, and recap | `workflows/ohwx_lora_use.json` |

## Results from the recorded run

Every grid uses one prompt and one seed number for nine models: the base model top left, then the checkpoints of 25, 50, 75 and on to 200 epochs, bottom right.

- [Test prompt one, a close studio portrait](results/grid_prompt1_close_portrait.png): the base model draws a stranger, 25 epochs shows some resemblance, and from 50 epochs on he is recognizable at once; at 175 epochs the skin turns harsher, the shirt loses its light blue and lettering from the training photos appears, the signs of overtraining.
- [Test prompt two, a winter portrait in a city park](results/grid_prompt2_winter_park.png): a scene the dataset has nothing like. Every picture follows the prompt (coat, scarf, beanie, snow); the early checkpoints lose the face, the late ones keep it, and none brings back a scene from the training photos.
- [Test prompt three, a 3D animated film character](results/grid_prompt3_animated_captain.png): the style check. Early checkpoints give a generic cartoon face, late ones look like him, and none turns into a photograph.
- [The final prompt, base model against the LoRA](results/base_vs_lora.png): one prompt and one seed number; on the left the base model alone draws a stranger, on the right the chosen LoRA draws the man from the 28 photographs, in a scene none of them contains.

**The pick:** the 150-epoch checkpoint, the stage six file with 4200 steps. It has the strongest likeness in the first grid with no copied lettering, keeps his face and obeys the prompt in the winter grid, and follows the style in the third. The choice is subjective; with your own dataset, follow one checkpoint through all three grids before you decide.

[File checksums](SHA256SUMS.txt) · [Previous lecture](https://github.com/FurkanGozukara/Generative-AI-Tools-And-Tecniques-2026-2027-Fall/tree/main/lecture-08)
