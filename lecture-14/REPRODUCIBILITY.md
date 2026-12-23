# Reproducibility record

Written 2026-12-19 14:59 by record.py from the running server http://127.0.0.1:8189 and the files below.

## MODEL

| file | folder | size | used by |
|---|---|---|---|
| ace_1.5_vae.safetensors | vae | 0.34 GB | 07_Music |
| acestep_v1.5_turbo.safetensors | diffusion_models | 4.79 GB | 07_Music |
| minimax_h3_audio_vae_fp32.safetensors | vae | 0.61 GB | 05_Shots, 08_Region_Repair, 09_Timed_Guide |
| minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors | loras | 1.96 GB | 05_Shots, 08_Region_Repair |
| minimax_h3_fl2va_pruned_int8_convrot.safetensors | diffusion_models | 20.97 GB | 05_Shots, 08_Region_Repair |
| minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors | model_patches | 2.30 GB | 08_Region_Repair |
| minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors | loras | 1.96 GB | 09_Timed_Guide |
| minimax_h3_ref2va_pruned_int8_convrot.safetensors | diffusion_models | 20.97 GB | 09_Timed_Guide |
| minimax_h3_video_vae_int8_convrot.safetensors | vae | 2.81 GB | 05_Shots, 08_Region_Repair, 09_Timed_Guide |
| qwen3.5_9b_w4a8_gptq.safetensors | text_encoders | 7.34 GB | 01_Script |
| qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors | text_encoders | 15.69 GB | 05_Shots, 08_Region_Repair, 09_Timed_Guide |
| qwen3vl_8b.safetensors | text_encoders | 9.35 GB | 02_Anchor, 03_Scenes, 04_Scenes_Recipe_B |
| qwen_0.6b_ace15.safetensors | text_encoders | 1.19 GB | 07_Music |
| qwen_1.7b_ace15.safetensors | text_encoders | 3.71 GB | 07_Music |
| qwen_image_2.1_int8_convrot.safetensors | diffusion_models | 7.26 GB | 02_Anchor, 03_Scenes, 04_Scenes_Recipe_B |
| qwen_image_2.1_vae_bf16.safetensors | vae | 0.68 GB | 02_Anchor, 03_Scenes, 04_Scenes_Recipe_B |
| sam3.1_multiplex_fp16.safetensors | checkpoints | 1.75 GB | 08_Region_Repair |

Sources and download links: MODELS.md.

## WORKFLOW

- `01_Script.json`
- `02_Anchor.json`
- `03_Scenes.json`
- `04_Scenes_Recipe_B.json`
- `05_Shots.json`
- `06_Voice.json`
- `07_Music.json`
- `08_Region_Repair.json`
- `09_Timed_Guide.json`

| node pack | version | git commit | nodes used |
|---|---|---|---|
| comfy-core (ComfyUI) | 0.49.0 | | all other nodes |
| comfyui_fill-chatterbox | 1.0.5 | f7d7a16 | FL_ChatterboxTTS |

## PARAMS

| workflow | node | type | setting | value |
|---|---|---|---|---|
| 01_Script | 2 | TextGenerateV2 | sampling_mode | off |
| 02_Anchor | 5 | EmptyLatentImage | width | 896 |
| 02_Anchor | 5 | EmptyLatentImage | height | 1152 |
| 02_Anchor | 5 | EmptyLatentImage | batch_size | 1 |
| 02_Anchor | 6 | KSampler | seed | 1419 |
| 02_Anchor | 6 | KSampler | steps | 25 |
| 02_Anchor | 6 | KSampler | cfg | 1.0 |
| 02_Anchor | 6 | KSampler | sampler_name | euler |
| 02_Anchor | 6 | KSampler | scheduler | simple |
| 03_Scenes | 10 | EmptyLatentImage | width | 1344 |
| 03_Scenes | 10 | EmptyLatentImage | height | 768 |
| 03_Scenes | 10 | EmptyLatentImage | batch_size | 4 |
| 03_Scenes | 102 | KSampler | seed | 1432 |
| 03_Scenes | 102 | KSampler | steps | 25 |
| 03_Scenes | 102 | KSampler | cfg | 1.0 |
| 03_Scenes | 102 | KSampler | sampler_name | euler |
| 03_Scenes | 102 | KSampler | scheduler | simple |
| 03_Scenes | 202 | KSampler | seed | 1436 |
| 03_Scenes | 202 | KSampler | steps | 25 |
| 03_Scenes | 202 | KSampler | cfg | 1.0 |
| 03_Scenes | 202 | KSampler | sampler_name | euler |
| 03_Scenes | 202 | KSampler | scheduler | simple |
| 03_Scenes | 302 | KSampler | seed | 1436 |
| 03_Scenes | 302 | KSampler | steps | 25 |
| 03_Scenes | 302 | KSampler | cfg | 1.0 |
| 03_Scenes | 302 | KSampler | sampler_name | euler |
| 03_Scenes | 302 | KSampler | scheduler | simple |
| 04_Scenes_Recipe_B | 10 | EmptyLatentImage | width | 1344 |
| 04_Scenes_Recipe_B | 10 | EmptyLatentImage | height | 768 |
| 04_Scenes_Recipe_B | 10 | EmptyLatentImage | batch_size | 4 |
| 04_Scenes_Recipe_B | 102 | KSampler | seed | 1432 |
| 04_Scenes_Recipe_B | 102 | KSampler | steps | 12 |
| 04_Scenes_Recipe_B | 102 | KSampler | cfg | 1.0 |
| 04_Scenes_Recipe_B | 102 | KSampler | sampler_name | euler |
| 04_Scenes_Recipe_B | 102 | KSampler | scheduler | simple |
| 04_Scenes_Recipe_B | 202 | KSampler | seed | 1436 |
| 04_Scenes_Recipe_B | 202 | KSampler | steps | 12 |
| 04_Scenes_Recipe_B | 202 | KSampler | cfg | 1.0 |
| 04_Scenes_Recipe_B | 202 | KSampler | sampler_name | euler |
| 04_Scenes_Recipe_B | 202 | KSampler | scheduler | simple |
| 04_Scenes_Recipe_B | 302 | KSampler | seed | 1436 |
| 04_Scenes_Recipe_B | 302 | KSampler | steps | 12 |
| 04_Scenes_Recipe_B | 302 | KSampler | cfg | 1.0 |
| 04_Scenes_Recipe_B | 302 | KSampler | sampler_name | euler |
| 04_Scenes_Recipe_B | 302 | KSampler | scheduler | simple |
| 05_Shots | 16 | KSamplerSelect | sampler_name | res_multistep |
| 05_Shots | 17 | BasicScheduler | scheduler | simple |
| 05_Shots | 17 | BasicScheduler | steps | 8 |
| 05_Shots | 102 | MiniMaxH3ImageToVideo | width | 1344 |
| 05_Shots | 102 | MiniMaxH3ImageToVideo | height | 768 |
| 05_Shots | 102 | MiniMaxH3ImageToVideo | length | 124 |
| 05_Shots | 103 | RandomNoise | noise_seed | 1441 |
| 05_Shots | 202 | MiniMaxH3ImageToVideo | width | 1344 |
| 05_Shots | 202 | MiniMaxH3ImageToVideo | height | 768 |
| 05_Shots | 202 | MiniMaxH3ImageToVideo | length | 124 |
| 05_Shots | 203 | RandomNoise | noise_seed | 1441 |
| 05_Shots | 302 | MiniMaxH3ImageToVideo | width | 1344 |
| 05_Shots | 302 | MiniMaxH3ImageToVideo | height | 768 |
| 05_Shots | 302 | MiniMaxH3ImageToVideo | length | 124 |
| 05_Shots | 303 | RandomNoise | noise_seed | 1442 |
| 06_Voice | 10 | FL_ChatterboxTTS | exaggeration | 0.5 |
| 06_Voice | 10 | FL_ChatterboxTTS | cfg_weight | 0.5 |
| 06_Voice | 10 | FL_ChatterboxTTS | temperature | 0.8 |
| 06_Voice | 10 | FL_ChatterboxTTS | seed | 22 |
| 06_Voice | 20 | FL_ChatterboxTTS | exaggeration | 0.5 |
| 06_Voice | 20 | FL_ChatterboxTTS | cfg_weight | 0.5 |
| 06_Voice | 20 | FL_ChatterboxTTS | temperature | 0.8 |
| 06_Voice | 20 | FL_ChatterboxTTS | seed | 22 |
| 06_Voice | 30 | FL_ChatterboxTTS | exaggeration | 0.5 |
| 06_Voice | 30 | FL_ChatterboxTTS | cfg_weight | 0.5 |
| 06_Voice | 30 | FL_ChatterboxTTS | temperature | 0.8 |
| 06_Voice | 30 | FL_ChatterboxTTS | seed | 22 |
| 07_Music | 4 | ModelSamplingAuraFlow | shift | 3.0 |
| 07_Music | 5 | TextEncodeAceStepAudio1.5 | seed | 1461 |
| 07_Music | 5 | TextEncodeAceStepAudio1.5 | temperature | 0.85 |
| 07_Music | 7 | EmptyAceStep1.5LatentAudio | batch_size | 1 |
| 07_Music | 8 | KSampler | seed | 1461 |
| 07_Music | 8 | KSampler | steps | 8 |
| 07_Music | 8 | KSampler | cfg | 1.0 |
| 07_Music | 8 | KSampler | sampler_name | euler |
| 07_Music | 8 | KSampler | scheduler | simple |
| 08_Region_Repair | 8 | GrowMask | expand | 16 |
| 08_Region_Repair | 16 | KSamplerSelect | sampler_name | res_multistep |
| 08_Region_Repair | 17 | BasicScheduler | scheduler | simple |
| 08_Region_Repair | 17 | BasicScheduler | steps | 8 |
| 08_Region_Repair | 19 | MiniMaxH3FunControlNetApply | strength | 1.0 |
| 08_Region_Repair | 20 | MiniMaxH3ImageToVideo | width | 1344 |
| 08_Region_Repair | 20 | MiniMaxH3ImageToVideo | height | 768 |
| 08_Region_Repair | 20 | MiniMaxH3ImageToVideo | length | 124 |
| 08_Region_Repair | 23 | RandomNoise | noise_seed | 1492 |
| 08_Region_Repair | 30 | ImageFromBatch | length | 1 |
| 08_Region_Repair | 31 | ImageFromBatch | length | 1 |
| 09_Timed_Guide | 3 | MiniMaxH3ReferenceToVideo | width | 1344 |
| 09_Timed_Guide | 3 | MiniMaxH3ReferenceToVideo | height | 768 |
| 09_Timed_Guide | 3 | MiniMaxH3ReferenceToVideo | length | 124 |
| 09_Timed_Guide | 4 | MiniMaxH3AddGuide | frame_idx | 72 |
| 09_Timed_Guide | 16 | KSamplerSelect | sampler_name | res_multistep |
| 09_Timed_Guide | 17 | BasicScheduler | scheduler | simple |
| 09_Timed_Guide | 17 | BasicScheduler | steps | 4 |
| 09_Timed_Guide | 41 | ImageFromBatch | length | 1 |
| 09_Timed_Guide | 42 | ImageFromBatch | length | 1 |
| 09_Timed_Guide | 103 | RandomNoise | noise_seed | 1501 |
| 09_Timed_Guide | 203 | RandomNoise | noise_seed | 1501 |

## SOFTWARE

- ComfyUI 0.49.0, frontend 1.62.3, templates 0.11.142
- Python 3.12.10, PyTorch 2.14.0+cu130
- Launch flags: `--port 8189 --enable-manager --reserve-vram 3 --disable-auto-launch` (no attention flag: PyTorch's built-in attention)

## HARDWARE

- 0 NVIDIA GeForce RTX 5090, 31.8 GB VRAM, driver 617.42
- 96 GB system RAM, win32

## ENVIRONMENT

- ComfyUI-Manager snapshot: `ComfyUI_Week01\user\__manager\snapshots\2026-12-19_14-59-17_snapshot.json`

## DATA

- Nothing was trained in this lecture; inputs are the brief, the anchor prompt and the Lecture 12 voice sample (your own recording).

## MEASURE

| run | models | seed | seconds | peak VRAM MB | outcome |
|---|---|---|---|---|---|
| 1 | qwen_image_2.1_int8_convrot | 1419 | 7.59 | 21138 | success |
| 2 | qwen_image_2.1_int8_convrot | 1432 | 112.39 | 32113 | success |
| 3 | qwen_image_2.1_int8_convrot | 1432 | 50.75 | 32052 | success |
| 4 | minimax_h3_fl2va_pruned_int8_convrot | 1441 | 431.05 | 31701 | success |
| 5 | (no diffusion model) | 22 | 6.09 | 5743 | success |
| 6 | acestep_v1.5_turbo | 1461 | 4.9 | 16371 | success |
| 7 | qwen_image_2.1_int8_convrot | 1432 | 31.3 | 31876 | success |
| 8 | minimax_h3_fl2va_pruned_int8_convrot | 1441 | 150.84 | 31681 | success |
| 9 | sam3.1_multiplex_fp16 + minimax_h3_fl2va_pruned_int8_convrot | 1492 | 15.78 | 31726 | success |
| 10 | sam3.1_multiplex_fp16 + minimax_h3_fl2va_pruned_int8_convrot | 631815917901811 | 187.29 | 31701 | success |
| 11 | minimax_h3_ref2va_pruned_int8_convrot | 1501 | 164.19 | 31726 | success |
| 12 | sam3.1_multiplex_fp16 + minimax_h3_fl2va_pruned_int8_convrot | 1492 | 13.35 | 9155 | success |
| 13 | sam3.1_multiplex_fp16 + minimax_h3_fl2va_pruned_int8_convrot | 999048881635241 | 187.44 | 31675 | success |
| 14 | minimax_h3_ref2va_pruned_int8_convrot | 1501 | 159.47 | 31657 | success |
| 15 | sam3.1_multiplex_fp16 + minimax_h3_fl2va_pruned_int8_convrot | 1492 | 12.6 | 9092 | success |
| 16 | sam3.1_multiplex_fp16 + minimax_h3_fl2va_pruned_int8_convrot | 237723827488054 | 184.12 | 31676 | success |
| 17 | minimax_h3_ref2va_pruned_int8_convrot | 1501 | 158.53 | 31720 | success |
| 18 | minimax_h3_ref2va_pruned_int8_convrot | 1102 | 1275.58 | 31687 | success |
