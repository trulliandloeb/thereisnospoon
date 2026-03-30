# 教学大纲（Syllabus）

本读物涵盖领域的全景图。用它来查找主题、识别空白、或规划自学路径。三个部分层层递进——基础（Fundamentals）建立词汇，架构（Architectures）应用它，门控（Gates）扩展它。

---

# 第一部分：基础（Fundamentals）

## 神经元与信号（The Neuron and Signal）
- [x] 点积（dot product）作为对齐度量
- [x] 单个单元实际计算的是什么——从几何角度理解
- [x] 非线性（nonlinearity）作为设计决策（ReLU、sigmoid、tanh、RePU、GELU——各自对信号和梯度的影响）
- [x] "线性（linearity）"意味着什么，以及为什么你要打破它

## 组合：深度与宽度带来了什么（Composition: What Depth and Width Buy You）
- [x] 为什么堆叠层不仅仅是"更多神经元"
- [x] 一层能表示什么，而单个神经元不能
- [x] 宽度（width） vs 深度（depth）是一个真实的权衡，具有不同的失败模式

## 学习即优化（Learning as Optimization）
- [x] 从第一性原理推导导数（derivatives）（FOIL、幂法则（power rule）、"微扰"方法（nudge method））
- [x] 链式法则（chain rule）如齿轮传动——每一层是一个局部导数，总体是乘积
- [x] 损失景观（loss landscape）长什么样以及为什么重要
- [x] 梯度下降（gradient descent）作为物理过程，而非算法
- [x] 为什么会卡住：梯度消失（vanishing gradients）、鞍点（saddle points）、尖锐 vs 平坦极小值（sharp vs flat minima）

## 泛化：核心谜题（Generalization: The Central Mystery）
- [x] 为什么过参数化（overparameterized）的网络竟然能泛化（按经典理论它们不应该）
- [x] 正则化（regularization）作为设计哲学，而非清单
- [x] 偏差-方差（bias-variance）的故事以及它在哪里失效

## 表征：网络实际存储了什么（Representation: What Networks Actually Store）
- [x] 特征作为层级向量空间中的方向（features as directions），而非单个节点
- [x] 叠加（superposition）——比维度更多的特征，是泛化的承重结构
- [x] 分布式表征（distributed representation）及其后果（无法手术式编辑、灾难性遗忘（catastrophic forgetting）、知识-计算纠缠（knowledge-computation entanglement））
- [x] 迁移学习（transfer learning）——何时有效，何时被移植的层会被破坏

---

# 第二部分：架构深入（Architectures in Depth）

## 组合规则族（The Combination Rule Family）
- [x] 共同模式：选择一个组合规则（combination rule），应用非线性（nonlinearity），重复
- [x] 稠密（dense）、卷积（convolution）、注意力（attention）、循环（recurrence）、图操作（graph ops）、状态空间模型（state-space models）、稀疏/结构化矩阵（sparse/structured matrices）——各自的假设与限制

## 卷积：局部模式机器（Convolutions: The Local Pattern Machine）
- [x] 一个滤波器（filter）实际计算什么——滑动点积（sliding dot products）、特征图（feature maps）作为变换后的图像
- [x] 池化（pooling）、步幅（stride）和膨胀（dilation）——扩展感受野（receptive field）的不同策略
- [x] 层级特征组合（hierarchical feature composition）——边缘如何跨层变为纹理再变为物体
- [x] 卷积在哪里失效——当局部性（locality）和平移不变性（translation invariance）是错误的赌注时

## 循环与序列处理（Recurrence and Sequential Processing）
- [x] 隐藏状态（hidden state）作为压缩记忆——它保留了什么，破坏了什么
- [x] 原始 RNN 及其失败原因——时间维度上的梯度消失问题（vanishing gradient problem through time）
- [x] LSTM 和 GRU——门控（gating）作为学习到的信息管理（什么该记住、什么该遗忘、什么该输出）
- [x] 双向性（bidirectionality）以及因果处理（causal）与全上下文处理（full-context）之间的权衡
- [x] 为什么注意力（attention）在大多数序列任务中取代了循环——以及循环在哪里仍然胜出

## Transformer
- [x] 自注意力（self-attention）端到端——查询（queries）、键（keys）、值（values），以及点积的含义
- [x] 多头注意力（multi-head attention）——为什么并行的注意力模式很重要
- [x] 位置编码（positional encoding）——注入注意力所缺乏的结构（正弦式（sinusoidal）、学习式（learned）、RoPE、ALiBi）
- [x] 前馈层（feed-forward layers）——在学习到的特征空间中进行体积查找（volumetric lookup）
- [x] 残差连接（residual connections）和层归一化（layer normalization）——让信号在深度中保持活跃
- [x] 编码器-解码器（encoder-decoder） vs 纯解码器（decoder-only）——对任务结构的不同赌注

## 图网络（Graph Networks）
- [x] 消息传递（message passing）——节点通知邻居，邻居通知节点
- [x] 图结构对问题做了什么假设——实体和显式关系
- [x] 它们在哪里出色（分子、社交网络、物理仿真）以及在哪里不行

## 状态空间模型（SSMs / Mamba）
- [x] 连续时间循环（continuous-time recurrence）——对一个过程而非序列建模意味着什么
- [x] SSMs 与循环（recurrence）和卷积（convolution）的关系（它们桥接了两者）
- [x] Mamba 的选择性机制（selective mechanism）——依赖输入的状态转移（input-dependent state transitions）
- [x] 为什么 SSMs 在长序列上正在赶超 Transformer

## 稀疏与结构化操作（Sparse and Structured Operations）
- [x] 低秩（low-rank）、块对角（block-diagonal）、蝶形矩阵（butterfly matrices）——通过受约束的连接实现效率
- [x] 何时操作中的结构与数据中的结构匹配 vs 何时只是计算捷径

## 编码：将数据转换为正确的形状（Encoding: Getting Data Into the Right Shape）
- [x] 简单编码器 vs 学习到的编码器（trivial vs learned encoders）——像素网格、分词器（tokenizers）、分子图
- [x] 编码器的选择如何约束组合规则能看到的内容
- [x] 编码器-架构配对作为联合设计决策
- [x] 多模态对齐（multimodal alignment）——适配器（adapters）、对比训练（contrastive training）、共享表征空间（shared representation spaces）

## 超越反向传播的学习规则（Learning Rules Beyond Backprop）
- [x] 赫布学习（Hebbian learning）——局部更新，无全局误差信号，生物动机
- [x] 基于能量的模型（energy-based models）和现代 Hopfield 网络——吸引子（attractors）和记忆
- [x] 对比学习（contrastive learning）——从相似性而非标签中学习表征
- [x] 学习到的损失函数（learned loss functions）——当你能判断质量但无法将其形式化时
- [x] 这些学习规则在哪里胜出，反向传播（backprop）在哪里主导

## 框架：训练目标是什么（Frameworks: What the Training Objective Is）
- [x] 监督式（supervised）、自监督式（self-supervised）、强化学习（reinforcement learning）——对"正确"的不同定义
- [x] 扩散（diffusion）——学习逆转加噪过程，通过迭代去噪生成
- [x] GANs——对抗训练（adversarial training），生成器 vs 判别器
- [x] 框架如何独立地与架构和学习规则组合

## 拓扑与问题的匹配（Topology for the Problem）
- [x] 将归纳偏置（inductive bias）与数据结构匹配——一个决策框架
- [x] 混合架构（hybrid architectures）——何时以及如何组合操作
- [x] 规模的角色——当数据和参数能够补偿时，架构变得不那么重要
- [x] 实用启发式（practical heuristics）——从业者实际选择什么以及为什么

---

# 第三部分：门控即控制系统（Gates as Control Systems）

## 门控原语（Gate Primitives）
- [x] 门控在数学上是什么——标量门（scalar gates）、向量门（vector gates）、矩阵门（matrix gates）
- [x] 简单门：通过/阻断（pass/block）、插值（interpolate）、缩放（scale）——以及实现它们的函数
- [x] 复杂门：门可以是任意函数吗？门与子网络（subnetwork）之间的边界在哪里？
- [x] 门的组合——连续可微空间中的 AND、OR、NOT 类比

## 分支与路由（Branching and Routing）
- [x] 条件计算（conditional computation）——硬路由（hard routing） vs 软路由（soft routing）以及可微性约束（differentiability constraint）
- [x] 专家混合（Mixture of Experts）作为分支门——路由器选择路径，专家是分支
- [x] 学习到的分支：网络能否决定自己的控制流（control flow）？
- [x] Gumbel-softmax 技巧——让离散决策变得可微

## 前向传播中的递归与循环（Recursion and Looping Within a Forward Pass）
- [x] 自适应计算时间（adaptive computation time）——前向传播中学习到的停止
- [x] Universal Transformer——跨层共享权重并带有学习到的退出条件
- [x] 子树递归（subtree recursion）——一个门触发对子路径的重复处理后再继续前向
- [x] 不动点迭代（fixed-point iteration）——反复运行一个块直到输出收敛，以及它与基于能量的模型（energy-based models）的关系

## 门控的数学工具箱（The Math Toolbox for Gates）
- [x] sigmoid、softmax、sparsemax、直通估计器（straight-through estimators）——从业者的门控工具包
- [x] 投影（projection）和掩码（masking）的线性代数——在向量空间中门控意味着什么
- [x] 几何直觉：门控即选择子空间（subspaces）、在表征之间旋转（rotating）、在路径之间插值（interpolating）

---

## 关键洞见（Key Insights）

在探索中涌现的概念，值得牢记：

- 叠加（superposition）是泛化的承重结构，而不仅仅是一个存储密度技巧
- 许多看似缺陷的特性（SGD 中的噪声、过参数化（overparameterization）、叠加（superposition））实际上是功能性的——移除它们就移除了能力
- 卷积（convolution）和注意力（attention）并非对立——它们处理不同的结构属性，组合效果很好
- 可解释性（interpretability）和性能（performance）拉向相反方向
- 架构和编码是配对的设计决策，而非独立的选择
- Transformer 是由已有组件组装而成的——新颖的贡献是组合方式（composition），而非部件本身
- 注意力（attention）在数学上等价于指数能量的 Hopfield 检索
- 残差连接（residual connections）是增量的累加和（running sum of deltas）——保持（preservation）是默认行为，每一层是增加而非替代
- FFN 层是在学习到的特征空间中的体积查找（volumetric lookups）——注意力负责路由（route），FFN 负责应用知识（apply knowledge）
- LSTM 的细胞状态（cell state）使用了与残差连接（residual connections）相同的加法旁路技巧（additive bypass trick）
- 当损失函数太复杂而无法指定时，就学习它（GANs、RLHF）
- 循环矩阵（recurrence matrix）的特征值（eigenvalues）就是每个方向上信息衰减的速率
