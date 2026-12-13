# Faithful Product Video

An agent skill for making product videos **without letting the video model
rewrite your product**.

Image and video models are great at scenes and terrible at exact text. Ask one
to animate a product with wording, calligraphy, a logo, or packaging artwork
and it will eventually drop a character, duplicate a banner, crop a line in
half, or quietly restyle the label. For e-commerce ads that is not a cosmetic
problem — the product in the video is no longer the product you sell.

This skill teaches an AI agent a production discipline that keeps the product
pixel-faithful:

> **Also free on Agensi:** [Faithful Product Video on Agensi](https://www.agensi.io/skills/faithful-product-video) — use it through your connected agent, no download needed. This GitHub repository remains the open-source home of the skill (MIT).

1. **Lock the original** — read every character on the product back to the
   user and list what must never change, before planning any scene.
2. **Approve before generating** — scene, camera, and duration are confirmed
   first; generation is the expensive step.
3. **Background first, composite second** — generate the scene with a blank
   placeholder where the product belongs, verify the background is clean,
   then composite the real product cut from the original photo. No AI
   redrawing of the product, ever.
4. **Frame-by-frame QC** — extract frames, count characters one by one in the
   final hold, check duration/resolution/fps, and name every defect before
   calling a version ready.

## Who this is for

- Sellers making short product videos for Douyin/TikTok, Xiaohongshu, Amazon,
  noon, Shopify, or any feed where the exact product matters.
- Anyone whose product carries text: couplets and seasonal decorations,
  packaging and labels, book covers, posters, signage, branded merchandise.
- Agent users (Codex, Claude Code, OpenClaw, and other skill-compatible
  agents) who want repeatable product-video workflows instead of seed lottery.

## Install

Copy this repository into your agent's skills directory, for example:

```bash
git clone https://github.com/wangyisen88888-source/faithful-product-video-skill.git
# then point your agent at the cloned folder, or copy SKILL.md into its
# skills directory according to that agent's documentation
```

The skill itself is a single `SKILL.md` with no runtime dependencies. The
optional helper scripts need `ffmpeg`/`ffprobe` and Python 3.

## Usage

Give your agent the original product photo and a scene idea, for example:

> Use the faithful-product-video skill. This photo is the product. Read all
> the text on it back to me first, then propose a 6-second 9:16 entrance-door
> scene. Do not generate until I approve the read-back and the scene.

The agent should then follow the lock → approve → background → composite → QC
flow in `SKILL.md`, using the templates in `references/prompt-templates.md`
and the checklist in `references/qc-checklist.md`.

## Helper scripts

```bash
# Report duration, resolution, fps, and codecs of a generated clip
python3 scripts/check_video.py path/to/clip.mp4

# Extract QC frames (start / middle / final hold) from a clip
scripts/extract_frames.sh path/to/clip.mp4 qc-frames/
```

## Repository layout

| Path | What it is |
| --- | --- |
| `SKILL.md` | The skill itself: workflow, rules, and failure modes |
| `references/prompt-templates.md` | Copy-ready prompt templates that protect product text |
| `references/qc-checklist.md` | Frame-by-frame acceptance checklist |
| `examples/` | Worked examples (text-bearing decoration, packaging label) |
| `scripts/` | `check_video.py` and `extract_frames.sh` QC helpers |
| `tests/` | Tests for the helper scripts |

## 中文说明

这是一个让 AI Agent 生成产品视频时**不改动产品本身**的 skill。产品图上有
文字、书法、Logo、包装图案时，视频模型很容易写错字、漏字、重复横批、
裁掉半句。这个 skill 的做法是：先逐字读回产品文字并锁定不可改动的部分，
用户确认后再生成；先生成带空白占位符的背景场景，检查干净后，再把原图
直接抠出的产品按原比例合成进去，全程不让 AI 重绘产品；最后逐帧检查
文字、时长和画面，全部通过才交付。适用于对联、包装、书籍、海报等带文字
产品的电商短视频。

## Contributing

Issues and pull requests are welcome, especially real failure cases: a frame
where a model changed the product, and which rule would have caught it. See
`CONTRIBUTING.md`.

## License

MIT — see `LICENSE`.
