# There Is No Spoon

![There Is No Spoon — A Machine Learning Primer](figures_zh/logo.svg)

一份从第一性原理（first principles）构建的机器学习入门读物（machine learning primer）。
专为那些希望像推理软件系统一样推理机器学习（ML）系统的工程师而写。

<br>

## 🎯 适合谁读

你是一名优秀的工程师。你能凭借自己辛苦积累的心智模型（mental model），在白板上画出一个软件系统的架构。你理解权衡——维护性 vs 优雅性、性能 vs 复杂度。

你对软件设计有直觉。**但你对机器学习还没有这种直觉。**

你知道这些工具存在，但你无法感知什么时候该用哪个。这份读物正是为了建立这种直觉。

<br>

## 💡 有什么不同

这不是教科书，也不是教程。它是一个**心智模型（mental model）**——你需要的抽象概念，让你能像推理软件系统那样推理机器学习（ML）系统。

每个概念都以**物理和工程类比（physical and engineering analogies）**为锚点：
- 神经元（neuron）如偏振滤光片（polarizing filter）
- 深度（depth）如折纸（paper folding）
- 梯度流（gradient flow）如管道阀门（pipeline valves）
- 链式法则（chain rule）如齿轮传动（gear train）
- 投影（projection）如影子（shadow）

这些类比不是装饰——它们是主要的解释方式，数学只是辅助细节。

重点在于**何时使用哪个工具以及为什么**——不仅是每个工具做什么，还有它所代表的设计决策（design decision）和隐含的权衡（tradeoffs）。

<br>

## 📐 涵盖内容

本读物分为三部分：

<br>

🧱 **第一部分——基础（Fundamentals）**

神经元（neuron），组合（composition）：深度和宽度如同折纸，学习即优化（learning as optimization）：导数（derivatives）、链式法则（chain rule）、反向传播（backprop），泛化（generalization），以及表征（representation）：特征作为方向（features as directions）、叠加（superposition）。

🏗️ **第二部分——架构（Architectures）**

组合规则族（combination rule family）：稠密（dense）、卷积（convolution）、循环（recurrence）、注意力（attention）、图操作（graph ops）、状态空间模型（SSMs），深入 Transformer：自注意力（self-attention）、前馈网络（FFN）作为体积查找（volumetric lookup）、残差连接（residual connections），编码（encoding），超越反向传播的学习规则（learning rules beyond backprop），训练框架（training frameworks）：监督式（supervised）、自监督式（self-supervised）、强化学习（RL）、GANs、扩散（diffusion），以及拓扑与问题的匹配（matching topology to problem）。

🚦 **第三部分——门控即控制系统（Gates as Control Systems）**

门控原语（gate primitives）：标量（scalar）、向量（vector）、矩阵（matrix），软逻辑组合（soft logic composition），分支与路由（branching and routing），前向传播中的递归（recursion within a forward pass），以及几何数学工具箱（geometric math toolbox）：投影（projection）、掩码（masking）、旋转（rotation）、插值（interpolation）。

<br>

## 📖 阅读方式

本读物是一个带有内嵌可视化的单一 Markdown 文件：

### **[ml-primer-zh.md](ml-primer-zh.md)**

<br>

跳转到特定主题：

| | 主题 | 涵盖内容 |
|---|-------|---------------|
| ⚡ | [神经元（The Neuron）](ml-primer-zh.md#-神经元neuron) | 从这里开始——点积（dot product）、偏置（bias）、非线性（nonlinearity） |
| 📄 | [组合（Composition）](ml-primer-zh.md#-组合composition深度宽度与折纸) | 深度能带来什么——折纸模型（paper folding model） |
| 📉 | [学习（Learning）](ml-primer-zh.md#-学习即优化learning-as-optimization) | 导数（derivatives）、链式法则（chain rule）、反向传播（backprop）、损失景观（loss landscape） |
| 🎯 | [泛化（Generalization）](ml-primer-zh.md#-泛化) | 为什么过参数化（overparameterized）的网络竟然能工作 |
| 🧠 | [表征（Representation）](ml-primer-zh.md#-表征representation网络究竟存储了什么) | 特征作为方向（features as directions）、叠加（superposition） |
| 🔀 | [组合规则（Combination Rules）](ml-primer-zh.md#-组合规则族) | 卷积（convolution） vs 注意力（attention） vs 循环（recurrence） vs 图（graph） vs SSM |
| 🤖 | [Transformer](ml-primer-zh.md#-transformer) | 自注意力（self-attention）、前馈网络（FFN）、残差连接（residual connections） |
| 🏋️ | [框架（Frameworks）](ml-primer-zh.md#%EF%B8%8F-训练框架frameworks) | 监督式（supervised）、自监督式（self-supervised）、强化学习（RL）、GANs、扩散（diffusion） |
| 🗺️ | [拓扑（Topology）](ml-primer-zh.md#%EF%B8%8F-为问题选择拓扑结构) | 架构与问题的匹配——实战案例 |
| 🧩 | [设计模式（Design Patterns）](ml-primer-zh.md#-设计模式design-patterns) | 常见问题 → 该用哪个工具 |
| 🚦 | [门控（Gates）](ml-primer-zh.md#-门控作为控制系统) | 从业者的门控和控制工具箱 |
| 🔧 | [诊断（Diagnostics）](ml-primer-zh.md#-附录诊断与修复训练问题) | 损失曲线（loss curve）症状、健全性检查（sanity checks）、学习率（LR）调优 |

<br>

完整主题大纲见：**[SYLLABUS_zh.md](SYLLABUS_zh.md)**

<br>

## 🧭 如何使用

本读物是通过对话构建的——每次一个概念，通过提问反复压力测试，直到心智模型（mental model）站得住脚。你可以用两种方式使用它：

<br>

**📚 自主阅读**

从头到尾，逐节阅读。当某个地方不太通时，停下来重新阅读它所依赖的章节。

本读物的设计使每个章节都为下一章节构建承重直觉（load-bearing intuition）。不要跳读——后面的章节假设你已经内化了前面的内容，而不仅仅是读过。

<br>

**💬 与 AI 代理进行交互式探索**

这是更强大的方式，也更接近本读物实际构建的过程。将本读物（或其中一节）提供给你喜欢的 AI 编程助手，然后通过对话进行探索：

```
Read ml-primer.md. I'm an engineer learning ML fundamentals.
Walk me through the section on [topic]. I want to understand
it well enough to reason about design decisions, not just
recite definitions. Push back if I get something wrong.
```

提"为什么"的问题。故意给出错误答案，看代理能否纠正你。要求具体例子。问如果改变一个条件会怎样。问两个概念之间有什么关系。

本读物为你和代理提供了共享的词汇和正确的概念框架——对话填补了静态文档无法覆盖的一切。

> 本读物是地图。对话是实地。

<br>

## 🖼️ 可视化

12 幅图，涵盖神经元（neurons）、激活函数（activation functions）、折纸（paper folding）、导数（derivatives）、链式法则（chain rule）、注意力（attention）、前馈网络体积查找（FFN volumetric lookup）、残差连接（residual connections）、点积（dot products）、损失景观（loss landscapes）、组合规则（combination rules）和门控操作（gating operations）。

所有图形均由 [`scripts/`](scripts/) 中的 Python 脚本生成。重新生成方式：

```bash
python3 scripts/01_neuron_hyperplane.py
python3 scripts/02_activation_functions.py
# ... 等等
```

需要 `matplotlib` 和 `numpy`。

<br>

## 📝 起源

本读物源于一位软件工程师与 Claude 之间的一次深入对话式探索，其中每个概念都通过提问进行了压力测试，类比被反复迭代直到精准，误解被实时纠正。

成果更接近一份浓缩的导师辅导（distilled mentorship），而非参考文档。

<br>

## 🤝 贡献

欢迎 PR。目标是高信噪比——如果你能更清楚地解释一个概念、修复一个错误、或添加一个填补空白的章节，请提交 PR。

保持以下风格：
- 直接、具体
- 类比优先于符号
- "何时使用"优先于"如何工作"

<br>

## 📄 许可证

MIT
