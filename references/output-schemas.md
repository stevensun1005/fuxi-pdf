# 成品组织约定

## 两册流程

`study-pack`、`slide-walkthrough` 与 `exam-reference` 使用 [study-and-exam-pack.md](study-and-exam-pack.md)。按请求交付一册或两册，不额外扩张三册套装。逐页册的结构化内容每页包含 `slide_points` 与认领知识点的讲解小节，格式见 [slide-lecture.md](slide-lecture.md)。

## 完整复习包

`final-review` 先说明范围与考试证据，再给课程地图、按讲次和原页顺序的章节、章节回顾与跨主题检索。重要概念解释定义、目的、机制、假设、例子、边界及来源，不只列标题。

课程地图以 `course-map.json` 为结构源，导出 Mermaid 或本地图；表现形式须一致。

`quick-reference` 便于查找定义、符号、条件、公式或框架、用途与来源。人文课程可用论点、案例或比较表替代公式。

`mistakes-and-distinctions` 汇集概念混淆、错误捷径、反例与诊断问题，不编造错误频率。

## 练习卷、模拟卷与样卷详解

题目册只给作答信息，不放答案或泄题引用。答案另册，写推导、关键步骤、可能评分点、常见错误与来源（真题写年份、题号；自编题在考点行写来源讲次与页码）。自编时长/分值标为设计假设；真题年份/题号须核实。有考场公式纸时，答案册每一步按 [公式纸对照详解](formula-sheet-solutions.md) 写成“原公式（标公式纸位置）→ 代入值 → 代入计算”，开头附位置总览表。

模拟卷的题目卷用 [mock-exam.tex](../assets/latex/mock-exam.tex)，详解用 [sheet-solutions.tex](../assets/latex/sheet-solutions.tex)，每题“题目原文框 → 考点 → 解题模板 → 板书 → 答案框 → 易错 → 评分建议（非官方）”。用户交来的样卷/往年卷保留原题号、分值与措辞，逐字抄题，原题号和出处页写在题头。两种流程、命名与 `check_mock_exam.py` 核对见 [mock-exam.md](mock-exam.md)。

## 封面二维码

逐页册、完整复习包各册、summary、notes、练习卷与答案、模拟卷题目卷与详解、样卷详解的封面或第一页各放一个指向本 skill 的小二维码；公式纸、单页 cheatsheet 和考场册不放；用户叫它 cheatsheet、速查纸或公式纸的成品也不放，即使按 summary 模式做。放法与去法见 SKILL.md“封面二维码”。

## 覆盖报告

`coverage.csv` 字段见 SKILL.md。`coverage-report.md` 汇总来源与顺序、真实页数、逐页去向、重点定位、排除理由、引用核验、内容修正、编译与视觉检查及未决问题。

每份交付 PDF 单独记录结果。模板编译、CSV 校验、文字匹配和实际视觉检查不能互相代替。
