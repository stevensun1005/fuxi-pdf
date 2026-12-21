# 紧凑型数学 Cheatsheet：线性代数前半段

[English guide](../english/README.md) · [English-only cheat sheet](../english/cheatsheet.pdf)

[单页 PDF](cheatsheet.pdf) · [可编辑 XeLaTeX 源稿](cheatsheet.tex) · [英文为主预览](preview-english.png) · [来源清单](sources.json) · [逐页覆盖台账](coverage.csv) · [核验记录](validation.md)

此示例已明确选择一页、英文为主；新的制作任务若未明确语言偏好，skill 会先问，不直接照搬此示例。与仓库中多页的计算机系统详细考场册分开，这份示例展示真正的**一页紧凑公式纸**：Letter 横向、四栏、四周 3.75 mm 边距、黑蓝红三色、20 个检索小节。英文标题、定义、条件、步骤与答题提示优先，仅在相容性、选基、最小二乘几何和 Gram–Schmidt 处补 4 段中文短注。没有底部页脚、封面、独立目录或额外背面；必要署名与许可压成页顶一行，打印说明放在本文件。

版式与 [examples/formula-sheet](../formula-sheet/README.md) 统一：黑色是解释，蓝色只用于核心公式和定义，红色是公式的前提条件（与它管辖的公式写在同一行，如 `A,B invertible: (AB)^{-1}=B^{-1}A^{-1}`）和 `Watch:` 易错提醒。本页的蓝色（#1F5FBF）比 formula-sheet 浅、红色（#9A0018）比它深，黑白打印时三种墨色分成三档灰（亮度约 0 / 49 / 87）：蓝色核心公式明显浅于黑色正文；红色条件与黑色接近，靠“条件: 公式”的冒号结构和粗体 `Watch:` 标签识别。凡带等号的关系都单独成行，不挂在句尾；关键分式用 `\dfrac`。每个小节标题右侧是不可断开的来源标记，如 `[S08 p1–2; S09 p1–3]`；标题太长放不下时，来源标记移到标题下细线的右端。

## 真实课程与范围

来源是 **MIT OpenCourseWare 18.06SC Linear Algebra, Fall 2011，Gilbert Strang** 的公开 lecture summaries。按[官方资源索引](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/resource-index/)的顺序，选 Unit I 全部 14 份摘要（含 overview 和 Exam 1 review），以及 Unit II 前 7 份，截止 *Cramer's Rule, Inverse Matrix and Volume*。共 **21 份、85 个 PDF 页面**，其中 21 页是课程署名/许可页。

这是“接近半学期主题范围”的演示，不按日历周数精确对半，也不是官方期中考试范围。行列式性质讲义开头明确以课程中点作为过渡；本示例纳入紧接其后的展开与体积两讲以形成完整模块。未覆盖特征值、对角化、微分方程矩阵法、SVD 等后续专题。

单页内容：方程三种视角、矩阵乘法与转置/逆、消元矩阵 E₂₁ 与 L、乘数 ℓᵢⱼ = 待消元素/主元、PA=LU 与 LDU（无换行且主元非零）、成本、可逆等价条件与二阶逆、子空间判定、RREF 与零空间、秩与解的个数表、基与维数、四个基本子空间（含各自的基从哪里来）、矩阵空间与秩一矩阵、关联矩阵与网络方程（连通条件、Euler 公式 v−e+ℓ=1、x/d/y/f/G 各符号的含义、BᵀGB 的零空间与接地）、正交与法方程、投影、最小二乘与直线拟合的矩阵法方程和均值公式、正交归一列、Gram–Schmidt/QR、行列式性质（三角阵等于对角线乘积、det Q=±1、由主元求行列式）、余子式展开（含三阶展开式和排列通式）、AC^T=(det A)I、Cramer 法则、体积与三角形面积、答题流程。[formula-sheet](../formula-sheet/formula-sheet.tex) 按主题版的公式在这里都有对应（二阶行列式 ad−bc 写在 §04 的二阶逆公式里；拟合残差平方和以三点原例的数值给出，未另写一般式），并额外给出条件、易错点和短例。

例子标注分两种：`Source ex.` 是摘要原例（LU 分解、三点直线拟合、Gram–Schmidt、三对角行列式递推），`Authored ex.` 是本项目自编的验算小例；§16 里 R=QᵀA 的数值是本项目补算，标为 `Authored check`。省略完整证明、多数原例、Exam 1 复习题逐题解答、small-world 图距离讨论等细节；**来源逐页有记录，不等于每页所有内容都印在一页内**。

## 来源定位与许可

PDF 内 `[S08 p1–2]` 指 `sources.json` 的 S08 摘要第 1–2 个 PDF 页面，均从 1 开始。`coverage.csv` 的 `summary_location` 与 `sources.json` 的 `summary_sections` 都由源稿中 `\topic` 的来源标记逐页生成，测试会核对二者与 PDF 实际印出的标记一致。注释列只写该页被哪些小节引用：这是按小节来源标记得到的映射，2026-12-08 重做时没有重新打开源页逐页核对内容（例外是 2026-10-21 读页时记下的两处原稿笔误、S14 复习题页与署名页）；`visual_check` 列同样分开写源页何时看过、单页何时检查。原始讲义不重复打包进仓库；清单提供官方资源页、直接下载 URL、页数与 SHA-256，可重新获取并核对。

资料由本项目独立压缩、翻译、重组及校正，不是官方答案，不代表 MIT 认可，也不声明该课程允许考试携带资料。来源与本目录的讲解、XeLaTeX 源稿、PDF 和 PNG 按 [CC BY-NC-SA 4.0](../../licenses/MIT-OCW-math-LICENSE.md) 分发；不含任何用户的私人课程材料。

## 重新生成

在本目录运行两遍 XeLaTeX（第二遍让 hyperref 写入元数据）：

```sh
cd examples/compact-math
xelatex cheatsheet.tex
xelatex cheatsheet.tex
```

本次用 MiKTeX 26.5（XeTeX）编译。字体：正文与数学分别是 TeX Gyre Termes 与 TeX Gyre Termes Math（随 TeX Live / MiKTeX 提供，二者字形配套，公式与正文大小一致）；4 段中文短注用 Windows 的 Microsoft YaHei（常规/粗体）。所有字体子集嵌入 PDF，字体文件不随仓库分发；没有 YaHei 的系统需改 `\setCJKmainfont` 后重新检查版面。正文 8.3 pt、行距 9.3 pt（1.12 倍），`\lineskiplimit` 保证带分式、上下标或矩阵的行不会与上下行相撞；标题 9.1 pt，中文短注 7.6 pt。源稿关闭了英文断词连字符和 fi/fl 等连字，许可字符串关闭字距调整，保证 PDF 文字可检索、可复制（测试按原文匹配 `CC BY-NC-SA 4.0` 与 20 个标题）。

改动内容后须重新确认：**恰好一页**、四栏都排到距底边约 0.15 in 以内且没有小节被拆到两栏（分栏位置在 05/06、10/11、15/16 之间，由 `\columnbreak` 固定）、上下标与分式不相撞。然后重新生成两张预览（`preview.png` 与 `preview-english.png` 逐字节相同，2 倍缩放 1584×1224）：

```sh
python -c "import pypdfium2 as p; p.PdfDocument('cheatsheet.pdf')[0].render(scale=2).to_pil().convert('RGB').save('preview-english.png', optimize=True)"
cp preview-english.png preview.png
```

台账与测试：

```sh
python scripts/validate_coverage.py examples/compact-math/coverage.csv --inventory examples/compact-math/inventory.json
python -m unittest tests.test_compact_math
```

打印选择 **Letter、横向、100% 实际大小、每面 1 页**。本文件只有一个打印面；不要用打印机的“多页合一”再次缩小。已做数字渲染与尺寸检查，未进行实体打印测试。
