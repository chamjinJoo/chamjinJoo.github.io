# Reproducing Kernel Hilbert Space

Reproducing Kernel Hilbert Space & Representer Theorem

## What is the *RKHS?*

a specific **type of function space** where you can treat a **function's value at a point** 
as an **inner product**.

$f(x_1)=\mathbf v^\top \mathbf w$

When two functions belong to RKHS,
if the two functions are "close" in the space's metric, their values at any given point $x$ are also close. 

- ***Hilbert Space, $\mathcal H$***?

    Preliminary: inner product space

    real or complex ***inner product space*** that is also a complete metric space w.r.t. distance function induced by inner product.

    ⇒ inner product로 norm을 정의하고, 두 원소 간의 distance $d(x,y)=\|x-y\|$를 정의할 수 있으니 metric space.


## Intuition of *RKHS*

![RKHS feature map and kernel diagram](/images/blog-rkhs.png)

*RKHS*에서 *Hilbert space* $\mathcal H$의 원소들은 함수이다.

$\mathcal H$에 속한 함수 $f$ $(\mathcal X\rightarrow \mathbb{R})$를 넣으면 $x\in 정의역$ 에서의 값을 반환해주는 evaluation function  $L_x$이 있다고 하면 다음을 만족,

$$
L_x(f)=f(x)=\langle f,K_x \rangle_{\mathcal H} \text{ for all } f\in\mathcal H.
$$

⇒ “$L_x$에 input $f$를 넣는 것” = “함수 $f$에 $x$를 대입” = “$f$를 Hilbert space내의 한 원소 $K_x \ (\mathcal X\rightarrow \mathbb{R})$와 내적”

⇒ ***Reproducing Property***

그렇다면 이 *reproducing kernel* $K_x$는 무엇일까.
for any two element $x,y \in \mathcal X$ (note: we can rewrite the pair as $x_1, x_2$) , reproducing property로 정의된 두 kernel $K_x,K_y \in \mathcal H$  satisfy

$$
L_x(f)=\langle f,K_x \rangle_{\mathcal H}=f(x)\text{ for all } f\in\mathcal H \\ L_y(f)=\langle f,K_y \rangle_{\mathcal H}=f(y) \text{ for all } f\in\mathcal H
$$

한편 kernel도 함수니까

$$
L_x(K_y)=\langle K_y,K_x \rangle_{\mathcal H}=K_y(x)\text{ for all } f\in\mathcal H \\ L_y(K_x)=\langle K_x,K_y \rangle_{\mathcal H}=K_x(y) \text{ for all } f\in\mathcal H
$$

inner product는 symmetric하므로 $\langle K_y,K_x \rangle_{\mathcal H} = \langle K_x,K_y \rangle_{\mathcal H}$

⇒ Define ***reproducing kernel*** $K:\mathcal X \times\mathcal X \rightarrow \mathbb{R}$ as

$$
K(x,y)=\langle K_x,K_y\rangle_{\mathcal H}=\langle K_y,K_x\rangle_{\mathcal H}=K(y,x)
$$

Reproducing kernel $K$은 symmetric, positive-definite하고, $\mathcal X$의 두 원소 $x,y$를 받아 실수값을 반환하는 함수이다. 또한 $K$는 고유한 ***reproducing kernel Hilbert space***를 정의

Note: Gaussian RBF $\exp({-\displaystyle\frac{(x_0-x)^2}{2}})$의 RKHS는
 $\mathcal H=\{f:\mathbb{R}\rightarrow \mathbb{R} \mid f(x)=\sum^\infty_{n=0}a_n\frac{x^n}{ \sqrt {n!}}e^{-\frac{x^2}{2}}, \sum^\infty_{n=0}|a_n|^2\leq\infty\}$

$\langle f,g \rangle = \langle\sum^\infty_{n=0}a_n\frac{x^n}{ \sqrt {n!}}e^{-\frac{x^2}{2}} , \sum^\infty_{n=0}b_n\frac{x^n}{ \sqrt {n!}}e^{-\frac{x^2}{2}}\rangle=\sum^\infty_{n=0}a_nb_n$

⇒ Gaussian Kernel을 다루는 것은 function in infinite-dimensional space를 다루는 것과 같음.

(Example 2 starting from 8:30)
