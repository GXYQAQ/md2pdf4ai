# 线性方程组的解法

## 一、线性方程组的基本形式

一个包含 n 个未知数、m 个方程的线性方程组可以写成：

$$
\begin{cases}
a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n = b_1 \\
a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n = b_2 \\
\vdots \\
a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n = b_m
\end{cases}
$$

矩阵形式表示为：

$$
A\mathbf{x} = \mathbf{b}
$$

其中 A 是 m × n 系数矩阵，x 是未知数向量，b 是常数向量。

## 二、高斯消元法

高斯消元法是求解线性方程组最经典的方法之一。下面通过一个具体例子来说明。

### 例题
求解方程组：

$$
\begin{cases}
2x + y - z = 8 \\
-3x - y + 2z = -11 \\
-2x + y + 2z = -3
\end{cases}
$$

### 解题步骤

**步骤1：写出增广矩阵**

$$
[A|b] = \begin{bmatrix}
2 & 1 & -1 & \vert & 8 \\
-3 & -1 & 2 & \vert & -11 \\
-2 & 1 & 2 & \vert & -3
\end{bmatrix}
$$

**步骤2：消去第一列**

$R_2 \leftarrow R_2 + \frac{3}{2}R_1$：

$$
\begin{bmatrix}
2 & 1 & -1 & \vert & 8 \\
0 & \frac{1}{2} & \frac{1}{2} & \vert & 1 \\
-2 & 1 & 2 & \vert & -3
\end{bmatrix}
$$

$R_3 \leftarrow R_3 + R_1$：

$$
\begin{bmatrix}
2 & 1 & -1 & \vert & 8 \\
0 & \frac{1}{2} & \frac{1}{2} & \vert & 1 \\
0 & 2 & 1 & \vert & 5
\end{bmatrix}
$$

**步骤3：消去第二列**

$R_3 \leftarrow R_3 - 4R_2$：

$$
\begin{bmatrix}
2 & 1 & -1 & \vert & 8 \\
0 & \frac{1}{2} & \frac{1}{2} & \vert & 1 \\
0 & 0 & -1 & \vert & 1
\end{bmatrix}
$$

**步骤4：回代求解**

由 $R_3$ 得：$-z = 1$，即 $z = -1$

由 $R_2$ 得：$\frac{1}{2}y + \frac{1}{2}z = 1$，代入 $z = -1$：

$$
\frac{1}{2}y - \frac{1}{2} = 1 \implies y = 3
$$

由 $R_1$ 得：$2x + y - z = 8$，代入 $y = 3, z = -1$：

$$
2x + 3 + 1 = 8 \implies x = 2
$$

因此，方程组的解为：

$$
\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 2 \\ 3 \\ -1 \end{pmatrix}
$$

## 三、克拉默法则

对于 n × n 的方阵，如果 det(A) ≠ 0，则可用克拉默法则求解：

$$
x_i = \frac{\det(A_i)}{\det(A)}
$$

其中 $A_i$ 是将 A 的第 i 列替换为 b 得到的矩阵。

## 四、矩阵求逆法

对于方阵方程组，解可表示为：

$$
\mathbf{x} = A^{-1}\mathbf{b}
$$

其中 $A^{-1}$ 是 A 的逆矩阵，满足 $AA^{-1} = A^{-1}A = I$。

## 五、总结

| 方法 | 适用范围 | 计算复杂度 |
|------|----------|-----------|
| 高斯消元法 | 一般线性方程组 | $O(n^3)$ |
| 克拉默法则 | 方阵且行列式非零 | $O(n!)$ |
| 矩阵求逆法 | 方阵且可逆 | $O(n^3)$ |
| 迭代法 | 大型稀疏矩阵 | $O(n^2)$ per iteration |

对于实际应用，高斯消元法是最常用的方法，而迭代法适用于大规模稀疏线性方程组。
