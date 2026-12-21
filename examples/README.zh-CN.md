# 示例

[English](README.md) · [中文首页](../README.zh-CN.md) · [英文示例与源稿](english/README.md) · [37 秒英文视频](https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4)

全部取自 MIT OpenCourseWare 公开课程，是独立编写的学习资料，不是官方答案。三个示例：

| 示例 | 成品 | 详细说明 |
| --- | --- | --- |
| MIT 6.033 第 14 讲 | 15 页逐页精讲 + 18 页中英双语详细参考册 | 本页下文 |
| MIT 18.06SC 线性代数 | 单页 cheatsheet（英文为主） | [compact-math/](compact-math/README.md) |
| MIT 18.06SC 线性代数 | 只准带公式的考场公式纸（按主题版、题型版，各有高亮版）+ 6 题模拟卷（学校考卷版式的题目卷 + 对照详解） | [formula-sheet/](formula-sheet/README.md) |

## MIT 6.033 第 14 讲：逐页精讲 + 详细参考册

来源：**Katrina LaCurts，MIT OpenCourseWare，6.033 Computer System Engineering，Spring 2018，Lecture 14: Fault Tolerance: Reliability via Replication**。

覆盖整讲原第 **1-15 页**，以及 [官方配套提纲](https://ocw.mit.edu/courses/6-033-computer-system-engineering-spring-2018/pages/week-8/lecture-14-outline/) 中用于解释标题页的内容。包括封面、错误画面、转场页、正文、总结和许可页，不只截取 RAID 小节。

| 文件 | 内容 |
| --- | --- |
| [demo-slides.pdf](input/demo-slides.pdf) | 15 页全讲公开适配版；原第 9 页厂商图改为明确标注的文字示意 |
| [slide-walkthrough.pdf](output/slide-walkthrough.pdf) | 15 页中文精讲；原页在上，下面像教授讲课一样逐个知识点讲解（共 116 个知识点，全部讲到），配编号、代码框、表格与提示框；保留全部原页关联；第 1 页讲解末尾有指向本 skill 的小二维码 |
| [exam-reference.pdf](output/exam-reference.pdf) | 18 页中英双语详细参考册（标准 Letter）；中文解释与推导后接英文表述及 14 道自编短答，含目录、英文索引和原页定位；供开卷考场查阅，所以不放二维码 |
| [demo-content.json](demo-content.json) | 每一页的中文讲解和结构化排版内容 |
| [exam-content.json](exam-content.json) | 7 个考点的中英内容及代码/表格 |
| [source.json](source.json) | 作者、网址、原文件哈希、全部页码与第 9 页替换说明 |
| [build-report.json](build-report.json) | 实际成品页数、目录定位与预览页 |

两册都用 XeLaTeX 排版。学习册用 A4 页宽与可变页高（最矮为 A4），正文 11 pt，保证原页和完整讲解同页，适合屏幕阅读；它不是标准 A4 打印稿。参考册用固定 Letter 纸张，自然续页，问答不跨页拆开，正文附录 A1–A5（符号与公式、RAID 方案选择、易混概念、英文答题句式、来源对照与许可）。两册的计算都写成按等号对齐的板书，代码框只放代码。

首页预览为精讲原第 12 页（RAID 4）与参考册第 4 页（可用性换算）。

## 七个考点

1. C01：故障模型、识别、检测与限制、处理方式。
2. C02：MTTF、MTTR、可用性公式、单位与手算。
3. C03：磁盘失效、MTBF 的群体统计含义与年龄相关风险。
4. C04：RAID 1 镜像、容量与容错边界。
5. C05：RAID 4、XOR 恢复、专用校验盘瓶颈。
6. C06：RAID 5、分布校验与未改变的单盘容错等级。
7. C07：成本和性能取舍、相关故障、简洁英文回答的组织。

讲解、补充例子和短答是本项目的教育改编，不是真题或官方答案。原页 7、8、10 等标题页会明确说明细节来自官方提纲。提纲中的可用性例子按给定数字复算为 `43200/43210 = 0.99976857`；提纲写的 `.9997` 是粗略记法，保留四位小数应为 `.9998`。

## 原图与公开适配

原第 9 页的 Seagate 厂商规格图明确排除在 OCW 的开放许可外。公开版用独立生成的文字页保留该位置与统计教学内容，不嵌入被排除的图片。其余 14 页保留原图；需要查看未经修改的原件时，使用 [官方完整 PDF](https://ocw.mit.edu/courses/6-033-computer-system-engineering-spring-2018/8eb16d3628bbd77ee7e8471b9871ec09_MIT6_033S18lec14.pdf)。

## 复现

需要 MiKTeX 或 TeX Live 的 `xelatex`（含 xeCJK、unicode-math、tcolorbox、booktabs 等常用宏包），以及根目录 `requirements-dev.txt` 中的 Python 依赖（pypdf、pypdfium2、Pillow）。字体：中文优先 Microsoft YaHei，依次回退 Noto Sans CJK SC、SimSun；逐页精讲的代码用 Consolas（中文注释用 NSimSun）；公式与其余西文字体（Latin Modern、TeX Gyre）随 TeX 发行版提供。字体文件不随仓库分发，全部嵌入生成的 PDF。

```sh
python examples/build_demo.py                     # 两册、预览、inventory、覆盖台账与构建报告
python examples/build_demo.py --walkthrough-only  # 只重建逐页精讲及其预览
```

默认使用仓库中的 15 页公开适配版离线重建。逐页精讲由 `examples/latex_walkthrough.py` 从 `examples/demo-content.json` 生成 `examples/output/slide-walkthrough.tex` 并在临时目录运行两遍 xelatex；参考册由 `examples/latex_exam.py` 从 `examples/exam-content.json` 生成 `examples/output/exam-reference.tex`。两个 `.tex` 文件随仓库提交，可直接编辑后用 xelatex 手动编译。

如从下载的原文件重新生成公开适配版，运行：

```sh
python examples/build_demo.py --source-pdf /path/to/MIT6_033S18lec14.pdf
```

构建器先核对源文件哈希，再生成完整顺序并替换第 9 页。它是固定课程示例构建器，不是自动总结任意课程的 CLI。

```sh
python scripts/validate_coverage.py examples/coverage.csv --inventory examples/inventory.json
```

台账按原第 1-15 页登记：14 页记为 covered，原第 15 页作为许可/出处页记为 administrative 并说明理由；逐页精讲仍保留它。每行同时定位逐页精讲与参考册的概念编号和实际印刷页码。

## 打印与许可

参考册：Letter，100% 实际大小，每面一页；单面 18 张，双面 9 张，沿长边翻转。是否允许携带及页数限制以实际考试规定为准。

6.033 课程公开适配版、讲解、派生 PDF 和预览采用 [CC BY-NC-SA 4.0](../licenses/MIT-OCW-demo-LICENSE.md)；两个 18.06SC 示例同为 CC BY-NC-SA 4.0，见 [18.06SC 许可说明](../licenses/MIT-OCW-math-LICENSE.md)；技能与构建代码仍采用 MIT 许可。
