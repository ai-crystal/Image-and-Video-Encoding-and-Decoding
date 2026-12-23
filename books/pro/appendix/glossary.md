# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 率失真函数 | rate-distortion function | 平均失真不超过 D 时每符号所需的最小互信息，记作 R(D)，是给定失真下码率的理论下界。 |
| 互信息 | mutual information | 两个随机变量共享的信息量 I(X;Y)，等于各自熵之和减去联合熵，度量知道一个变量后另一个不确定性的下降。 |
| 微分熵 | differential entropy | 连续随机变量对离散熵的类比 h(X) = -∫ p(x) log₂ p(x) dx，可为负，高码率近似里用它给量化后的熵编码码率。 |
| 高码率近似 | high-resolution approximation | 量化步长足够小时失真趋于 Δ²/12、熵编码码率趋于微分熵减 log₂Δ 的近似关系，由此得到 6 dB/bit 的斜率。 |
| KLT | Karhunen–Loève transform | 以协方差矩阵特征向量为基的正交变换，去相关最彻底、截断误差最小，代价是基随信源变化、需要传基或重算。 |
| DCT-II | type-II discrete cosine transform | 基函数为 cos[π(2n+1)k/(2N)] 一类的实数正交变换，能量集中接近 KLT，是图像视频编码的主力变换。 |
| DST-VII | type-VII discrete sine transform | 以正弦函数为基的变换，适合帧内预测残差这类边界处误差为零的情形，HEVC 用于 4×4 亮度帧内残差。 |
| 变换编码增益 | transform coding gain | 各系数方差的几何平均与算术平均之比，衡量变换把能量集中到少数系数的能力。 |
| Lloyd–Max 量化器 | Lloyd–Max quantizer | 满足最近邻条件与质心条件的最优标量量化器，由这两个条件的迭代求解。 |
| 矢量量化 | vector quantization | 把若干样本组成矢量后在码本中取最相似码字，相同码率下失真通常低于标量量化，代价是编码端的码本搜索。 |
| 格型量化 | lattice quantization | 以格的格点为重建值的矢量量化，结构规则、搜索可快速实现，A₂、E₈ 是常用的高维格。 |
| 死区量化器 | dead-zone quantizer | 零附近区间比两侧区间宽的标量量化器，用来把小系数压成零、节省码率，JPEG 2000 与视频编码器常用。 |
| rANS 与 tANS | range asymmetric numeral systems; table-based ANS | Duda 于 2009 年提出的非对称数制系统：rANS 以整数状态做除法与取模完成编解码，tANS 把状态转移预先制成表，Zstandard 的 FSE 属于后者。 |
| 区间编码 | range coding | 用整数 low 与 range 两个寄存器实现有限精度算术编码，避免无限精度小数点运算，AV1 的符号编码器是典型例子。 |
| Kraft 不等式 | Kraft inequality | 二元前缀码的码长 lᵢ 必满足 Σ2^(−lᵢ) ≤ 1；反过来，满足该式的整数码长也一定能排成一组前缀码。 |
| 上下文建模 | context modeling | 用已编码或已解码的邻接符号构造条件，在给定上下文下估计符号概率，使码率逼近条件熵。 |
| 光流约束方程 | optical flow constraint equation | 亮度恒定假设作一阶泰勒展开得到 Iₓu + Iᵧv + Iₜ = 0，一个方程含两个未知速度分量，需要额外约束才能求解。 |
| 块匹配 | block matching | 在当前块周围搜索参考帧中最相似的块，以 SAD、SSD 等代价确定运动矢量，全搜索代价随搜索范围平方增长。 |
| 亚像素插值 | sub-pixel interpolation | 用插值滤波器在整像素之间生成半像素、四分之一像素位置的样本，使运动矢量的精度超出采样网格。 |
| 仿射运动 | affine motion | 用六个参数（四参数版本只含平移、旋转、缩放）描述块内的平移、旋转、缩放与剪切，常用于 VVC 的仿射预测。 |
| 拉格朗日乘子与 RDO | Lagrange multiplier; rate-distortion optimization | 把受约束的最小失真问题化为无约束的 J = D + λR，λ 是失真对码率的负斜率，逐块选择使 J 最小的模式即率失真优化。 |
| 依赖率失真 | dependency rate-distortion | 一个块的编码决策会改变后续块的预测，失真不再逐块可加，需要联合优化或动态规划。 |
| 整数变换 | integer transform | 用整数矩阵配合右移与取整近似 DCT 的变换，正变换与反变换在整数域内完成，H.264 与 HEVC 采用。 |
| 蝶形 | butterfly | 一次组合运算同时给出两个中间结果的分解结构，用于减少变换的乘法次数，Loeffler 算法即其一例。 |
| 提升方案 | lifting scheme | 把滤波器组分解为分裂、预测、更新三步的构造方法，可得到整数到整数的可逆小波变换，CDF 5/3 是典型例子。 |
| EBCOT | embedded block coding with optimized truncation | JPEG 2000 的码块编码机制，按位平面分通道编码并用率失真斜率选择截断点，配合 MQ 算术编码产生可伸缩码流。 |
| JPEG 2000 | JPEG 2000 | ISO/IEC 15444 系列图像压缩标准，基于小波变换、EBCOT 与质量层组织，支持有损与无损、分辨率与质量可伸缩。 |
| 去块滤波 | deblocking filter | 沿变换块边界按边界强度与判决条件做平滑，减轻分块量化造成的边界不连续，从 H.264 起成为环路内工具。 |
| SAO | sample adaptive offset | HEVC 的环路滤波，按边缘方向或像素强度带把样本分类，再加一个在码流中传输的偏移量。 |
| ALF | adaptive loop filter | 用传输的系数对重建图像做自适应二维滤波，HEVC 采用菱形模板，VVC 通过 APS 传送系数。 |
| 维纳滤波 | Wiener filter | 在均方误差准则下由正规方程 Ryy w = ryx 解出最优线性滤波器，是环路滤波与环路恢复的理论依据。 |
| CDEF | constrained directional enhancement filter | AV1 的环路滤波，按 8 个方向选取方向滤波器，并把修正幅值限制在约束范围内，以保护边缘、平滑非方向噪声。 |
| MIP、PDPC 与 CCLM | matrix-based intra prediction; position dependent prediction combination; cross-component linear model | VVC 的三个帧内工具：MIP 用训练得到的矩阵从下采样邻域生成预测，PDPC 按距离组合滤波前后的参考样本，CCLM 用亮度分量线性预测色度。 |
| MTS 与 LFNST | multiple transform selection; low-frequency non-separable transform | VVC 的变换工具：MTS 在 DCT-II、DST-VII、DCT-VIII 中选核，LFNST 对块内低频系数再做一次不可分变换。 |
| AMVP 与 Merge | advanced motion vector prediction; merge mode | HEVC 的运动矢量预测方式：AMVP 传候选索引与运动矢量差值，Merge 直接沿用候选的矢量、参考帧与预测方向，只传索引。 |
| SbTMVP | subblock-based temporal motion vector prediction | VVC 的子块级时域运动矢量预测，从时域对应位置的块派生当前块的子块运动矢量。 |
| GPM | geometric partitioning mode | VVC 的帧间划分工具，用多种几何分割把当前块一分为二，两部分各自预测后按掩码加权。 |
| DMVR 与 BIO | decoder-side motion vector refinement; bi-directional optical flow | 解码端利用双向预测信息修正的运动工具：DMVR 细化双向运动矢量，BIO 用梯度与时间差修正预测样本。 |
| CABAC 与 CAVLC | context-adaptive binary arithmetic coding; context-adaptive variable-length coding | H.264 起的两种熵编码方式：CABAC 先二值化再做上下文自适应的二进制算术编码，CAVLC 用上下文选择变长码表。 |
| HRD | hypothetical reference decoder | 标准规定的缓冲区模型与合规检验，描述码流的到达与解码抽取，用来检查缓冲区上溢与下溢。 |
| CRF | constant rate factor | 以质量为目标、不直接约束码率的编码模式，编码器据此按复杂度调整量化参数。 |
| 可伸缩编码 | scalable video coding | 把码流组织成基本层与若干增强层，按网络条件与终端能力选择解码子集，如 SVC 与 SHVC。 |
| V-PCC | video-based point cloud compression | ISO/IEC 23090-5 规定的点云压缩方案，把点云投影成补丁与二维图集后交给视频编码器。 |
| 超先验 | hyperprior | 学习型压缩中用来预测各系数概率分布参数的辅助潜变量，另有一条码流传给解码端，Ballé 等人于 2018 年提出。 |

表中的英文以标准文本、教材与论文里常见的写法为准；一个格子列出两个或多个术语时，解释依次对应。术语的完整定义、公式与数值例子见正文相应章节。
