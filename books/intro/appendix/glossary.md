# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 像素 | Pixel | 数字图像的最小单位，记录一个采样位置上的亮度或颜色取值。 |
| 位深 | Bit depth | 每个样本用多少比特表示，8 bit 亮度共有 256 个等级。 |
| 色度抽样 | Chroma subsampling | 降低色度分量的采样密度，4:2:0 让色度样本数降为亮度的一半。 |
| 冗余 | Redundancy | 数据中可由其余部分预测或不必保留的信息，分空间、时间、统计、感知四类。 |
| 熵 | Entropy | 符号平均自信息 $H=-\sum p_i\log_2 p_i$，也是无损编码平均码长的下界。 |
| 离散余弦变换 | Discrete Cosine Transform, DCT | 把块内像素投影到一组余弦基上，使能量集中在少数低频系数。 |
| 量化 | Quantization | 把系数或样本映射到有限个重建电平，是有损压缩中误差的来源。 |
| 量化矩阵 | Quantization matrix | 为每个频率位置指定量化步长的 8×8 表，低频细、高频粗。 |
| zigzag 扫描 | Zigzag scan | 按 Z 字形从低频到高频遍历 8×8 系数，让零系数连成一段。 |
| 霍夫曼编码 | Huffman coding | 按概率自底向上合并构造前缀码，平均码长小于熵加 1 比特。 |
| 算术编码 | Arithmetic coding | 把整个符号序列映射为 0 到 1 之间的一段区间，码长可逼近熵。 |
| 区间编码 | Range coding | 用整数运算实现算术编码的变体，避免浮点精度带来的问题。 |
| CABAC | Context-Adaptive Binary Arithmetic Coding | 上下文自适应的二进制算术编码，H.264 与 HEVC 的高效熵编码模式。 |
| CAVLC | Context-Adaptive Variable-Length Coding | H.264 的自适应变长编码，按上下文选码表，比 CABAC 简单。 |
| 游程编码 | Run-length coding | 用连续零的个数与非零值组成的对来表示系数序列。 |
| 差分脉冲编码调制 | Differential Pulse Code Modulation, DPCM | 先预测当前样本，只对预测残差做量化与编码。 |
| 帧内预测 | Intra prediction | 用同一帧里已重建的上方、左方像素预测当前块。 |
| 帧间预测 | Inter prediction | 用已解码的其他帧按运动信息预测当前帧的块。 |
| 运动矢量 | Motion vector | 记录当前块相对参考帧匹配块位移的二维矢量，可取分数像素。 |
| 运动补偿 | Motion compensation | 按运动矢量从参考帧取块并插值，生成当前块的预测。 |
| 块匹配 | Block matching | 在参考帧的搜索窗口内找与当前块最相似的块，用来估计运动矢量。 |
| 绝对误差和 | Sum of Absolute Differences, SAD | 两块对应像素绝对差之和，块匹配最常用的失真度量。 |
| 宏块 | Macroblock | H.264 及更早标准的 16×16 编码单元，可继续划分子块。 |
| 编码树单元 | Coding Tree Unit, CTU | HEVC 中最大 64×64、VVC 中最大 128×128 的单元，按树结构划分。 |
| 编码单元、预测单元、变换单元 | CU, PU, TU | HEVC 中划分后的编码、预测与变换单位，VVC 不再单独区分 PU 与 TU。 |
| I 帧、P 帧、B 帧 | I/P/B frames | 帧内编码帧、前向预测帧与双向预测帧，P 帧和 B 帧依赖其他帧解码。 |
| 图像组 | Group of Pictures, GOP | 从一个随机访问点到下一个之间的帧序列，决定帧间依赖关系。 |
| 即时解码刷新 | Instantaneous Decoding Refresh, IDR | H.264 中清空参考帧列表、可随机访问的帧内编码图像。 |
| 网络抽象层 | Network Abstraction Layer, NAL | 把编码数据打包成带类型头的单元，便于拆分、封装与传输。 |
| 序列参数集与图像参数集 | SPS, PPS | 存放整段序列或一幅图像共用参数的语法结构，与片数据分开传输。 |
| 码率 | Bitrate | 单位时间内码流的比特数，常用 kbit/s 或 Mbit/s，也可按每像素比特折算。 |
| 量化参数 | Quantization Parameter, QP | 控制量化步长的整数索引，H.264 中 QP 每加 6 步长翻倍。 |
| 峰值信噪比 | Peak Signal-to-Noise Ratio, PSNR | 由均方误差与最大取值算出的对数指标，单位 dB，越高越接近原图。 |
| 结构相似性 | Structural Similarity, SSIM | 从亮度、对比度与结构三项比较两幅图像的指标，Wang 等 2004 年提出。 |
| 视频多方法评价融合 | Video Multi-method Assessment Fusion, VMAF | Netflix 2016 年提出的指标，融合多个特征并回归到主观质量分数。 |
| BD-rate | Bjontegaard Delta Rate | 两条率失真曲线在同一质量下码率的平均差异，负值表示节省码率。 |
| 率失真 | Rate-distortion | 码率与失真之间的权衡关系，率失真函数给出给定失真下的最小码率。 |
| 码率控制 | Rate control | 按目标码率或缓冲区状态调整 QP 与比特分配的过程。 |
| 恒定码率、可变码率、恒定质量因子（CBR/VBR/CRF） | CBR, VBR, CRF | 三种码率模式，分别对应固定码率、按内容浮动码率与按感知质量恒定。 |
| 封装 | Container | 把码流与时间戳、索引、音轨等打包的文件格式，如 MP4、MPEG-TS。 |
| 自适应码率 | Adaptive Bitrate, ABR | 播放器根据带宽估计在多档码率的切片之间切换。 |
| 可伸缩编码 | Scalable coding | 把码流组织成基础层与增强层，按网络与终端能力取其中一部分解码。 |
| 神经编码 | Neural compression | 用神经网络做变换或熵模型、以率失真损失端到端训练的编码方法。 |
| 超先验 | Hyperprior | 神经图像压缩中用一层额外潜变量预测各通道熵模型参数的结构。 |
