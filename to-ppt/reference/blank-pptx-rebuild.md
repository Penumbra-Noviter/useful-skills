# Blank-PPTX rebuild 安全路线

> 本文件是 `SKILL.md`「Blank-PPTX rebuild safeguard」的细则。深度重做既有 PPTX（保留内容）前必读：
> 走错路线会产出「能被自家 reader 解析、但 PowerPoint 打不开/提示修复」的文件。

When deeply redesigning an existing PPTX while preserving its content, **do not use a copy-and-overlay workflow**. Do not copy the original PPTX and then delete or cover its shapes with new objects: complex slides may retain stale `timing`, `custDataLst`, `extLst`, group, relationship, or placeholder nodes, causing PowerPoint repair prompts, unreadable content, or duplicated text.

Use this safe route instead:

1. Treat the original PPTX as read-only source material for text, images, and visual reference.
2. Create a genuinely blank PPTX (or a fresh PPTD project) and add new slides and objects from scratch.
3. Rebuild text as explicit text boxes and compare content at `slide → shape → paragraph → run → text` granularity. Do not validate preservation only by shape count or a flattened text list.
4. Reuse source images only by extracting/copying their media bytes into new picture relationships. Do not copy whole slide XML or stale `.rels` files.
5. Keep one centralized design-token palette. Do not mix retained legacy colors with new design colors unless the legacy color is part of an image's intrinsic content.
6. Before delivery, run structural validation, render every slide to PNG, inspect the images, and open the generated PPTX in PowerPoint. A file that can be parsed by a custom reader but cannot open in PowerPoint is not deliverable.
7. If raw OOXML parts are added, removed, or renamed, update `[Content_Types].xml` and all package/slide relationships together. Preserve extension nodes only when intentionally carrying the corresponding part; otherwise omit them from a fresh package.

For a blank-PPTX route using officecli, prefer `officecli create`, `add --type slide`, `add --type shape|picture|connector`, `view screenshot`, and `validate`. For a PPTD route, prefer the normal `pages/` + `media/` project workflow and export only after PPTD validation and visual QA. The original PPTX must remain untouched.
