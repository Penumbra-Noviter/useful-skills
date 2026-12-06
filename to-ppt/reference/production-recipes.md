# 按设计方向的制作配方 + 素材与语言规则

> 本文件是 `SKILL.md` step3 的细则。**先定设计方向**（self-directed / design system / template /
> style transfer），再读对应小节；普通 PPT 请求不要加载 `reference/general-poster.md`。

## 能力开关（按需启用）

- **Page narration (`audio`)**：a page may declare `audio` (path relative to the deck root, or an http(s) URL resolved at export time) for per-page narration. Export injects the media part, `[Content_Types].xml` override, a slide-rels audio relationship, a hidden 1px playback shape, and a root `p:timing` narration sequence (`playFrom(0)`, auto-play), merged with any element-animation timing. After export, confirm the summary's `audioSlides`/`audioParts` match the deck.
- **Boolean-constructed shapes**：for rings, notched cards, hollow forms, or combined arrows, build the custom path with `python3 "<skill-root>/scripts/boolean_path.py" --op <union|combine|intersect|subtract|fragment>` — geometries as JSON on stdin → SVG paths + viewBox for PPTD `shapeName: "custom"` (see `reference/boolean_shapes.md`).

## Replicating a PPT

- Analyze the images to estimate element positions, fonts and sizes, etc., and **replicate 1:1 as closely as possible**.
- For parts that are difficult to make out, use methods such as grid lines and close-up views to improve understanding.
- Replicate simple content in the image with elements; icons may be approximated with icons provided by Font Awesome. For content that cannot be approximated with icons or shapes, such as photos and avatars, use tools such as bash or python to crop and split the original image, then add the resulting image elements to the presentation.

## Editing a PPT

- Convert the user's uploaded pptx file to .pptd format.
- Review the converted pages (structure and key visual details). Read a few key pages individually afterwards.
- Locate the pages to edit, and be careful not to affect parts outside the intended scope.

> Conversion from pptx to pptd is not perfectly lossless. If the user later reports format errors, garbled content, etc., compare against the original pptx and repair the pptd with reference to the comparison.

## Generating a PPT

When generating a PPT, adopt different production approaches for different user [design directions].

### Self-directed design

1. Read the design guide `reference/slides_categories.md`, and read the scenario document corresponding to the user's query.
2. Produce the presentation based on the above.

### Design system

1. Read the general constraints section of the `reference/slides_categories.md` guide, and read the scenario document corresponding to the user's query as the design foundation.
2. Read the specified design system as the presentation style: either the user-provided design scheme, or the matching preset under `reference/design_system/` (search by name / path the user specified; prefer the folder's `design.md` when present). It is strictly forbidden to reference or mix in other design styles.
3. Produce the presentation with reference to the above.
4. Do not auto-pick a preset during self-directed design; only use `reference/design_system/` when a preset is explicitly specified.

### Using a template

1. Convert the user's uploaded pptx file into pptd form.
2. Review the converted pages to understand the template's visual style (color scheme, font style, element characteristics, layout characteristics, content density, etc.).
3. Identify page types; focus on reading special pages such as the cover, summary pages, and section dividers (single-page screenshots, .page files), extracting their page layouts, content structures, reusable components (icons, shapes, smartart, reusable body layout schemes, etc.), and element styles (e.g., whitespace/line/card separators, square/rounded corners, etc.).
4. Produce the presentation using the template.

### Style transfer

1. Analyze the reference file's visual style (color scheme, font style, element characteristics, layout characteristics, content density, etc.), page layouts, content structures, reusable components (icons, shapes, smartart, reusable body layout schemes, etc.), and element styles (e.g., whitespace/line/card separators, square/rounded corners, etc.).
   - If the user provides a style reference URL, do not only read the text content; refer to and learn from the page's visual effect more to help understand the style.
2. Produce the presentation using the reference file's style characteristics. You are encouraged to reuse illustrations, fonts, font-size hierarchies, elements, etc. from the original pdf/url.

## Generating content in other formats

- When the user explicitly asks for an infographic, poster, or a highly visual single-page design, read `reference/general-poster.md` and implement it as a single-page or few-page editable PPTD; when the user only asks for an image, still build it with PPTD first, then output the image via screenshot or rendering. Do not load this reference file for ordinary PPT requests.

## Images and Visual Materials

1. Images are an effective way to enrich a presentation's visual impact. Appropriate images should be used not only on covers and section dividers, but also on body pages to enrich the page, aid understanding, or support decision-making.
2. Images are used to show concrete subjects, explain content, provide evidence, or establish a scene. Logos, icons, decorative textures, and very small thumbnails do not count as substantive imagery.
3. When a page involves products, people, places, buildings, events, cases, interfaces, experimental subjects, or spatial environments, prioritize corresponding real images or screenshots. If real images and screenshots cannot be obtained, generated images may be used instead.
4. Image priority: images provided by the user; images from official websites, official reports, and credible sources; searched images that are directly relevant to the content; images generated for conceptual expression or atmosphere.
5. After deciding which images are needed, complete image search, generation, and downloading in a batch before designing pages around their proportions. Save images in the `media` directory, keep them clear, and never stretch or distort them.
6. Analytical, technical, and academic PPTs should use corresponding evidence images when products, experiments, interfaces, cases, or on-site materials are available. Do not reduce every page to text, color blocks, and shapes.
7. Do not add irrelevant images merely to meet a quantity target. Every image must be directly relevant to the page's conclusion or communication goal.

## Content Guidelines

1. Language style: unless the user explicitly requests otherwise, strictly avoid overly abstract expressions and uncommon metaphors.
   - Do not overuse metaphors, slogans, or abstract jargon such as distribution, an N-step argument, everything at a glance, a closed loop, hands-on practice, verification, deconstruction, second-class citizens, poison pills, or wall clocks.
   - Do not use common AI phrasing such as "not X, but Y," "X is Y," "why / based on what / how," "key takeaway," or "N battlefronts / paths."
   - Do not use overly colloquial expressions such as "where should the ammunition go," "the Nth thing," "can't pick the right one," or "cannot be used as X."
