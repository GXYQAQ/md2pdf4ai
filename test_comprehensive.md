# 全面测试文档

这是一个综合测试文档，包含各种 Markdown 和 LaTeX 语法，用于验证 handwriting-pdf 技能的渲染效果。

## 一、标题层级测试

### 三级标题（h3）

四级标题不支持，应显示为普通文本。

#### 四级标题

**粗体文本测试**：这段话包含**粗体**文字，以及**步骤一**、**步骤二**等常见用法。

普通文字和**粗体**混合出现。

## 二、行内公式测试

### 2.1 简单行内公式

著名的质能方程 $E = mc^2$ 是爱因斯坦提出的。

一元二次方程 $ax^2 + bx + c = 0$ 的求根公式为 $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$。

### 2.2 带希腊字母的行内公式

角度 $\alpha$ 和 $\beta$ 满足 $\alpha + \beta = \pi$。

圆周率 $\pi \approx 3.14159$，自然常数 $e \approx 2.71828$。

### 2.3 带运算符的行内公式

极限 $\lim_{x \to 0} \frac{\sin x}{x} = 1$

求和 $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$

积分 $\int_{0}^{\infty} e^{-x^2} dx = \frac{\sqrt{\pi}}{2}$

### 2.4 带矩阵符号的行内公式

向量 $\mathbf{x} = (x_1, x_2, \ldots, x_n)^T$

行列式 $\det(A) \neq 0$ 时矩阵可逆。

## 三、块级公式测试

### 3.1 简单块级公式

$$
E = mc^2
$$

$$
ax^2 + bx + c = 0
$$

### 3.2 分数公式

$$
\frac{dy}{dx} = \lim_{\Delta x \to 0} \frac{f(x + \Delta x) - f(x)}{\Delta x}
$$

$$
\frac{1}{2} + \frac{1}{3} = \frac{5}{6}
$$

### 3.3 求和与积分

$$
\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}
$$

$$
\int_{-\infty}^{\infty} e^{-x^2} dx = \sqrt{\pi}
$$

### 3.4 带粗体向量

$$
\mathbf{F} = m\mathbf{a}
$$

$$
\mathbf{x} = A^{-1}\mathbf{b}
$$

## 四、方程组测试（cases）

### 4.1 二元一次方程组

$$
\begin{cases}
x + y = 5 \\
x - y = 1
\end{cases}
$$

### 4.2 三元一次方程组

$$
\begin{cases}
2x + y - z = 8 \\
-3x - y + 2z = -11 \\
-2x + y + 2z = -3
\end{cases}
$$

### 4.3 带下标的方程组

$$
\begin{cases}
a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n = b_1 \\
a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n = b_2 \\
\vdots \\
a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n = b_m
\end{cases}
$$

## 五、矩阵测试（bmatrix）

### 5.1 2x2 矩阵

$$
\begin{bmatrix}
1 & 2 \\
3 & 4
\end{bmatrix}
$$

### 5.2 3x3 矩阵

$$
\begin{bmatrix}
1 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{bmatrix}
$$

### 5.3 增广矩阵

$$
[A|b] = \begin{bmatrix}
2 & 1 & -1 & \vert & 8 \\
-3 & -1 & 2 & \vert & -11 \\
-2 & 1 & 2 & \vert & -3
\end{bmatrix}
$$

### 5.4 带分数的矩阵

$$
\begin{bmatrix}
1 & \frac{1}{2} & \frac{1}{3} \\
\frac{1}{2} & \frac{1}{3} & \frac{1}{4} \\
\frac{1}{3} & \frac{1}{4} & \frac{1}{5}
\end{bmatrix}
$$

## 六、圆括号矩阵测试（pmatrix）

### 6.1 列向量

$$
\begin{pmatrix} x \\ y \\ z \end{pmatrix}
$$

### 6.2 行向量

$$
\begin{pmatrix} x_1 & x_2 & \cdots & x_n \end{pmatrix}
$$

### 6.3 混合表达式

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}
$$

## 七、混合内容测试

### 7.1 文字中混合公式

已知矩阵 $A$ 满足 $A\mathbf{x} = \lambda\mathbf{x}$，其中 $\lambda$ 是特征值，$\mathbf{x}$ 是特征向量。

对于方程组 $A\mathbf{x} = \mathbf{b}$，当 $\det(A) \neq 0$ 时，解为 $\mathbf{x} = A^{-1}\mathbf{b}$。

### 7.2 公式前后有文字

上述公式中，由 $R_2$ 得 $\frac{1}{2}y + \frac{1}{2}z = 1$，代入 $z = -1$ 可得：

$$
\frac{1}{2}y - \frac{1}{2} = 1 \implies y = 3
$$

然后回代到 $R_1$：$2x + y - z = 8$，代入 $y = 3, z = -1$：

$$
2x + 3 + 1 = 8 \implies x = 2
$$

因此方程组的解为：

$$
\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 2 \\ 3 \\ -1 \end{pmatrix}
$$

## 八、表格测试

| 方法 | 适用范围 | 计算复杂度 |
|------|----------|-----------|
| 高斯消元法 | 一般线性方程组 | $O(n^3)$ |
| 克拉默法则 | 方阵且行列式非零 | $O(n!)$ |
| 矩阵求逆法 | 方阵且可逆 | $O(n^3)$ |
| 迭代法 | 大型稀疏矩阵 | $O(n^2)$ |

## 九、分隔线测试

以上是主要内容。下面是分隔线测试：

---

分隔线之后的内容。

***

双分隔线。

## 十、空行与间距测试

第一段文字。

第二段文字（中间有一个空行）。



第三段文字（中间有两个空行）。

## 十一、复杂综合公式

### 11.1 泰勒展开

$$
f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n
$$

### 11.2 欧拉公式

$$
e^{i\pi} + 1 = 0
$$

### 11.3 正态分布

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}
$$

### 11.4 拉普拉斯变换

$$
\mathcal{L}\{f(t)\} = \int_{0}^{\infty} e^{-st} f(t) dt
$$

## 十二、各种符号测试

### 12.1 关系符号

$\neq$ $\equiv$ $\approx$ $\sim$ $\propto$ $\perp$

$\leq$ $\geq$ $\ll$ $\gg$

### 12.2 集合符号

$\in$ $\notin$ $\subset$ $\supset$ $\subseteq$ $\supseteq$

$\cup$ $\cap$ $\emptyset$ $\forall$ $\exists$

### 12.3 箭头符号

$\rightarrow$ $\leftarrow$ $\Rightarrow$ $\Leftarrow$ $\Longrightarrow$

$\leftrightarrow$ $\mapsto$ $\to$ $\gets$

### 12.4 运算符号

$\times$ $\div$ $\pm$ $\mp$ $\cdot$ $\circ$

$\infty$ $\partial$ $\nabla$ $\prime$

### 12.5 根式

$\sqrt{2}$ $\sqrt{x^2 + y^2}$ $\sqrt[3]{8}$

