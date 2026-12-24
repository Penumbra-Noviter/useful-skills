# Review workspace · student-facing files

Use this layout for new file-backed courses. Keep each skill independently installable. Resolve course links relative to the file containing them. Resolve skill instructions from the installed skill. Follow existing course naming and the selected language. The Chinese example shows destinations, not a scaffold to create.

~~~text
README.md
lesson/01-专题名.md
reference/公式速查.md
reference/术语表.md
reference/原始资料/
reference/_assets/
test/题目索引.md
test/错题本.md
test/真题/
test/练习/
test/解答/
~~~

1. **Resume first.** Read the existing home, topics, index and relevant state. Reuse the same files when switching skills. Keep legacy layouts usable in place. Require a separate migration request before moving, deleting or renaming existing work. Preserve user edits, existing IDs and unrelated files. Never treat an unrelated README as a course home.
2. **Start at README.md.** Keep the goal, exam scope, priorities, constraints and preferences concise. Put direct links to available quick reference, question index and mistakes above one topic table. Use the teacher's focus order when supplied. Distinguish source coverage from demonstrated mastery. Leave mastery unknown until a response or assessment supports it. Show missing topics as plain text. Add links only when targets exist. Fold source lists and background below the table.
3. **Learn in lesson/.** Assign stable two-digit minimum topic numbers, independent of textbook chapter IDs. Keep one main Markdown note per topic. Update it in place. Include source locations, the core question, conclusions with conditions and units, reasoning or intuition, common mistakes and related exercises. Link optional interactive or printable companions. Reuse the topic number on later visits. Never split a topic into separate chapter, special-topic and session-note trees.
4. **Look up in reference/.** Maintain one concise formula or practical quick reference and one glossary as needed. File new local materials by descriptive name under 原始资料/. Keep already-bound external originals in place. Store shared styles, widgets and technical data in _assets/. On new evidence update the relevant note, reference and home together. Preserve source links, uncertainty and conflicts.
5. **Practise in test/.** Maintain a single topic-grouped question index with stable ID, link to prompt or original paper, available score, attempt status and error tag. Count each ID once. Reuse topic anchors such as t01 from the home and lesson. Keep papers in 真题/, exercises and mocks in 练习/, solutions separately in 解答/. Record cause, correction and retry in one 错题本.md. Keep unattempted answers out of student navigation. Respect all grading and answer-release rules.
6. **Finish small.** Create files and folders only for real content. Keep the three named directories as the only new top-level learning directories. Preserve administrative files. Skip per-session logs, placeholder trees and duplicate progress tables. Verify relative links and anchors, formulas, source references and topic counts. Repeat the update without duplicating a topic, question or review entry. Return the home and the specific changed entry.

## Home example

~~~md
# 课程名 · 复习
目标与范围用一句话说明。

[公式速查](reference/公式速查.md) · [题目索引](test/题目索引.md) · [错题本](test/错题本.md)

| 专题 | 资料情况 | 练习 | 掌握情况 |
|---|---|---|---|
| [01 专题名](lesson/01-专题名.md) | 已核对讲义 | [2 题](test/题目索引.md#t01) | — |
| 02 下一专题 | 缺课堂例题 | — | — |
~~~

Adapt the example to actual evidence. In English use Quick-reference.md, Glossary.md, Sources/, Questions.md, Mistakes.md, Papers/, Practice/ and Solutions/ in the same parents. For bilingual courses keep a single set of paths. Never translate machine paths.
