# Models for Lecture 13

Each path starts inside `ComfyUI/models/`. Download the files for the graphs you plan to run. Keep the subfolders and filenames, refresh with **R** and check the loaders. The model files stay outside this ZIP. Viewing the three starting objects and inspecting the exported GLBs requires no model downloads.

## 03, 04 and 07 · Single photo or lantern

- [diffusion_models/pixal3d_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Pixal3D/resolve/main/diffusion_models/pixal3d_int8_convrot.safetensors) · 5,584,555,824 bytes
- [clip_vision/dino_v3_L_naf_fp32.safetensors](https://huggingface.co/Comfy-Org/Pixal3D/resolve/main/clip_vision/dino_v3_L_naf_fp32.safetensors) · 1,215,214,176 bytes
- [vae/trellis_2_shape_vae_bf16.safetensors](https://huggingface.co/Comfy-Org/Pixal3D/resolve/main/vae/trellis_2_shape_vae_bf16.safetensors) · 1,095,844,024 bytes
- [vae/trellis_2_texture_vae_bf16.safetensors](https://huggingface.co/Comfy-Org/Pixal3D/resolve/main/vae/trellis_2_texture_vae_bf16.safetensors) · 948,461,364 bytes
- [geometry_estimation/moge_2_vitl_normal_fp16.safetensors](https://huggingface.co/Comfy-Org/MoGe/resolve/main/geometry_estimation/moge_2_vitl_normal_fp16.safetensors) · 661,859,924 bytes
- [background_removal/birefnet.safetensors](https://huggingface.co/Comfy-Org/BiRefNet/resolve/main/background_removal/birefnet.safetensors) · 444,473,596 bytes

## 05, 06 and 08 · Multiple views

Reuse DINOv3, both TRELLIS.2 VAEs and BiRefNet from the first group. Select this separate multiview model.

- [diffusion_models/pixal3d_multiview_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Pixal3D/resolve/main/diffusion_models/pixal3d_multiview_int8_convrot.safetensors) · 5,584,555,824 bytes

## 09 Qwen and 15 · Generate the intermediate PNGs

Workflow 15 uses the Lecture 3 name **qwen3vl_8b.safetensors**. The lecture used the same encoder bytes as **qwen3vl_8b_int8_convrot.safetensors** in workflow 09. If you have the long name, select it in the CLIP loader in 15. One copy is enough.

- [diffusion_models/qwen_image_2.1_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/9a44dbdb47cefd046be9c0a13476192f34c8db8e/diffusion_models/qwen_image_2.1_int8_convrot.safetensors)
- [text_encoders/qwen3vl_8b_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/9a44dbdb47cefd046be9c0a13476192f34c8db8e/text_encoders/qwen3vl_8b_int8_convrot.safetensors)
- [vae/qwen_image_2.1_vae_bf16.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/9a44dbdb47cefd046be9c0a13476192f34c8db8e/vae/qwen_image_2.1_vae_bf16.safetensors)

## 22 and 23 · Pose and depth maps

- [checkpoints/sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) · 1,916,645,792 bytes
- [geometry_estimation/depth_anything_3_mono_large.safetensors](https://huggingface.co/Comfy-Org/Depth-Anything-3/resolve/main/geometry_estimation/depth_anything_3_mono_large.safetensors) · 1,336,748,056 bytes

## 23 · MiniMax H3 with Union v1

Keep the two map models installed. The reference graph uses the audio VAE even though the comparison clips are silent.

- [model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) · 2,296,635,360 bytes
- [diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors)
- [loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors)
- [text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors)
- [vae/minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors)
- [vae/minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors)
