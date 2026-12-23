# Models for Lecture 14

Each path starts inside `ComfyUI/models/`. Lecture 14 adds one new file, the script model. Every other file comes from an earlier lecture; reuse your copy if you already have it. Compare a downloaded file with its SHA-256 (`certutil -hashfile <file> SHA256` in a Command Prompt) to confirm it is the same file. Keep the subfolders and filenames, press **R** in ComfyUI and check each loader. The model files stay outside this ZIP.

## New in this lecture

### 01 Script · Qwen3.5 9B

- [text_encoders/qwen3.5_9b_w4a8_gptq.safetensors](https://huggingface.co/Comfy-Org/Qwen3.5/resolve/main/text_encoders/qwen3.5_9b_w4a8_gptq.safetensors) · 7,343,591,088 bytes · SHA-256 `4cc6a1543ad2061806da46f35f90cadb4801dcba246c44782cf42ec0feb6407c`

## Reused from earlier lectures

### 02 Anchor, 03 Scenes and 04 Scenes Recipe B · Qwen Image 2.1 (Lecture 3)

- [diffusion_models/qwen_image_2.1_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/9a44dbdb47cefd046be9c0a13476192f34c8db8e/diffusion_models/qwen_image_2.1_int8_convrot.safetensors) · 7,256,783,064 bytes · SHA-256 `cb74113cb03faecd79611b01fd7fd642f0aa60d6f0b95086abee214d75eaa57d`
- text_encoders/qwen3vl_8b.safetensors · 9,350,798,360 bytes. This is the Lecture 3 name of [qwen3vl_8b_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/9a44dbdb47cefd046be9c0a13476192f34c8db8e/text_encoders/qwen3vl_8b_int8_convrot.safetensors). If you have only the long name, select it in the CLIP loader. · SHA-256 `8bfd0f6e12abf2d2d697ecc888e5e90b0d6741d6708f05799f53afa560452e8f`
- [vae/qwen_image_2.1_vae_bf16.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/9a44dbdb47cefd046be9c0a13476192f34c8db8e/vae/qwen_image_2.1_vae_bf16.safetensors) · 675,509,688 bytes · SHA-256 `bb21f7473051e1ac368515dd3f2e15cd44d7a11748ee8823e1ddca3e4876b7c9`

### 05 Shots · MiniMax H3 image to video (Lecture 10)

- [diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) · 20,970,379,616 bytes · SHA-256 `e889202c41dafb67b10d67b97f0d8541508036a6090af23425a5c2615d03c47a`
- [loras/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors) · 1,956,193,000 bytes · SHA-256 `2339acdf19bfe123f46b971ea35d367a84adb85de43627e1eceafa5a5b2b111e`
- [text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) · 15,687,142,551 bytes · SHA-256 `35a88d51044231fe332301d7a62aa81e3f2cba62febeb446e2c1e3e0ef76f2c6`
- [vae/minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) · 2,811,065,184 bytes · SHA-256 `52a2c8c73583c86e4f41cdcce3a6ad0ea562987bc0bf3d60a0cef5f5c8e60c0e`
- [vae/minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) · 605,254,808 bytes · SHA-256 `8e505d95dd1561d47abd43d4238fd40d9bb1ae9e147ed0a4cba778d76ae4db48`

### 06 Voice · Chatterbox (Lecture 12)

Workflow 06 uses the Chatterbox custom node from Lecture 12. It downloads its own model files the first time it runs. Your voice sample goes in `ComfyUI/input/`; see the README.

### 07 Music · ACE-Step 1.5 (Lecture 12)

- [diffusion_models/acestep_v1.5_turbo.safetensors](https://huggingface.co/Comfy-Org/ace_step_1.5_ComfyUI_files/resolve/main/split_files/diffusion_models/acestep_v1.5_turbo.safetensors) · 4,787,825,604 bytes · SHA-256 `3f6e0797fad420a39bd33979eb6e840e30989e34a3794e843d23b60ec6e422d7`
- [text_encoders/qwen_0.6b_ace15.safetensors](https://huggingface.co/Comfy-Org/ace_step_1.5_ComfyUI_files/resolve/main/split_files/text_encoders/qwen_0.6b_ace15.safetensors) · 1,191,588,248 bytes · SHA-256 `fd4590c82153b8ddb67e15a2e7aaa8afa8b83a858c8a9b82a4831063156aa7a7`
- [text_encoders/qwen_1.7b_ace15.safetensors](https://huggingface.co/Comfy-Org/ace_step_1.5_ComfyUI_files/resolve/main/split_files/text_encoders/qwen_1.7b_ace15.safetensors) · 3,708,523,360 bytes · SHA-256 `ed63e9247d1f55f3ace04fa11e95b085fc82d459c82c5626f0b2e37b91ebd710`
- [vae/ace_1.5_vae.safetensors](https://huggingface.co/Comfy-Org/ace_step_1.5_ComfyUI_files/resolve/main/split_files/vae/ace_1.5_vae.safetensors) · 337,431,732 bytes · SHA-256 `6de92e3a862acd287e08b024ac90f0783a8635451b728721a33ff03565bcb2bb`

### 08 Region Repair · SAM 3.1 (Lecture 5) and the H3 Fun ControlNet (Lecture 13)

Reuse every file from 05 Shots, then add:

- [checkpoints/sam3.1_multiplex_fp16.safetensors](https://huggingface.co/Comfy-Org/sam3.1/resolve/7bb8374780a725b4353ed31f3a9395c9742b5621/checkpoints/sam3.1_multiplex_fp16.safetensors) · 1,745,546,848 bytes · SHA-256 `9ba99c92703c2e8b4f47de2d34a539bb8e18923049e238b780d70dbe6368eb03`
- [model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) · 2,296,635,360 bytes · SHA-256 `9c645c0a308c8af361efd43b409710f6f8fec0db297c29503e141a84991fed0c`

### 09 Timed Guide · H3 reference to video (Lecture 13)

Reuse the text encoder and both VAEs from 05 Shots, then add:

- [diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) · 20,970,379,616 bytes · SHA-256 `9255f52b6677845ad238f20dfaafa94727053694127ab7f255c048f0f9365779`
- [loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors) · 1,956,193,000 bytes · SHA-256 `5b9ab5ade15d0775676d01a907268a69a1468dc6033b3b0d3ded5502f3ebb84c`
