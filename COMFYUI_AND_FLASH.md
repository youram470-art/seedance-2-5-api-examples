# Seedance 2.5 Flash & ComfyUI Partner Node Workflows (2026)

Practical notes for cutting Seedance 2.5 batch costs by 55–72% and integrating Seedance 2.5 into ComfyUI pipelines.

## 1. Hybrid Flash-to-4K Cost Pipeline
1. Prototype 4–6 prompt iterations on `seedance-2.5-flash` at `480p` (~$0.022/sec, ~2–2.5x faster).
2. Lock camera motion, pacing, and dialogue timing.
3. Render the final approved shot on `seedance-2.5` at `1080p` or native `4k` with `"watermark": false`.

- Interactive estimator: [Seedance 2.5 Flash Speed & Cost Calculator](https://seeddance2.app/seedance-2-5-flash)
- Full Python / Node.js / cURL code generator: [Seedance 2.5 API Playground](https://seeddance2.app/seedance-2-5-api)

## 2. ComfyUI Partner Node Integration
Seedance 2.5 is a cloud-hosted model (no local `.safetensors` weights). You can chain local Flux/Seedream keyframes into ComfyUI Partner API Nodes supporting up to 50 multimodal references (`@img1`, `@vid1`, `@aud1`) and 30-second single-pass generation.

- Full topology & JSON templates: [Seedance 2.5 ComfyUI Workflow Guide (2026)](https://seeddance2.app/blog/seedance-2-5-comfyui-workflow-guide)
- Dialogue lip-sync & 10-track audio reference guide: [Seedance 2.5 Audio, Lip Sync & Watermark Guide](https://seeddance2.app/blog/seedance-2-5-audio-lip-sync-guide)
