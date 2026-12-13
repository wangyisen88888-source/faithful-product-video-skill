---
name: faithful-product-video
description: Generate or plan product videos without altering the product. Use when a product image contains text, calligraphy, a logo, a label, packaging artwork, or fixed proportions that an image/video model must not redraw, rewrite, crop, duplicate, or restyle — for example e-commerce ads, packaging showcases, posters, book covers, signage, and seasonal decorations. Covers read-back confirmation, background-first-then-composite production, prompt templates, and frame-by-frame QC.
---

# Faithful Product Video

Video models are good at scenes and bad at exact text. When the product itself
carries wording, calligraphy, a logo, or artwork, direct generation will
eventually rewrite a character, drop a line, duplicate a banner, or restyle
the packaging. This skill keeps the product pixel-faithful by separating what
the model may invent (the scene) from what it must never touch (the product).

## 1. Lock the original product first

- Identify the **one** original image that defines the product. If two similar
  images exist, ask the user which one is the product instead of guessing.
- Read the text on the original back in full before planning any scene: every
  line, banner, label, logo, and note, character by character. Flag any
  character you are unsure about and let the user confirm it.
- List the parts that must stay unchanged: wording, calligraphy or typeface,
  pattern, decoration, colours, style, and the relative proportions of every
  part. Never enlarge, shrink, or re-proportion one part for layout effect.
- Only cosmetic cleanup of the original is allowed, such as smoothing a
  crease. No redrawing, rewriting, adding, dropping, or cropping content.

## 2. Get approval before you generate

- Describe the proposed scene in plain words: setting, people, camera move,
  duration, aspect ratio, and which parts of the product will move versus stay
  still.
- Wait for explicit approval of both the read-back text and the proposed scene
  before generating anything. Generation is the expensive step; confirmation
  is cheap.

## 3. Prefer background-first-then-composite for text-bearing products

Direct image-to-video generation of a text-bearing product is the highest-risk
route. Default to this order instead:

1. **Generate the scene first** — people, room, lighting, camera — with a
   blank placeholder exactly where the product will go. The placeholder must
   be free of text, calligraphy, pattern, and decoration (for example, blank
   red paper where a couplet will sit, a blank label area on a bottle).
2. **Verify the background on its own** before compositing. Check that no
   copy of the product, no extra text, and no seasonal decoration appears
   outside the place where the product belongs. Models love to add "helpful"
   copies on nearby walls.
3. **Composite the real product** cut directly from the original image, with
   no AI redrawing, at its true size and proportions. Keep wording, pattern,
   and placement exactly as in the original, on the correct surface (for
   example on the door frame, not on the door panel).
4. **Stop retrying direct generation** after it changes the product once.
   Switch to the composite method instead of hoping the next seed behaves.

## 4. Write prompts that protect the product

- State the locked text explicitly, character by character, and name the
  character that models most often drop or merge.
- Say how many copies of each element exist ("exactly one horizontal
  banner"), and give its size relative to a known part ("banner characters
  about the size of one vertical-line character").
- Ban the failure modes you have already seen: no extra copies outside the
  frame, no subtitles or text overlays unless the user asks for them, no
  invented central scroll/panel/label.
- Keep one shot per generation. Splice shots in post; do not ask one
  generation to hold character, product, and plot consistency across cuts.
- Ready-made templates live in `references/prompt-templates.md`.

## 5. Verify frame by frame before you claim it is ready

- Extract frames across the whole clip (start, middle, final hold) and
  compare each one against the original. `scripts/extract_frames.sh` does
  this with ffmpeg; `scripts/check_video.py` reports duration, resolution,
  and frame rate so a "5 second" clip that came back as 10 seconds is caught
  before delivery.
- Count characters one by one in the final hold frame. Check for duplicated
  banners, missing characters, cropped lines, extra decoration outside the
  intended area, and wrong placement.
- Watch the full length: motion must continue to the end. A freeze frame in
  the final seconds is a defect, not a hold.
- Name each defect you find, fix it, and re-check. Present a version as ready
  only after it passes, and say what you checked when you present it.
- The full checklist is in `references/qc-checklist.md`.

## 6. Offer safer alternatives when motion adds risk

- A faithful still image or a short slideshow of the original product, when
  the user mainly needs the product seen clearly.
- Shorter scenes verified one at a time, instead of one long generation.
- A static composite with only camera push/pull motion added, so characters
  never change at all.

## What this skill does not do

- It does not redraw, "improve", or restyle a product to make generation
  easier.
- It does not fabricate usage numbers, reviews, or claims for the product.
- It does not replace the user's approval: read-back first, generate second.
