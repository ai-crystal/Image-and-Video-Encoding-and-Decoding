# 图像视频编解码技术专业篇

> 数学原理、变换量化、熵编码与现代标准

编码器里的每一个选择，最后都可以写成一个优化问题：在码率不超过预算的前提下，让失真尽可能小。率失真函数给出这个问题的理论下界，拉格朗日乘子把约束问题变成可以用 $D+\lambda R$ 逐块比较的决策规则，变换、量化、熵编码、运动估计则是把这个规则落到整数运算上的四套工具。

全册二十章，分五编。数学原理篇从信息论与率失真理论讲到 KLT 与 DCT、Lloyd–Max 量化、算术编码与 ANS、光流与运动场、率失真优化；变换、滤波与感知篇讲整数变换、小波与 JPEG 2000、环路滤波、方向变换与感知量化；预测与熵编码篇讲帧内预测、高级运动工具、CABAC 与现代概率模型；标准与系统篇剖析 H.264、HEVC、VVC、AV1 与码率控制；扩展与前沿篇讲可伸缩、多视点、360 度、点云与学习型编码。每一章末尾另有一节把同一套数学对到音频上，包括 MDCT 与 TDAC、感知量化、Rice 码与区间编码、基音与长时预测、AAC 与 Opus、神经音频编码。

共 20 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="https://ai-crystal.github.io/Image-and-Video-Encoding-and-Decoding/output/v2-pro.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　数学原理篇

- [第 1 章　信息论与率失真理论基础](chapters/ch01.md)
- [第 2 章　变换编码的数学：从 KLT 到 DCT](chapters/ch02.md)
- [第 3 章　量化理论：从标量量化到格型量化](chapters/ch03.md)
- [第 4 章　熵编码的数学：算术编码、区间编码与 ANS](chapters/ch04.md)
- [第 5 章　运动估计与运动场的数学](chapters/ch05.md)
- [第 6 章　率失真优化与编码决策](chapters/ch06.md)

### 第二编　变换、滤波与感知篇

- [第 7 章　整数变换与硬件友好的实现](chapters/ch07.md)
- [第 8 章　小波变换与 JPEG 2000](chapters/ch08.md)
- [第 9 章　环路滤波：从去块到自适应环路滤波](chapters/ch09.md)
- [第 10 章　方向变换、多重变换与感知量化](chapters/ch10.md)

### 第三编　预测与熵编码篇

- [第 11 章　帧内预测的设计与演进](chapters/ch11.md)
- [第 12 章　运动补偿的高级工具](chapters/ch12.md)
- [第 13 章　CABAC：上下文自适应的二进制算术编码](chapters/ch13.md)
- [第 14 章　现代熵编码引擎与概率模型](chapters/ch14.md)

### 第四编　标准与系统篇

- [第 15 章　H.264/AVC 的架构与工具](chapters/ch15.md)
- [第 16 章　HEVC 与 VVC 的工具集](chapters/ch16.md)
- [第 17 章　AV1 与开源编码器生态](chapters/ch17.md)
- [第 18 章　码率控制、缓冲区模型与低延迟](chapters/ch18.md)

### 第五编　扩展与前沿篇

- [第 19 章　可伸缩、多视点、360 度与点云编码](chapters/ch19.md)
- [第 20 章　学习型编码与生成式压缩](chapters/ch20.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
