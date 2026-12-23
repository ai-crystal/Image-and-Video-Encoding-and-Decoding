# 图像视频编解码技术入门

> 从像素、冗余到码流，把压缩的基本概念讲清楚

一段 1080p 的视频，一秒钟的原始数据就有 746 Mbit/s，而同样的画面经过编码只要几 Mbit/s 到几十 Mbit/s。省下来的部分并没有消失，它们本来就藏在相邻像素的相似、前后帧的重复、符号概率的偏斜，以及人眼察觉不到的细节里。这本书要做的，是把这些藏起来的地方一处处指出来，再把编码器里每个方框在做什么讲清楚。

全册十七章，分四编。第一编讲为什么能压、压的是什么、怎样衡量压得好不好；第二编把颜色空间、变换、量化、熵编码、预测与运动补偿六件基本工具逐一拆开；第三编沿着 JPEG、H.261、MPEG、H.264、HEVC、VVC 与 AV1 的顺序看标准怎样把这些工具组装起来；第四编讲码流怎样封装传输、码率怎样控制，以及学习型编码带来的变化。每章从一道算术题或一个具体现象讲起，配可以亲手算的小例子和由代码绘制的插图，不设习题，也不要求读者事先学过信息论。每一章末尾另有一节讲音频里的对应物：从 PCM 采样、听觉掩蔽，到 MDCT、按掩蔽阈值量化、LPC 与基音预测、AAC 与 Opus。

共 17 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="https://ai-crystal.github.io/Image-and-Video-Encoding-and-Decoding/output/v1-intro.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　认识压缩

- [第 1 章　图像与视频在计算机里长什么样](chapters/ch01.md)
- [第 2 章　冗余：压缩为什么可能](chapters/ch02.md)
- [第 3 章　人眼怎样看：感知冗余从哪来](chapters/ch03.md)
- [第 4 章　编解码系统与质量评价](chapters/ch04.md)

### 第二编　基本工具

- [第 5 章　颜色空间与色度抽样](chapters/ch05.md)
- [第 6 章　变换编码：把能量集中到少数系数](chapters/ch06.md)
- [第 7 章　量化：有损压缩真正丢信息的地方](chapters/ch07.md)
- [第 8 章　熵编码：把符号写成更短的比特](chapters/ch08.md)
- [第 9 章　预测编码：不传图像，传差值](chapters/ch09.md)
- [第 10 章　运动估计与运动补偿](chapters/ch10.md)

### 第三编　标准与系统

- [第 11 章　JPEG：一张图像怎样变成码流](chapters/ch11.md)
- [第 12 章　视频编码标准的演进：从 H.261 到 MPEG-4](chapters/ch12.md)
- [第 13 章　H.264 与 HEVC：现代混合编码的骨架](chapters/ch13.md)
- [第 14 章　VVC、AV1 与开放标准](chapters/ch14.md)

### 第四编　码流与前沿

- [第 15 章　码流、封装与传输](chapters/ch15.md)
- [第 16 章　码率控制与实时编码](chapters/ch16.md)
- [第 17 章　学习型编码与未来方向](chapters/ch17.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
