# Prompt templates that protect product text

Fill in the brackets. Keep the locked-text block verbatim in every prompt for
the same product; consistency across shots comes from repeating the lock, not
from hoping the model remembers.

## 1. Locked-text block (prepend to every generation prompt)

```text
PRODUCT LOCK — do not modify the product in any way.
The product text is exactly:
- Line 1: [characters, one by one, e.g. 三、阳、开、泰、迎、新、岁 — 7 characters]
- Line 2: [characters, one by one]
- Banner: [characters] — exactly ONE banner, character size about the same
  as one character in Line 1, at its original short proportion.
- Centre emblem: [character / logo description]
Preserve the original calligraphy/typeface, pattern, decoration, colours,
style, and the relative proportions of every part. Do not redraw, rewrite,
add, drop, crop, duplicate, or restyle any part. Only smooth creases.
No subtitles, no text overlays, no extra copies of the product anywhere in
the frame.
```

Name the character models most often drop. If a line has 7 characters, say
"7 characters" and list them separated — models merge and drop characters
far less often when the count is explicit.

## 2. Background scene with blank placeholder (composite route)

```text
[Aspect ratio, duration, style.] [Setting and lighting.]
[People and action, if any.]
Where the product belongs ([exact surface, e.g. on the door frame posts, not
on the door panel]), show only blank [colour] placeholders with no text, no
calligraphy, no pattern, and no decoration.
The walls and background outside [the frame / the shelf / the table] are
plain and clean: no copies of the product, no extra text, no seasonal
decoration, no hanging ornaments.
Camera: [slow push-in / gentle pull-back / slight handheld].
No subtitles or text overlays.
```

Verify this background on its own before compositing. If extra product copies
or decoration appear outside the placeholder area, regenerate the background —
do not composite over a dirty scene.

## 3. Direct generation (only when the product has no exact text to protect)

```text
[PRODUCT LOCK block]
Scene: [setting, people, action].
The complete product set is shown whole, never cropped. [Which parts are
already in place, which single part a hand places, top to bottom.]
Camera pulls back to a wide hold showing the whole set for the final
[2] seconds, with motion continuing to the end — no freeze frame.
[Aspect ratio, duration, resolution, frame rate, sound.]
```

If one direct generation changes the product, stop and switch to template 2.
A second seed is not a fix.

## 4. Character-consistency note (people in the scene)

```text
The people must match the reference portraits exactly: same faces, hairstyles,
ages, body proportions, and fixed clothing colours. Do not swap actors, do
not add main characters, and show each person exactly once — no duplicate or
over-the-shoulder copy of the same person.
```

## 5. Negative prompt (avoid list)

```text
Avoid: changed or missing characters, duplicated banner, extra product
copies, decoration outside the intended area, cropped product, subtitles,
text overlays, watermark, freeze frame at the end, extra people, duplicate
person, readable scores/documents that were not in the original.
```
