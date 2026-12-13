# Frame-by-frame QC checklist

Run this before presenting any generated product video as ready. Extract
frames first:

```bash
python3 scripts/check_video.py clip.mp4
scripts/extract_frames.sh clip.mp4 qc-frames/
```

## File-level checks

- [ ] Duration matches the request (a "5 second" clip that returned as
      10 seconds fails here, before anyone watches it).
- [ ] Aspect ratio and resolution match the request (e.g. 9:16, 720×1280).
- [ ] Frame rate matches the request (e.g. 24 fps).
- [ ] No subtitles or text overlays, unless the user explicitly asked.

## Product fidelity (compare against the original, frame by frame)

- [ ] Every line of product text is complete: count characters one by one,
      especially in the final hold frame.
- [ ] The character models most often drop is present.
- [ ] Exactly one banner/label/emblem of each kind — no duplicates.
- [ ] Banner size is at its original proportion relative to the lines, not
      enlarged to fill the frame.
- [ ] Calligraphy/typeface, pattern, decoration, and colours match the
      original; nothing looks re-typeset or printed when the original is
      hand-drawn.
- [ ] The whole product set is shown complete, never cropped in half.
- [ ] Placement is on the correct surface (frame post, not door panel;
      label area, not floating beside the bottle).

## Scene cleanliness

- [ ] No extra copies of the product on walls, shelves, or background.
- [ ] No seasonal or thematic decoration outside the intended area that was
      not in the approved scene.
- [ ] Each person appears exactly once; faces, hairstyles, ages, and clothing
      colours match the reference portraits.
- [ ] No readable invented documents, scores, prices, or signs.

## Motion

- [ ] Motion continues to the end; the final seconds are a living hold, not a
      freeze frame of the composite.
- [ ] Hands place the product top to bottom without covering or distorting it.
- [ ] Camera move matches the approved scene (push-in / pull-back / pan).

## Delivery

- [ ] Name every defect found during QC and what was done about it.
- [ ] State what was checked when presenting the version as ready.
- [ ] If a check could not be performed (for example, dialogue accent), say
      so and ask the user to verify that part.
