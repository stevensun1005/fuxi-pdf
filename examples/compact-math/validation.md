# 核验记录：单页紧凑数学示例

日期：2026-12-08。结论：**APPROVED_WITH_NOTES**。内容为近半学期主题压缩示例，不是完整课程/每个源页所有细节的复刻，也未做实体打印测试。

## 本次重做（Typst → XeLaTeX）

- 旧稿 `cheatsheet.typ` 在本机无法重建（没有 Typst CLI，也没有 `typst` Python 模块），版面审查发现：行距约 1.0 倍导致分式、上下标与上下行相撞（§16 最严重）；§13 的 `a^T(b-p)` 被排成 a 的 `T(b−p)` 次方；§15 的 cases 印成 `1i=j`；来源标记跨行断开；四栏严重不平衡（第 1 栏底部空 1.45 in）；蓝色用于所有行内符号；台账 33/85 行与印出的来源标记不一致，S14 p1–5 标为 duplicate 却被 §20 引用。
- 改用 `cheatsheet.tex`（XeLaTeX，MiKTeX 26.5），版式与 `examples/formula-sheet` 统一：`multicols*{4}`、`\columnbreak` 固定在 05/06、10/11、15/16 之间（没有小节跨栏）、`\raggedcolumns`；黑色解释、蓝色核心公式、红色前提条件（与其公式同行）和 `Watch:` 易错句；带等号的关系单独成行；`\relpenalty=\binoppenalty=10000`，公式不在等号或加号处断行；关闭英文断词连字符与 fi/fl 连字；来源标记为不可断开的整体。`cheatsheet.typ` 已删除，不保留两份源稿。
- 字体：TeX Gyre Termes / TeX Gyre Termes Math（正文与公式配套），Microsoft YaHei 常规与粗体（4 段中文短注）。`pdffonts` 显示 6 个字体全部嵌入子集。正文 8.3/9.3 pt（1.12 倍），`\lineskiplimit=0.8pt`、`\lineskip=1.2pt` 防止高行相撞；标题 9.1 pt；中文短注 7.6 pt；四周边距 3.75 mm。
- 修正：§13 `a^T(b−p)=12/5−12/5=0` 正确排版；§15 改为 `q_i^T q_j = δ_ij` 并写出 δ 的定义；来源标记不再断行（标题过长时放到标题下细线右端）。
- 复审后修正（同日）：§16 `Rx̂=Qᵀb` 的红色条件改为真正的前提 `least squares, r=n`；§05 改写为 “do not form a subspace (0 is not a solution)”；§04 等价链第三行改为与前两行同样缩进；§19 顶点面积式的外层竖线由 `\left|…\right|` 改为 `\Bigl|…\Bigr|`；删去 §11 未经源页核对的 “physically y=−Dd” 物理符号句，改为只说电流符号取决于所选的边方向；§02、§03、§11、§16、§18、§20 末行只剩一两个词的段落已改写；颜色见下文“目视”。
- 新增（均带条件）：E₂₁ 与其逆、`E₃₂E₃₁E₂₁A=U`、`L=E₂₁⁻¹E₃₁⁻¹E₃₂⁻¹`、乘数 ℓᵢⱼ=待消元素/主元、LDU（无换行且 uᵢᵢ≠0）、`(A⁻¹)ᵀ=(Aᵀ)⁻¹`、`r=dim C(A)=dim C(Aᵀ)`、四子空间各自的基从哪里来（含 `EA=R` 的后 m−r 行）、秩一矩阵之和、Euler 公式 `v−e+ℓ=1`、`Bᵀy=f`、网络符号释义（x 节点电位、d=Bx 电位差、y 边电流、f 电流源、G=diag(c_k) 电导；电导矩阵改记 G，避免与 §03 的 D、§14 的 D̂ 混用）、`BᵀGB` 对称奇异且零空间同为 span{1}、需接地、`‖u‖²=uᵀu` 与勾股、直线拟合的矩阵法方程、`‖Qx‖=‖x‖`、正交方阵举例、QR 原例的 R（标为 `Authored check`，是本项目补算）、三角阵行列式=对角线乘积、`det Q=±1`、三阶余子式展开与 sgn(π) 的定义、`ACᵀ=(det A)I`、以两边向量和以顶点表示的三角形面积、二阶逆/零空间/正交/相关/Cramer 等自编短例。

## 来源和覆盖

- 21 份官方 lecture summary（85 页）的下载 URL、页数、SHA-256 见 sources.json；原稿在 2026-10-21 下载，当时看过 85 页联系表并记下两处笔误。**本次重做没有重新下载或重新打开原稿**，页级对应沿用当时的小节来源标记，未改动任何来源标记的页码范围。
- 台账由源稿 `\topic` 的来源标记逐页生成：64 页 covered（`summary_location` = 实际印出该页标记的小节）、21 页课程署名与许可 administrative；无 duplicate、无 uncertain。S14 p1–5（Exam 1 复习题）改为 covered → §20，注明逐题解答未收录。`sources.json` 的 `summary_sections` 由同一解析生成（S02、S07、S09、S12、S15、S21 的旧值与印出标记不符，已改正）。注释列**不是逐页内容摘要**：每个 covered 页只写 “Cited by §NN 标题 (section-level mapping …; page content not re-checked on 2026-12-08)”，即该页被哪些小节的来源标记引用；只有 2026-10-21 读页时记下的事实写成页级注释（S12 p1、S18 p2 两处原稿笔误，S14 复习题页，21 页署名页）。`visual_check` 列写明 “source page: 2026-10-21 contact sheet (not re-opened 2026-12-08)”，covered 页另记单页上对应小节在 2026-12-08 以 300 dpi 检查过。署名页的 `concept_id` 统一取引用该来源的第一个小节（S07 p3 由 T01 改为 T05）。
- `python scripts/validate_coverage.py ... --inventory ...`：PASS，85 行，{covered: 64, administrative: 21}。

## 数学复核与原稿笔误处理

- 用 numpy 与 `fractions` 逐项核对全部公式族与例子（复审后新增的 `Bx` 给出 x_j−x_i、`BᵀGB` 零空间为 span{1} 且接地后可逆、`R=QᵀA` 与 `QR=A`、经 QR 的最小二乘解与 lstsq 一致、n! 项排列式含 sgn 与 det 一致，也已核对）（脚本在本地临时目录，关键例子已写进 `tests/test_compact_math.py::test_worked_examples_are_exact`）：乘积/转置/逆规则、外积形式、E₂₁ 与 L 的乘数位置、按 ℓᵢⱼ=元素/主元做 LU、LDU、`P⁻¹=Pᵀ`、二阶逆、`RN=0`、四子空间维数、秩一与秩 r 分解、`dim(S+T)`、5 边 4 点连通图的 `rank B=v−1`、回路数 `e−v+1=2` 与 Euler、`BᵀGB` 对称奇异且接地后可逆、投影性质、正交分解、QR、行列式各规则、`(−1)^s∏uᵢᵢ`、三阶展开、n! 项排列式、按任一行展开、`ACᵀ=(det A)I`，全部通过。
- 例子：S05 原例 `[[2,1],[8,7]]=[[1,0],[4,1]][[2,1],[0,3]]`；S17 三点拟合 Ĉ=2/3、D̂=1/2、残差 (−1/6, 1/3, −1/6)、平方和 1/6，残差与两列正交，均值公式与法方程结果一致；S18 Gram–Schmidt q₁=(1,1,1)/√3、q₂=(0,−1,1)/√2、R=[[√3,√3],[0,√2]]、QR=A（R 为本项目补算）；S20 三对角全 1 行列式 1, 0, −1, −1, 0, 1, 1（d₁…d₇，按定义直接计算并与递推一致）。自编：二阶逆 `[[2,1],[5,3]]⁻¹=[[3,−1],[−5,2]]`；投影 p=(3/5, 6/5)；Cramer `2x+y=3, x+3y=5 → x=4/5, y=7/5`；边 (2,0),(1,3) 的平行四边形 6、三角形 3（顶点式同为 3）。
- S12 p1 将维数加法式写成 union；本稿印正确的 sum：dim(S+T)=dim S+dim T−dim(S∩T)，并在页面上注明。S18 p2 的一般投影式首因子误写为 Qᵀ；本稿印 P=Q(QᵀQ)⁻¹Qᵀ=QQᵀ，并在页面上注明。
- 所有逆矩阵公式保留方阵/满列秩条件；区分相容与唯一、矩形正交列与方阵正交矩阵；面积取行列式绝对值。

## 编译与版式检查

- `xelatex cheatsheet.tex` 两遍：**恰好 1 页，MediaBox 792×612 pt（Letter 横向），无 /Rotate**；所有字体嵌入，BaseFont 含 `TeXGyreTermesMath-Regular` 与 `MicrosoftYaHei`。日志无 Overfull/Underfull 警告（仅有 MiKTeX 内核版本提示与 unicode-math 的常规提示）。
- 栏底留白（pypdfium2 量最低字形到下边距）：第 1–4 栏分别约 0.15、0.08、0.00、0.05 in，全部在 0.15 in 内；没有小节跨栏。
- 字形碰撞：pypdfium2 取 6230 个字形的紧包围盒，不同文本行（基线相距 ≥ 6 pt）的字形相交数为 0，最小上下净距 1.29 pt。另把行距故意改成 7.4 pt 编译一次，同一检查报出 59 处相交，说明检查有效。该检查已写入测试。
- 文本提取：20 个标题均按 `^NN 标题` 出现；整串 `MIT OCW · Gilbert Strang · 2011 · Adapted by fuxi-pdf · CC BY-NC-SA 4.0` 可提取；英文字母 4140 个、汉字 147 个，`中文提示` 恰好 4 处；无 U+FFFD、无连字字符。PDF 里印出的 20 个来源标记与源稿、台账逐一一致（测试核对）。
- 目视：300 dpi 渲染后把每栏分成上、中、下三段放大逐段查看，另看了页眉左右两半、整页 110 dpi 与 2 倍预览、整页灰度图。未见相撞、截断、溢出、跨栏小节或缺字；§19 顶点面积式另以 600 dpi 放大查看。复审指出原配色 #0B3D91 / #B0001E 的灰度亮度几乎相同（约 56 / 56），黑白打印时蓝色核心公式与黑色正文只差深灰与黑。现改为蓝 #1F5FBF、红 #9A0018（仅本页，formula-sheet 不变）：300 dpi 渲染转灰度后实测黑色笔画亮度 p25 = 0、红色 49、蓝色 88，看灰度裁图时蓝色核心公式明显浅于正文；红色条件仍接近黑色，要靠 “条件: 公式” 的冒号结构和粗体 `Watch:` 标签识别。实际字号以 100% Letter 计算（正文 8.3 pt），未做实体打印。
- 打印设置：Letter 横向、100% 实际大小、每面一页。
- 正文数学：`python scripts/check_inline_math.py cheatsheet.tex` 通过。曾在正文里写的 `2×2`、`column × row`、`rows = edges`、`$C$ = cofactors` 等改成真正的数学（`$2\times2$`、`${}=\ell$`）或文字后重编：仍恰好一页，分栏位置与小节归属不变，测试通过，四栏放大复查无相撞。标题 04 里的 $2\times2$ 用粗体数学（`\boldmath`，Termes Math 没有粗体，另设 `version=bold,FakeBold=2`；`\topic` 改用自己的盒子寄存器，因为 `\boldmath` 会占用 0 号与 2 号临时盒子），与粗体标题同重；重编后与上一版逐像素比较只有这一行变化。

## 版本绑定

- cheatsheet.tex SHA-256: `a12d096c7bc91a9782603e91196845877695cda2d5714e6ccb2eab1869f30b06`
- cheatsheet.pdf SHA-256: `1d5f6d577b49152a3a3b164609db363c381b2cc74cbc6a12f17c46eeaff24ebe`
- preview.png SHA-256: `1eafc38433eff5bdf03125547e2c38d6f79c98cff5f8c025b0f2e820e404200a`
- preview-english.png SHA-256: `1eafc38433eff5bdf03125547e2c38d6f79c98cff5f8c025b0f2e820e404200a`；由当前 PDF 用 pypdfium2 以 2 倍缩放渲染（1584×1224），preview.png 是逐字节相同的副本，保留旧路径兼容历史链接。

XeLaTeX 每次编译写入新的创建时间，重编后 PDF 哈希会变；任何源稿或字体变动后须重新编译、渲染、查看并更新本记录。`python -m unittest tests.test_compact_math` 保护页数与纸张、20 个标题、英文优先与 4 处中文提示、署名许可串、字体嵌入、来源页码边界、台账与印出标记一致、例子精确值、跨行字形不相撞与栏底留白；测试通过不能替代数学与视觉复核。
