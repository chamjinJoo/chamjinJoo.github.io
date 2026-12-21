# **Wiener Process (Brownian Motion) and Itô Calculus**

![Wiener process](/images/blog-brownian.png)

## 1. Keys {#section-1}

|  |  |
|---|---|
| Marginal distribution | $W(t)\sim\mathcal N(0,t)$ |
| Increment | $W(t)-W(s)\sim\mathcal N(0,t-s)$ |
| Covariance | $\operatorname{Cov}(W(s),W(t))=\min(s,t)$ |
| Quadratic variation | $[W,W](t)=t$, $d[W,W](t)=dt$ |
| Itô integral | $\int_0^T g(s)dW(s)=\lim\sum_k g(t_k)\Delta W_k$ (simple process 또는 left-endpoint approximation) |
| Itô isometry | $\mathbb E[(\int_0^T g(s)dW(s))^2]=\int_0^T\mathbb E[g(s)^2]ds$ |
| Deterministic integrand | $\int_0^T g(s)dW(s)\sim\mathcal N(0,\int_0^T g(s)^2ds)$ |
| Constant integrand | $\int_0^T\sigma dW(s)=\sigma W(T)$ |
| Representative stochastic integrand | $\int_0^T W(s)dW(s)=\tfrac12(W(T)^2-T)$ |
| Itô formula | $dV=V_tdt+V_xdx+\tfrac12 V_{xx}d[x,x]$ |
| Quadratic variation of SDE | $dx=fdt+\sigma dW\implies d[x,x]=\sigma^2dt$ |
| Generator (time-inclusive) | $\mathcal AV=V_t+fV_x+\tfrac12\sigma^2V_{xx}$ |

Because the increment $dW$ of a Wiener process scales as $\sqrt{dt}$, the process has non-zero quadratic variation. Consequently, classical calculus fails, necessitating a stochastic integral with respect to $dW$ and a generalized chain rule incorporating second-order terms (Itô's lemma).

---

## 2. Definition and Distribution of Brownian Motion {#section-2}

### 2.1 Definition

Wiener process(또는 Brownian motion) $W(t,\omega)$에서 $t$를 고정하면 random variable, $\omega$를 고정하면 sample path가 된다. 이 process는 다음 네 가지 성질을 만족한다.

1. $W(0)=0$ a.s.
2. $t\mapsto W(t,\omega)$ is a.s. continuous.
3. Independent increments: 서로 겹치지 않는 시간 구간의 increment들은 서로 독립이다.
4. Stationary Gaussian increments: $0\le s<t$이면

$$
W(t)-W(s)\sim\mathcal N(0,t-s).
$$

Natural filtration을 $\mathcal F(t)=\sigma(W(s):0\le s\le t)$로 두면 $W(t)-W(s)$는 $\mathcal F(s)$와 독립이다. 따라서 $W$는 이 filtration에 adapted된 martingale이다.

$$
\mathbb E[W(t)\mid\mathcal F(s)]
=W(s)+\mathbb E[W(t)-W(s)\mid\mathcal F(s)]
=W(s).
$$

### 2.2 Symmetric Random Walk에서의 분포 유도

시간 간격을 $\Delta t=t/n$으로 두고, i.i.d. random variable $\xi_k$를

$$
\mathbb P(\xi_k=+1)=\mathbb P(\xi_k=-1)=\tfrac12
$$

로 정의한다. Scaled random walk는 다음과 같다.

$$
W_n(t)=\sum_{k=1}^n\sqrt{\Delta t}\,\xi_k
=\sqrt{t}\,\frac{1}{\sqrt n}\sum_{k=1}^n\xi_k.
$$

$\mathbb E[\xi_k]=0$, $\operatorname{Var}(\xi_k)=1$이므로

$$
\mathbb E[W_n(t)]=0,\qquad
\operatorname{Var}(W_n(t))=n\Delta t=t.
$$

By the Central Limit Theorem (CLT),

$$
\frac1{\sqrt n}\sum_{k=1}^n\xi_k
\xrightarrow{d}\mathcal N(0,1)
\quad\Longrightarrow\quad
W_n(t)\xrightarrow{d}\mathcal N(0,t).
$$

따라서 $W(t)\sim\mathcal N(0,t)$이다. 같은 scaling을 $[s,t]$에 적용하면 increment의 variance는 $t-s$가 된다.

---

## 3. Independent Increments and Covariance {#section-3}

### 3.1 Covariance 유도

$s\le t$라 하면

$$
\begin{aligned}
\operatorname{Cov}(W(t),W(s))
&=\mathbb E[W(t)W(s)]\\
&=\mathbb E[(W(t)-W(s)+W(s))W(s)]\\
&=\underbrace{\mathbb E[(W(t)-W(s))W(s)]}_{=0}
 +\mathbb E[W(s)^2].
\end{aligned}
$$

$W(0)=0$이고 구간 $[0,s]$와 $[s,t]$의 increment는 서로 독립이므로

$$
\mathbb E[(W(t)-W(s))W(s)]
=\mathbb E[W(t)-W(s)]\mathbb E[W(s)]=0.
$$

$W(s)\sim\mathcal N(0,s)$에서 $\mathbb E[W(s)^2]=s$이므로

$$
\boxed{\operatorname{Cov}(W(t),W(s))=\min(s,t).}
$$

**Key point:** Independent increments는 $W(s)$와 $W(t)$가 서로 독립이라는 뜻이 아니다. $W(t)$에는 과거의 누적 noise $W(s)$가 포함되어 있다.

### 3.2 Equality in Distribution vs. Pathwise Equality

Stationary increments로부터 다음 distributional equality가 성립한다.

$$
\boxed{W(t)-W(s)\overset{d}{=}W(t-s).}
$$

두 변수의 분포는 모두 $\mathcal N(0,t-s)$로 같지만, 같은 sample path 위에서 값까지 같다는(pathwise equality) 뜻은 아니다.

예를 들어 $W(2)-W(1)$과 $W(1)$은 서로 독립이고 동일한 분포를 갖지만, almost surely 서로 다른 값을 취한다.

---

## 4. Quadratic Variation {#section-4}

### 4.1 Definition and Proof

$[0,T]$의 uniform partition $t_k=kT/n$, $\Delta t=T/n$에 대해

$$
S_n=\sum_{k=0}^{n-1}(W(t_{k+1})-W(t_k))^2.
$$

Brownian motion의 independent Gaussian increments를 활용하면 분포상 다음과 같이 표현할 수 있다.

$$
\Delta W_k=\sqrt{T/n}\,Z_k,\qquad
Z_k\overset{\mathrm{iid}}\sim\mathcal N(0,1).
$$

$\mathbb E[Z_k^2]=1$, $\operatorname{Var}(Z_k^2)=2$이므로

$$
\mathbb E[S_n]=T,
\qquad
\operatorname{Var}(S_n)=n\cdot 2(T/n)^2=\frac{2T^2}{n}.
$$

따라서

$$
\mathbb E[(S_n-T)^2]=\frac{2T^2}{n}\to0
\quad\Longrightarrow\quad S_n\xrightarrow{L^2}T.
$$

이에 따라 convergence in probability도 성립한다. **$\mathbb E[S_n]=T$만으로는 $S_n\to T$를 증명할 수 없다.**

**Almost-sure convergence:** 이는 uniform partition의 전체 sequence에서도 성립한다. $Y_k=Z_k^2-1$이면 $\mathbb E[Y_k]=0$, $\mathbb E[Y_k^2]=2$, $\mathbb E[Y_k^4]=60$이다. Independence에 의해

$$
\mathbb E[(S_n-T)^4]
=\left(\frac{T}{n}\right)^4
\left(60n+6\binom n2\cdot 4\right)
=T^4\left(\frac{12}{n^2}+\frac{48}{n^3}\right).
$$

By Markov's inequality, 모든 $\varepsilon>0$에 대해

$$
\sum_{n=1}^{\infty}\mathbb P(|S_n-T|>\varepsilon)
\le \frac1{\varepsilon^4}
\sum_{n=1}^{\infty}\mathbb E[(S_n-T)^4]<\infty.
$$

Borel–Cantelli lemma를 적용하면 $S_n\to T$ a.s.가 성립한다. 각 $n$ 내부에서 increment들이 독립이면 충분하며, 서로 다른 $n$에 대한 $S_n$끼리 독립일 필요는 없다. 따라서 이 uniform partition에 대해

$$
\boxed{[W,W](T)=T\quad\text{a.s.}}
$$

### 4.2 Meaning of $d[W,W](t)=dt$

$[W,W](T)$는 시각 $T$까지의 sum of squared increments의 극한이다. $d[W,W](t)=dt$는 그 누적량의 infinitesimal change를 나타낸다.

$$
d[W,W](t)=dt,\qquad (dW(t))^2=dt.
$$

두 번째 식은 stochastic calculus에서 쓰는 shorthand notation이며, 각 작은 구간에서 $(\Delta W)^2=\Delta t$가 정확히 성립한다는 뜻은 아니다.

Differentiable path에서는 $\Delta x=O(\Delta t)$이므로 $\sum(\Delta x)^2=O(\Delta t)\to0$이다. 반면 Brownian motion의 increment는 $O(\sqrt{\Delta t})$이므로 $\sum(\Delta W)^2\to T$가 된다. 이는 sample path가 연속이지만 a.s. nowhere differentiable하다는 성질과 연결된다.

---

## 5. SDE and Brownian Motion {#section-5}

Controlled SDE는 다음과 같이 쓸 수 있다.

$$
dx(t)=f(t,x(t),u(t))dt+\sigma(t,x(t),u(t))dW(t),
\qquad x(0)=x_0.
$$

- $f$: drift. 현재 state 및 control에 따른 평균적인 변화 방향.
- $\sigma$: diffusion coefficient. Random perturbation의 방향과 크기.
- $W$: 시간에 따른 stochastic variation의 원천.

여기서 $dW(t)/dt$는 일반적인 도함수가 아니다. SDE의 엄밀한 의미는 다음 integral equation으로 주어진다.

$$
x(t)=x_0+\int_0^t f(s,x(s),u(s))ds
+\int_0^t\sigma(s,x(s),u(s))dW(s).
$$

Brownian noise는 독립적인 Gaussian shock이 시간에 따라 누적되는 모델이다. Euler–Maruyama discretization은 다음과 같다.

$$
x_{k+1}\approx x_k+f_k\Delta t
+\sigma_k\sqrt{\Delta t}\,\xi_k,
\qquad \xi_k\sim\mathcal N(0,I).
$$

Drift는 $O(\Delta t)$, stochastic increment는 $O(\sqrt{\Delta t})$이다. 바로 이 scaling의 차이가 stochastic dynamics와 control problem의 출발점이 된다.

**Control perspective:** $u(t)=\pi(t,x(t))$에서 policy $\pi$가 deterministic하더라도 state $x(t)$가 stochastic하면 control $u(t)$도 stochastic하다. 이때 $u(t)$는 미래 noise에 의존하지 않아야 한다(non-anticipating). $\sigma$가 state에 의존하면 일반적으로 multiplicative noise가 되며, 이때 state가 반드시 Gaussian인 것은 아니다.

---

## 6. Stochastic Integration: PWZ and Itô Integral {#section-6}

### 6.1 Motivation

Brownian path의 irregularity 때문에 적분은 적절한 sum의 극한으로 정의한다. 이때 **integrand를 evaluate하는 시점**이 결과를 결정한다.

$$
I(T)=\int_0^T g(s)dW(s).
$$

고정된 $T$에서 $I(T)$는 random variable이고, $T$의 함수로 보면 stochastic process다. Brownian path는 finite variation이 아니므로 일반적인 Riemann–Stieltjes integral을 임의의 integrand에 적용할 수 없다. 따라서 구간의 left-endpoint, right-endpoint, midpoint 중 어디에서 evaluate할지 명시해야 한다.

### 6.2 Paley–Wiener–Zygmund (PWZ) Integral

$g$를 smooth deterministic functions $g_m$으로 $L^2$ 근사한다. 각 $g_m$에 대해 integration by parts를 이용해

$$
I_m=g_m(T)W(T)-g_m(0)W(0)
-\int_0^T W(s)g'_m(s)ds
$$

로 정의한 뒤, $L^2(\Omega)$에서 limit을 취한다.

$$
\int_0^T g(s)dW(s):=\lim_{m\to\infty}^{L^2(\Omega)} I_m.
$$

이렇게 하면 deterministic square-integrable function에 대한 Brownian integral을 정의할 수 있다.

### 6.3 Itô Integral

Itô integral은 stochastic integrand까지 허용한다. 먼저 simple adapted process를

$$
g(s)=\sum_{k=0}^{n-1}g_k\mathbf1_{[t_k,t_{k+1})}(s),
\qquad g_k\text{ is }\mathcal F(t_k)\text{-measurable}
$$

로 두면 다음과 같이 정의된다.

$$
\boxed{
\int_0^T g(s)dW(s)
=\sum_{k=0}^{n-1}g_k\underbrace{(W(t_{k+1})-W(t_k))}_{\Delta W_k}.
}
$$

$g_k$는 구간 시작 시점의 정보로 결정된다. 따라서 $g_k=W(t_k)$는 가능하지만, 미래 값을 쓰는 $g_k=W(t_{k+1})$는 Itô sum에 사용할 수 없다.

일반적인 predictable(또는 적절한 progressively measurable) process $g$에 대해서는 simple process들로 근사하여 확장한다. 기본적인 square-integrability 조건은 다음과 같다.

$$
\mathbb E\left[\int_0^T |g(s)|^2ds\right]<\infty.
$$

**Three key properties**

$$
\mathbb E\left[\int_0^T g(s)dW(s)\right]=0 \qquad\text{(Eq. 4)}
$$

$$
\mathbb E\left[\left(\int_0^T g(s)dW(s)\right)^2\right]
=\int_0^T\mathbb E[g(s)^2]ds \qquad\text{(Eq. 5)}
$$

$$
\mathbb E\left[\int_0^t g(s)dW(s)\mid\mathcal F(\tau)\right]
=\int_0^\tau g(s)dW(s),\quad 0\le\tau\le t \qquad\text{(Eq. 7)}
$$

두 번째는 Itô isometry, 세 번째는 deterministic time에 대한 martingale property다. Mean이 0이므로 isometry의 좌변은 곧 variance다.

$g_k$는 현재 정보로 정해지고 $\Delta W_k$는 그 정보와 독립이다. 따라서 $\mathbb E[g_k\Delta W_k]=0$이며, 서로 다른 구간의 cross term도 conditional expectation을 취하면 0이 된다.

### 6.4 Distribution of Itô Integral: Gaussianity and Integrand

Deterministic square-integrable integrand의 Itô integral은 Gaussian이다. Simple function $g$에서는 독립적인 Gaussian increment들의 linear combination이기 때문이다.

$$
\sum_k g_k\Delta W_k
\sim\mathcal N\left(0,\sum_k g_k^2\Delta t_k\right).
$$

$L^2$ 근사로 확장하면

$$
\boxed{
\int_0^T g(s)dW(s)
\sim\mathcal N\left(0,\int_0^T g(s)^2ds\right).
}
$$

반면 stochastic $g$에 대해서는 일반적으로 Gaussian이 아니다. 대표적인 반례는 다음과 같다.

$$
\int_0^T W(s)dW(s)=\frac12(W(T)^2-T).
$$

$T>0$일 때 이 변수는 $-T/2$보다 작을 수 없으므로 non-degenerate Gaussian 분포가 될 수 없다. Mean과 variance가 존재한다고 해서 반드시 Gaussian인 것은 아니다.

### 6.5 Constant vs. Nonconstant Integrand

$\sigma$가 deterministic constant이면 partition 크기와 관계없이

$$
\begin{aligned}
\sum_{k=0}^{n-1}\sigma\Delta W_k
&=\sigma\sum_{k=0}^{n-1}(W(t_{k+1})-W(t_k))\\
&=\sigma(W(T)-W(0))=\sigma W(T).
\end{aligned}
$$

따라서

$$
\int_0^T\sigma dW(s)=\sigma W(T)\quad\text{a.s.}
$$

이는 equality in distribution이 아니라 같은 Brownian motion 위에서 성립하는 pathwise equality다. 따라서 mean은 0, variance는 $\sigma^2 T$이며 분포도 곧바로 구할 수 있다.

반면 $g_k$가 변하면

$$
\sum_k g_k\Delta W_k
=g_{n-1}W(T)-g_0W(0)
-\sum_{k=1}^{n-1}(g_k-g_{k-1})W(t_k).
$$

이 경우 중간 항은 cancel out되지 않는다. 다만 nonconstant integrand라도 integration by parts나 Itô formula로 단순화되는 경우가 있다.

---

## 7. Itô Formula and Exact Differential {#section-7}

### 7.1 Itô Formula

Itô formula는 $V(t,x(t))$에 대한 stochastic chain rule이다. $V(t,x)$는 시간과 현재 state의 함수이며, 시간에 대해 once, state에 대해 twice continuously differentiable하다고 가정한다($C^{1,2}$).

Scalar SDE $dx(t)=f(t,x(t))dt+\sigma(t,x(t))dW(t)$에서

$$
\boxed{
dV(t,x(t))
=\partial_t V\,dt+\partial_x V\,dx(t)
+\frac12\partial_x^2V\,d[x,x](t)
}
$$

이고

$$
[x,x](T)=\int_0^T\sigma(s,x(s))^2ds,
\qquad d[x,x](t)=\sigma(t,x(t))^2dt.
$$

따라서

$$
dV=
\left(\partial_t V+f\partial_xV
+\frac12\sigma^2\partial_x^2V\right)dt
+\sigma\partial_xV\,dW(t).
$$

**Second-order term이 남는 이유:** $dW$는 $O(\sqrt{dt})$이므로 $(\sigma dW)^2$가 $O(dt)$로 남는다. $(dt)^2=dt\,dW=0$, $(dW)^2=dt$는 이 quadratic variation을 계산하기 위한 heuristic rule이다.

Vector SDE에서는 $W(t)\in\mathbb R^d$, $x(t)\in\mathbb R^n$, $\sigma\in\mathbb R^{n\times d}$이고

$$
d[x_i,x_j](t)=(\sigma\sigma^\top)_{ij}dt.
$$

그러므로 Eq. (9)의 second-order term은 다음과 같이 표현된다.

$$
\frac12\sum_{i,j=1}^n
\partial_{x_i x_j}V\,(\sigma\sigma^\top)_{ij}\,dt
=\frac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2 V)dt.
$$

### 7.2 Itô Integral vs. Itô Formula

- Itô integral은 $\int g(s)dW(s)$를 정의한다.
- Itô formula는 앞서 정의한 integral과 quadratic variation을 사용해 $V(t,x(t))$의 변화를 drift와 Itô integral의 합으로 나타낸다.

### 7.3 Integrating an Exact Differential: $d(W(t)^2)$

$V(w)=w^2$, $V'(w)=2w$, $V''(w)=2$를 적용하면

$$
d(W(t)^2)=2W(t)dW(t)+dt.
$$

이를 적분하면

$$
\begin{aligned}
\int_0^T d(W(s)^2)&=\int_0^T2W(s)dW(s)+\int_0^T ds,\\
W(T)^2-W(0)^2&=2\int_0^T W(s)dW(s)+T.
\end{aligned}
$$

$W(0)=0$이므로

$$
\boxed{\int_0^T W(s)dW(s)=\frac{W(T)^2-T}{2}.}
$$

$\int_0^T d(W(s)^2)$는 $W^2$에 대한 적분이므로 각 partition에서

$$
\sum_{k=0}^{n-1}1\cdot (W(t_{k+1})^2-W(t_k)^2)
=W(T)^2-W(0)^2
$$

가 되어 항들이 정확히 cancel out된다. 이때 $W^2$가 differentiable할 필요는 없다. Itô formula는 **$d(W^2)$를 $dW$와 $dt$로 전개할 때** 사용된다.

### 7.4 Direct Derivation via Definition and Telescoping

각 구간마다 성립하는 identity는 다음과 같다.

$$
W(t_{k+1})^2-W(t_k)^2
=2W(t_k)\Delta W_k+(\Delta W_k)^2.
$$

모든 구간을 더하면

$$
W(T)^2-W(0)^2
=2\sum_k W(t_k)\Delta W_k+\sum_k(\Delta W_k)^2.
$$

좌변은 telescoping sum으로 정확히 상쇄된다. 우변의 첫 번째 항은 Itô integral의 left-endpoint approximation, 두 번째 항은 quadratic variation이다. Limit을 취하면

$$
W(T)^2-W(0)^2=2\int_0^T W(s)dW(s)+T.
$$

이는 $V(w)=w^2$에 대한 Itô formula의 직접적인 유도다. Right-endpoint를 쓰면 correction term이 달라지므로 evaluation point를 반드시 명시해야 한다.

---

## 8. Applications: OU Process and Geometric Brownian Motion {#section-8}

### 8.1 Ornstein–Uhlenbeck (OU) Process

Mean-reverting OU process는 ($a>0$, $\sigma>0$)

$$
dx(t)=a(\theta-x(t))dt+\sigma dW(t).
$$

$y(t)=x(t)-\theta$로 두면 $dy(t)=-ay(t)dt+\sigma dW(t)$가 된다. Integrating factor $V(t,y)=e^{at}y$에 Itô formula를 적용하면

$$
\begin{aligned}
d(e^{at}y(t))
&=ae^{at}y(t)dt+e^{at}dy(t)
+\tfrac12\underbrace{V_{yy}}_{=0}d[y,y](t)\\
&=\sigma e^{at}dW(t).
\end{aligned}
$$

양변을 적분하고 rearrange하면 다음과 같다.

$$
\boxed{
x(t)=x_0e^{-at}+\theta(1-e^{-at})
+\int_0^t \sigma e^{-a(t-s)}dW(s).
}
$$

고정된 $t$에서 integrand가 deterministic function이므로(deterministic $x_0$ 가정)

$$
\begin{aligned}
\mathbb E[x(t)]&=\theta+(x_0-\theta)e^{-at},\\
\operatorname{Var}(x(t))&=\frac{\sigma^2}{2a}(1-e^{-2at}).
\end{aligned}
$$

따라서 $x(t)$도 Gaussian이다. 여기서는 integrating factor가 $y$에 대해 linear라 $V_{yy}=0$이므로 ODE 방식과 결과가 같다. 하지만 일반적인 SDE에서는 Itô의 second-order term을 반드시 확인해야 한다.

#### Time-Correlated OU Action Noise in RL

$\theta=0$인 경우 Euler discretization은 다음과 같다.

$$
\epsilon_{k+1}=(1-a\Delta t)\epsilon_k
+\sigma\sqrt{\Delta t}\,\xi_k,
\qquad \xi_k\overset{\mathrm{iid}}\sim\mathcal N(0,1).
$$

시간 간격 $\Delta t$에 대한 exact transition은

$$
\epsilon_{k+1}=e^{-a\Delta t}\epsilon_k
+\sigma\sqrt{\frac{1-e^{-2a\Delta t}}{2a}}\,\xi_k.
$$

Time correlation은 이전의 **realization** $\epsilon_k$가 현재 값에 영향을 주기 때문에 발생한다. Stationary state의 OU process에서는

$$
\operatorname{Cov}(\epsilon(s),\epsilon(t))
=\frac{\sigma^2}{2a}e^{-a|t-s|},
\qquad
\operatorname{Corr}(\epsilon(s),\epsilon(t))=e^{-a|t-s|}.
$$

$a$가 클수록 과거 값의 영향이 빨리 줄어든다. 다만 이러한 time correlation만으로 특정 RL task의 exploration 성능을 단정할 수는 없다.

### 8.2 Geometric Brownian Motion (GBM)

$$
dx(t)=ax(t)dt+\sigma x(t)dW(t),\quad x_0>0.
$$

$V(x)=\ln x$를 사용한다. $V_x=1/x$, $V_{xx}=-1/x^2$이고

$$
d[x,x](t)=\sigma^2x(t)^2dt.
$$

Itô formula를 적용하면

$$
\begin{aligned}
d\ln x(t)
&=\frac{1}{x(t)}dx(t)
-\frac{1}{2x(t)^2}d[x,x](t)\\
&=a\,dt+\sigma dW(t)-\frac12\sigma^2dt\\
&=(a-\tfrac12\sigma^2)dt+\sigma dW(t).
\end{aligned}
$$

우변의 stochastic integrand가 constant이므로 Section 6.5의 telescoping을 적용할 수 있다.

$$
\ln x(t)-\ln x_0=(a-\tfrac12\sigma^2)t+\sigma W(t).
$$

따라서 Eq. (22)는 다음과 같다.

$$
\boxed{x(t)=x_0\exp\left((a-\tfrac12\sigma^2)t+\sigma W(t)\right).}
$$

$\ln$을 사용하려면 해가 양수여야 한다. 양의 영역에서 Itô formula를 적용한 뒤 positivity를 확인하거나, 구한 양의 해가 원래 SDE를 만족하는지 검증하면 된다.

| Method | Result |
|---|---|
| Incorrect ODE-style chain rule | $x_0e^{at+\sigma W(t)}$ |
| Correct Itô calculus | $x_0e^{(a-\sigma^2/2)t+\sigma W(t)}$ |

이 차이는 $V_{xx}\ne0$에서 비롯된 **Itô correction** $-\frac12\sigma^2t$ 때문이다. Itô 해의 mean은 $x_0e^{at}$, correction term을 빠뜨린 해의 mean은 $x_0e^{(a+\sigma^2/2)t}$로 서로 다르다.

GBM의 분포는 Gaussian이 아니라 log-normal이다. 구동하는 Brownian motion이 Gaussian이어도 state의 분포는 달라질 수 있다.

---

## 9. Generator and Dynkin's Formula {#section-9}

Itô formula의 drift term을 operator로 묶으면(time derivative 포함 $\mathcal A$로 표기)

$$
\mathcal AV(t,x)
=\partial_t V+\nabla_xV^\top f
+\frac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2 V).
$$

즉, 다음과 같이 쓸 수 있다.

$$
dV(t,x(t))=\mathcal AV(t,x(t))dt
+\nabla_xV(t,x(t))^\top\sigma(t,x(t))dW(t).
$$

양변을 적분한 뒤 필요한 integrability 조건 아래 stochastic integral의 mean-zero property를 적용하면

$$
\mathbb E[V(T,x(T))\mid x(0)=x_0]-V(0,x_0)
=\mathbb E\left[\int_0^T\mathcal AV(s,x(s))ds\mid x(0)=x_0\right].
$$

이것이 deterministic time에 대한 Dynkin's formula다. Spatial generator $\mathcal L$에는 $\partial_t V$가 없으므로, 여기서는 $\mathcal A=\partial_t+\mathcal L$로 표기한다.

**Connection to stochastic control:** Generator는 value function의 time evolution과 drift·diffusion 효과를 함께 나타낸다. 따라서 HJB equation에 $\tfrac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2V)$ 항이 등장한다. 종료 시점을 stopping time으로 바꾸려면 optional stopping theorem과 integrability 조건을 확인해야 한다.