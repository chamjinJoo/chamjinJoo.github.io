# Brownian Motion / Wiener Process 복습 노트

**Lecture 7: Brownian motion, stochastic integration, Itô calculus, SDE**

## 목차

1. [핵심 공식](#section-1)
2. [Brownian motion의 정의와 분포](#section-2)
3. [Independent increments와 covariance](#section-3)
4. [Quadratic variation](#section-4)
5. [SDE와 Brownian motion](#section-5)
6. [Stochastic integration: PWZ와 Itô integral](#section-6)
7. [Itô formula와 exact differential](#section-7)
8. [응용: OU process, geometric Brownian motion](#section-8)
9. [Generator와 Dynkin's formula](#section-9)

---

## 1. 핵심 공식 {#section-1}

표준 1차원 Brownian motion, $0\le s\le t$, 필요한 적분가능성 조건을 가정한다.

| 개념 | 기억할 식 |
|---|---|
| Marginal distribution | $W(t)\sim\mathcal N(0,t)$ |
| Increment | $W(t)-W(s)\sim\mathcal N(0,t-s)$ |
| Covariance | $\operatorname{Cov}(W(s),W(t))=\min(s,t)$ |
| Quadratic variation | $[W,W](t)=t$, $d[W,W](t)=dt$ |
| Itô integral | $\int_0^T g(s)dW(s)=\lim\sum_k g(t_k)\Delta W_k$ (단순 과정 근사 또는 적절한 left-point 근사) |
| Itô isometry | $\mathbb E[(\int_0^T g(s)dW(s))^2]=\int_0^T\mathbb E[g(s)^2]ds$ |
| Deterministic integrand | $\int_0^T g(s)dW(s)\sim\mathcal N(0,\int_0^T g(s)^2ds)$ |
| Constant integrand | $\int_0^T\sigma dW(s)=\sigma W(T)$ |
| 대표적 stochastic integrand | $\int_0^T W(s)dW(s)=\tfrac12(W(T)^2-T)$ |
| Itô formula | $dV=V_tdt+V_xdx+\tfrac12 V_{xx}d[x,x]$ |
| SDE의 quadratic variation | $dx=fdt+\sigma dW\implies d[x,x]=\sigma^2dt$ |
| Generator (time-inclusive) | $\mathcal AV=V_t+fV_x+\tfrac12\sigma^2V_{xx}$ |

**전체 구조:** Brownian motion의 increment가 $\sqrt{dt}$ 규모로 변한다는 성질 때문에 quadratic variation이 사라지지 않는다. 따라서 $dW$에 대한 적분을 별도로 정의해야 하고, chain rule에도 2차 미분항이 남는다. 이것이 Itô integral과 Itô formula의 공통적인 출발점이다.

---

## 2. Brownian motion의 정의와 분포 {#section-2}

*강의노트: pp. 2–5.*

### 2.1 정의

Brownian motion과 표준 Wiener process는 동일한 stochastic process를 가리킨다. $W(t,\omega)$에서 $t$를 고정하면 random variable, $\omega$를 고정하면 sample path이다. 표준 1차원 Brownian motion은 다음 성질을 만족한다.

1. $W(0)=0$ a.s.
2. $t\mapsto W(t,\omega)$는 a.s. continuous.
3. Independent increments: 서로 겹치지 않는 시간 구간의 increment들은 서로 독립이다.
4. Stationary Gaussian increments: $0\le s<t$이면

$$
W(t)-W(s)\sim\mathcal N(0,t-s).
$$

Natural filtration은 $\mathcal F(t)=\sigma(W(s):0\le s\le t)$이다. 이때 $W(t)-W(s)$는 $\mathcal F(s)$와 독립이다. 따라서 $W(t)$는 adapted이고 martingale이다:

$$
\mathbb E[W(t)\mid\mathcal F(s)]
=W(s)+\mathbb E[W(t)-W(s)\mid\mathcal F(s)]
=W(s).
$$

### 2.2 대칭 random walk에서 분포 유도

시간 간격을 $\Delta t=t/n$으로 두고, 서로 독립인 random variable $\xi_k$를

$$
\mathbb P(\xi_k=+1)=\mathbb P(\xi_k=-1)=\tfrac12
$$

로 정의한다. 스케일된 random walk는

$$
W_n(t)=\sum_{k=1}^n\sqrt{\Delta t}\,\xi_k
=\sqrt{t}\,\frac{1}{\sqrt n}\sum_{k=1}^n\xi_k.
$$

$\mathbb E[\xi_k]=0$, $\operatorname{Var}(\xi_k)=1$이므로

$$
\mathbb E[W_n(t)]=0,\qquad
\operatorname{Var}(W_n(t))=n\Delta t=t.
$$

Central limit theorem에 의해

$$
\frac1{\sqrt n}\sum_{k=1}^n\xi_k
\xrightarrow{d}\mathcal N(0,1)
\quad\Longrightarrow\quad
W_n(t)\xrightarrow{d}\mathcal N(0,t).
$$

따라서 Brownian motion의 marginal distribution은 $W(t)\sim\mathcal N(0,t)$이다. 시간 구간 $[s,t]$에도 같은 scaling 논리를 적용하면 increment의 variance가 $t-s$가 된다.

**보완:** 이는 고정된 시점에서의 분포 수렴을 설명한다. 전체 random-walk path가 Brownian motion으로 수렴한다는 것은 별도의 process-level convergence 결과를 필요로 한다. 또한 $\sqrt{\Delta t}$ scaling은 단순한 표기상의 선택이 아니다. 각 increment의 variance를 $\Delta t$로 유지해야 총 variance $n\Delta t=t$가 유한하게 남는다.

---

## 3. Independent increments와 covariance {#section-3}

*강의노트: pp. 5–17의 성질 및 quadratic variation 관련 내용.*

### 3.1 Covariance 유도

$s\le t$라 하면

$$
\begin{aligned}
\operatorname{Cov}(W(t),W(s))
&=\mathbb E[W(t)W(s)]\
&=\mathbb E[(W(t)-W(s)+W(s))W(s)]\
&=\underbrace{\mathbb E[(W(t)-W(s))W(s)]}_{=0}
 +\mathbb E[W(s)^2].
\end{aligned}
$$

여기서 $W(s)=W(s)-W(0)$ a.s.이고, $[0,s]$와 $[s,t]$는 겹치지 않는 increment 구간이다. 따라서 두 increment가 독립이며,

$$
\mathbb E[(W(t)-W(s))W(s)]
=\mathbb E[W(t)-W(s)]\mathbb E[W(s)]=0.
$$

한편 $W(s)\sim\mathcal N(0,s)$이므로 $\mathbb E[W(s)^2]=s$. 따라서

$$
\boxed{\operatorname{Cov}(W(t),W(s))=\min(s,t).}
$$

**핵심:** independent increments는 $W(t)$와 $W(s)$가 independent하다는 뜻이 아니다. 두 값은 과거의 누적 noise $W(s)$를 공유한다. 또한 위 증명에서 $\mathbb E[W(s)^2]=s$는 marginal distribution의 2차 모멘트로부터 얻을 수 있다. 강의노트 p. 5의 마지막 설명에서는 이를 quadratic variation과 연결하지만, 두 개념은 구별해야 한다. 또한 $W(t)$는 stationary increments를 갖지만, marginal variance가 $t$에 따라 달라지므로 stationary process는 아니다.

### 3.2 Increment의 분포상 동치와 pathwise equality

Stationary increments 성질에 따라 다음과 같이 분포상 동치가 성립한다.

$$
\boxed{W(t)-W(s)\overset{d}{=}W(t-s).}
$$

두 값 모두 $\mathcal N(0,t-s)$를 따르지만, 같은 sample path에서 동일한 값을 갖는다는 의미는 아니다.

예를 들어 $W(2)-W(1)$와 $W(1)$는 각각 $[1,2]$, $[0,1]$에서 발생한 increment로서 독립이고 같은 분포를 갖는다. 두 독립 Gaussian random variable은 거의 확실하게 서로 다른 값을 취한다.

---

## 4. Quadratic variation {#section-4}

*강의노트: pp. 4, 12–17. 수렴 방식에 대한 증명은 보완.*

### 4.1 정의와 증명

$[0,T]$의 균등분할 $t_k=kT/n$, $\Delta t=T/n$에 대해

$$
S_n=\sum_{k=0}^{n-1}(W(t_{k+1})-W(t_k))^2.
$$

Brownian motion의 independent Gaussian increments를 활용하면

$$
\Delta W_k=\sqrt{T/n}\,Z_k,\qquad
Z_k\overset{\mathrm{iid}}\sim\mathcal N(0,1)
$$

라고 분포상 표현할 수 있다. $\mathbb E[Z_k^2]=1$, $\operatorname{Var}(Z_k^2)=2$이므로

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

이는 convergence in probability도 함의한다. **기댓값이 $T$라는 사실만으로는 random variable $S_n$이 $T$로 수렴한다는 것을 증명할 수 없다.**

**보완: almost sure convergence.** 균등분할의 전체 수열에 대해서도 증명할 수 있다. $Y_k=Z_k^2-1$이면 $\mathbb E[Y_k]=0$, $\mathbb E[Y_k^2]=2$, $\mathbb E[Y_k^4]=60$이다. 독립성으로

$$
\mathbb E[(S_n-T)^4]
=\left(\frac{T}{n}\right)^4
\left(60n+6\binom n2\cdot 4\right)
=T^4\left(\frac{12}{n^2}+\frac{48}{n^3}\right).
$$

Markov inequality에 의해 모든 $\varepsilon>0$에 대해

$$
\sum_{n=1}^{\infty}\mathbb P(|S_n-T|>\varepsilon)
\le \frac1{\varepsilon^4}
\sum_{n=1}^{\infty}\mathbb E[(S_n-T)^4]<\infty.
$$

Borel–Cantelli lemma를 적용하면 $S_n\to T$ a.s.이다. (각 $n$에서 increment들의 독립성만 필요하고, 분할이 다른 $S_n$끼리 독립일 필요는 없다.) 즉, 해당 균등분할에 대해

$$
\boxed{[W,W](T)=T\quad\text{a.s.}}
$$

### 4.2 $d[W,W](t)=dt$의 의미

$[W,W](T)$는 시각 $T$까지 누적된 squared increment의 극한이다. $d[W,W](t)=dt$는 이 누적 process의 미소 변화량이다.

$$
d[W,W](t)=dt,\qquad (dW(t))^2=dt.
$$

두 번째는 stochastic differential 계산에 쓰는 shorthand이지, 실제 작은 구간마다 $(\Delta W)^2=\Delta t$라는 등식이 성립한다는 뜻은 아니다.

일반적인 differentiable path라면 $\Delta x=O(\Delta t)$이므로 $\sum(\Delta x)^2=O(\Delta t)\to0$이다. Brownian motion에서는 increment의 전형적인 크기가 $\sqrt{\Delta t}$이므로 $\sum(\Delta W)^2$가 유한한 값 $T$로 남는다. Brownian motion의 sample path는 연속이지만 a.s. nowhere differentiable이라는 점과 연결된다.

---

## 5. SDE와 Brownian motion {#section-5}

*강의노트: p. 1, Eq. (1), pp. 18–31.*

강의노트의 controlled SDE는

$$
dx(t)=f(t,x(t),u(t))dt+\sigma(t,x(t),u(t))dW(t),
\qquad x(0)=x_0.
$$

- $f$: drift. 현재 state 및 control에 따른 평균적인 변화 방향.
- $\sigma$: diffusion coefficient. Random perturbation의 방향과 크기.
- $W$: 시간에 따른 확률적 변화의 원천.

이 식은 일반적인 미분방정식처럼 $dW(t)/dt$를 ordinary derivative로 정의한다는 뜻이 아니다. 엄밀한 의미는 integral equation이다.

$$
x(t)=x_0+\int_0^t f(s,x(s),u(s))ds
+\int_0^t\sigma(s,x(s),u(s))dW(s).
$$

Brownian noise는 작은 시간 간격마다 독립적인 Gaussian shock이 축적되는 연속시간 모델로 해석할 수 있다. Euler–Maruyama discretization은

$$
x_{k+1}\approx x_k+f_k\Delta t
+\sigma_k\sqrt{\Delta t}\,\xi_k,
\qquad \xi_k\sim\mathcal N(0,I).
$$

즉, drift는 $\Delta t$ 규모, stochastic increment는 $\sqrt{\Delta t}$ 규모로 변화한다. 확률적 불확실성을 포함하는 dynamical system과 control problem을 구성하는 데 중요한 차이다.

**제어 관점:** $u(t)=\pi(t,x(t))$로 설정하면 설계된 policy $\pi$는 deterministic function이어도 그 입력이 stochastic process이므로 $u(t)$ 역시 stochastic process일 수 있다. 미래 noise를 미리 알 수 없도록 $u(t)$는 적절한 filtration에 대해 non-anticipative해야 한다. State-dependent $\sigma$는 일반적으로 multiplicative noise이며, Brownian motion으로 구동한다고 해서 모든 SDE의 state가 Gaussian인 것은 아니다.

---

## 6. Stochastic integration: PWZ와 Itô integral {#section-6}

*강의노트: pp. 31–34, Eq. (4)–(7).*

### 6.1 Stochastic integration의 도입 배경

Stochastic integration은 불규칙한 Brownian path에 대한 적분을 random variable로 엄밀하게 정의하기 위해 도입된다. 핵심은 **어떤 sum의 극한을 적분으로 정의할 것인지**를 결정하는 데 있다.

$$
I(T)=\int_0^T g(s)dW(s).
$$

고정된 $T$에서 $I(T)$는 random variable이고, $T$를 변화시키면 stochastic process가 된다. Brownian sample path는 finite variation이 아니므로 일반적인 Riemann–Stieltjes 적분을 임의의 integrand에 그대로 적용할 수 없다. 평가 위치를 왼쪽·오른쪽·중간점 중 어디로 설정하느냐도 중요하다.

### 6.2 Paley–Wiener–Zygmund (PWZ) integral

강의노트에서는 deterministic integrand $g\in L^2([0,T])$를 다루기 위해 PWZ integral을 도입한다. (표준 철자는 Paley–Wiener–Zygmund.)

$g$를 smooth deterministic functions $g_m$으로 $L^2$ 근사한다. 각 $g_m$에 대해 integration by parts를 이용해

$$
I_m=g_m(T)W(T)-g_m(0)W(0)
-\int_0^T W(s)g'_m(s)ds
$$

로 정의하고, $L^2(\Omega)$에서 극한을 취한다. 강의노트 p. 33에서는 $g_m(0)=g_m(T)=0$인 $C^1$ 근사함수를 선택하므로 경계항이 사라져 $I_m=-\int_0^T W(s)g_m'(s)ds$가 된다.

$$
\int_0^T g(s)dW(s):=\lim_{m\to\infty}^{L^2(\Omega)} I_m.
$$

핵심은 deterministic square-integrable function에 대한 Brownian integral을 정의하는 것이다. 동일한 deterministic integrand에 대해서 이 강의에서 사용하는 PWZ와 Itô integral은 일치한다.

### 6.3 Itô integral

Itô integral은 stochastic integrand까지 허용한다. 먼저 단순 adapted process를

$$
g(s)=\sum_{k=0}^{n-1}g_k\mathbf1_{[t_k,t_{k+1})}(s),
\qquad g_k\text{ is }\mathcal F(t_k)\text{-measurable}
$$

로 두면

$$
\boxed{
\int_0^T g(s)dW(s)
=\sum_{k=0}^{n-1}g_k\underbrace{(W(t_{k+1})-W(t_k))}_{\Delta W_k}.
}
$$

$g_k$는 increment가 시작하는 시점의 정보로 결정된다. 예를 들어 $g_k=W(t_k)$는 허용되나, 미래 noise를 참조하는 $g_k=W(t_{k+1})$를 동일한 방식의 Itô integrand로 취급할 수는 없다.

일반적인 predictable (또는 적절한 progressively measurable) process $g$에 대해서는 단순 process들로 근사하여 확장한다. 기본적인 square-integrability 조건은

$$
\mathbb E\left[\int_0^T |g(s)|^2ds\right]<\infty.
$$

**강의노트의 세 가지 핵심 성질**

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

두 번째는 Itô isometry, 세 번째는 (결정론적 시각에 대한) martingale property이다. 위 조건에서 첫 번째가 성립하므로 isometry의 좌변은 variance이기도 하다.

이 성질들의 직관적인 근거는 $g_k$가 현재 정보로 정해지고 $\Delta W_k$는 그 정보와 독립이라는 점이다. 그러므로 $\mathbb E[g_k\Delta W_k]=0$, 서로 다른 구간의 교차항도 conditional expectation을 취하면 0이 된다.

### 6.4 Itô integral의 분포: Gaussianity와 integrand

Deterministic square-integrable integrand에 대한 Itô integral은 Gaussian distribution을 따른다. 단순 deterministic $g$의 경우 서로 독립인 Gaussian increments의 deterministic linear combination이므로 Gaussian이다.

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

강의노트 p. 34, Eq. (4)와 (6)은 mean과 second moment를 제공한다. 위 Gaussianity는 이에 더해 deterministic coefficients와 Gaussian increments로 유도한 성질이다.

Stochastic $g$에 대해서는 일반적으로 Gaussian이 아니다. 대표적인 반례는

$$
\int_0^T W(s)dW(s)=\frac12(W(T)^2-T).
$$

$T>0$일 때 이 random variable은 $-T/2$보다 작을 수 없으며 non-degenerate Gaussian distribution과 다르다. Mean이 0이고 variance가 존재한다는 사실과 Gaussian이라는 사실을 구별해야 한다.

### 6.5 Constant integrand와 nonconstant integrand의 차이

$\sigma$가 deterministic constant이면 분할 크기와 관계없이

$$
\begin{aligned}
\sum_{k=0}^{n-1}\sigma\Delta W_k
&=\sigma\sum_{k=0}^{n-1}(W(t_{k+1})-W(t_k))\
&=\sigma(W(T)-W(0))=\sigma W(T).
\end{aligned}
$$

따라서

$$
\int_0^T\sigma dW(s)=\sigma W(T)\quad\text{a.s.}
$$

이는 분포상 동치가 아니라 같은 Brownian motion에 대한 random variable의 equality이다. 그러므로 평균과 분산은 각각 0, $\sigma^2 T$이며, 전체 분포도 알 수 있다.

반면 $g_k$가 변하면

$$
\sum_k g_k\Delta W_k
=g_{n-1}W(T)-g_0W(0)
-\sum_{k=1}^{n-1}(g_k-g_{k-1})W(t_k).
$$

중간 항들이 상쇄되지 않는다. 이는 **telescoping이 가능한가**의 차이이다. 다만 nonconstant integrand도 deterministic smooth function의 integration by parts나 특수한 Itô formula 등을 통해 분석적으로 단순화될 수 있다.

---

## 7. Itô formula와 exact differential {#section-7}

*강의노트: p. 35, Eq. (8)–(10).*

### 7.1 Itô formula

Itô formula는 stochastic process $x(t)$의 변환 $V(t,x(t))$에 대한 ordinary chain rule의 stochastic counterpart이다. $V(t,x)$는 시간과 현재 state를 입력받는 충분히 smooth한 function ($C^{1,2}$)이라고 가정한다. 여기에서 path 전체에 의존하는 functional derivative를 다루는 것은 아니다.

Scalar SDE $dx(t)=f(t,x(t))dt+\sigma(t,x(t))dW(t)$에서

$$
\boxed{
dV(t,x(t))
=\partial_t V\,dt+\partial_x V\,dx(t)
+\frac12\partial_x^2V\,d[x,x](t)
}
$$

그리고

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

**Second-order term의 발생 원인:** Taylor expansion에서 $(dx)^2$ 가운데 $(\sigma dW)^2$가 quadratic variation에 해당하기 때문이다. 일반적인 differential calculus와 다르게 $dW$가 $\sqrt{dt}$ scale이므로 2차항을 무시할 수 없다. 이때 $(dt)^2=dt\,dW=0$, $(dW)^2=dt$는 quadratic variation 계산의 약식 규칙이다.

Vector SDE에서는 $W(t)\in\mathbb R^d$, $x(t)\in\mathbb R^n$, $\sigma\in\mathbb R^{n\times d}$이고

$$
d[x_i,x_j](t)=(\sigma\sigma^\top)_{ij}dt.
$$

그러므로 Eq. (9)의 2차항은

$$
\frac12\sum_{i,j=1}^n
\partial_{x_i x_j}V\,(\sigma\sigma^\top)_{ij}\,dt
=\frac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2 V)dt.
$$

### 7.2 Itô integral과 Itô formula의 관계

- Itô integral: $\int g(s)dW(s)$가 무엇인지 정의한다.
- Itô formula: 어떤 stochastic process의 변환 $V(t,x(t))$을 drift와 Itô integral로 표현하게 해 준다.
- Itô formula는 Itô integral의 정의를 대체하는 것이 아니라, 이미 정의된 적분과 quadratic variation을 이용해 얻은 계산 정리이다.

### 7.3 Exact differential의 적분: $d(W(t)^2)$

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

따라서 $W(0)=0$이므로

$$
\boxed{\int_0^T W(s)dW(s)=\frac{W(T)^2-T}{2}.}
$$

여기서 왼쪽에 있던 $\int_0^T d(W(s)^2)$는 $W^2$를 integrator로 삼고 integrand가 1인 semimartingale integral이다. 따라서 분할마다

$$
\sum_{k=0}^{n-1}1\cdot (W(t_{k+1})^2-W(t_k)^2)
=W(T)^2-W(0)^2.
$$

정확하게 telescoping이 일어난다. $W^2$가 differentiable할 필요가 없으며, 표현에 stochastic process가 있다는 것 자체가 Itô formula를 추가로 적용해야 한다는 뜻도 아니다. **$d(W^2)$를 $dW$ 및 $dt$에 관한 식으로 다시 표현하려는 경우** Itô formula가 필요하다.

### 7.4 Itô integral의 정의와 telescoping을 통한 직접 유도

각 구간마다 성립하는 대수적 항등식은

$$
W(t_{k+1})^2-W(t_k)^2
=2W(t_k)\Delta W_k+(\Delta W_k)^2.
$$

모든 구간을 더하면

$$
W(T)^2-W(0)^2
=2\sum_k W(t_k)\Delta W_k+\sum_k(\Delta W_k)^2.
$$

왼쪽은 이미 정확히 telescoping되어 있고, 오른쪽 첫 번째 합은 Itô integral의 left-point approximation, 두 번째 합은 quadratic variation이다. 극한을 취하면

$$
W(T)^2-W(0)^2=2\int_0^T W(s)dW(s)+T.
$$

실제로 이것은 Itô formula가 $V(w)=w^2$일 때 성립하는 이유를 직접 보여준다. 오른쪽 끝점을 사용했다면 $+T$ 보정이 달라지며, 적분 convention을 명시하는 것이 중요하다.

---

## 8. 응용: OU process, geometric Brownian motion {#section-8}

*강의노트: pp. 38–40, Eq. (17)–(22).*

### 8.1 Ornstein–Uhlenbeck (OU) process

Mean-reverting OU process는 ($a>0$, $\sigma>0$)

$$
dx(t)=a(\theta-x(t))dt+\sigma dW(t).
$$

$y(t)=x(t)-\theta$로 놓으면 $dy(t)=-ay(t)dt+\sigma dW(t)$. Integrating factor $V(t,y)=e^{at}y$에 Itô formula를 적용한다.

$$
\begin{aligned}
d(e^{at}y(t))
&=ae^{at}y(t)dt+e^{at}dy(t)
+\tfrac12\underbrace{V_{yy}}_{=0}d[y,y](t)\\
&=\sigma e^{at}dW(t).
\end{aligned}
$$

적분하고 rearrange하면 강의노트 Eq. (19):

$$
\boxed{
x(t)=x_0e^{-at}+\theta(1-e^{-at})
+\int_0^t \sigma e^{-a(t-s)}dW(s).
}
$$

고정된 $t$에서 integrand가 deterministic function이므로 (deterministic $x_0$를 가정)

$$
\begin{aligned}
\mathbb E[x(t)]&=\theta+(x_0-\theta)e^{-at},\\
\operatorname{Var}(x(t))&=\frac{\sigma^2}{2a}(1-e^{-2at}).
\end{aligned}
$$

그리고 $x(t)$ 자체가 Gaussian이다. OU process에서도 naive ODE-style integrating factor 결과가 같았던 이유는 $V(t,y)=e^{at}y$가 $y$에 대해 linear하여 $V_{yy}=0$이기 때문이다. 일반적인 stochastic chain rule에 ODE 방식을 사용해도 된다는 의미는 아니다.

#### RL의 time-correlated OU action noise

$\theta=0$인 경우 Euler discretization은

$$
\epsilon_{k+1}=(1-a\Delta t)\epsilon_k
+\sigma\sqrt{\Delta t}\,\xi_k,
\qquad \xi_k\overset{\mathrm{iid}}\sim\mathcal N(0,1).
$$

정확한 시간 간격 $\Delta t$의 transition은

$$
\epsilon_{k+1}=e^{-a\Delta t}\epsilon_k
+\sigma\sqrt{\frac{1-e^{-2a\Delta t}}{2a}}\,\xi_k.
$$

따라서 temporal correlation을 만드는 것은 이전 variance를 단순히 더하는 것이 아니라 이전 **실현된 noise 값** $\epsilon_k$가 현재 값에 영향을 미치는 구조이다. Stationary OU process에서는

$$
\operatorname{Cov}(\epsilon(s),\epsilon(t))
=\frac{\sigma^2}{2a}e^{-a|t-s|},
\qquad
\operatorname{Corr}(\epsilon(s),\epsilon(t))=e^{-a|t-s|}.
$$

$a$가 클수록 기억이 빠르게 소실된다. 이는 OU noise의 시간 상관을 수학적으로 설명하는 것이며, 특정 RL task에서 탐색 성능 개선을 보장하는 근거와는 별개이다.

### 8.2 Geometric Brownian motion (GBM)

$$
dx(t)=ax(t)dt+\sigma x(t)dW(t),\quad x_0>0.
$$

$V(x)=\ln x$를 사용한다. $V_x=1/x$, $V_{xx}=-1/x^2$이며

$$
d[x,x](t)=\sigma^2x(t)^2dt.
$$

Itô formula로

$$
\begin{aligned}
d\ln x(t)
&=\frac{1}{x(t)}dx(t)
-\frac{1}{2x(t)^2}d[x,x](t)\\
&=a\,dt+\sigma dW(t)-\frac12\sigma^2dt\\
&=(a-\tfrac12\sigma^2)dt+\sigma dW(t).
\end{aligned}
$$

우변의 stochastic integrand는 constant이므로 Section 6.5의 telescoping을 적용할 수 있다.

$$
\ln x(t)-\ln x_0=(a-\tfrac12\sigma^2)t+\sigma W(t).
$$

강의노트 p. 40의 적분 중간식에는 $\ln x(t)-x_0$로 적혀 있지만, 정확한 초기값 항은 $\ln x_0$이다.

따라서 Eq. (22):

$$
\boxed{x(t)=x_0\exp\left((a-\tfrac12\sigma^2)t+\sigma W(t)\right).}
$$

엄밀히는 $\ln$의 정의역 때문에 양의 영역에서 Itô formula를 적용한 뒤 해의 양성을 확인하거나, 위 양의 explicit solution에 Itô formula를 적용하여 원래 SDE를 만족하는지 검증할 수 있다.

| 방법 | 결과 |
|---|---|
| Incorrect ODE-style chain rule | $x_0e^{at+\sigma W(t)}$ |
| Correct Itô calculus | $x_0e^{(a-\sigma^2/2)t+\sigma W(t)}$ |

차이는 $V_{xx}\ne0$에서 발생한 **Itô correction** $-\frac12\sigma^2t$이다. 정상적인 Itô 해는 $\mathbb E[x(t)]=x_0e^{at}$이고, naive 해의 평균은 $x_0e^{(a+\sigma^2/2)t}$이므로 둘은 원래의 Itô SDE에 대해 동치가 아니다.

GBM은 Gaussian이 아니라 log-normal이다. Brownian motion이 Gaussian이어도 state-dependent diffusion에 의해 만들어진 state distribution까지 반드시 Gaussian인 것은 아니라는 좋은 예시이다.

---

## 9. Generator와 Dynkin's formula {#section-9}

*강의노트: pp. 36–38, Eq. (11)–(16).*

Itô formula의 drift part를 operator로 묶으면 (강의노트에서는 시간 미분항을 포함하여 $\mathcal A$로 표기)

$$
\mathcal AV(t,x)
=\partial_t V+\nabla_xV^\top f
+\frac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2 V).
$$

즉,

$$
dV(t,x(t))=\mathcal AV(t,x(t))dt
+\nabla_xV(t,x(t))^\top\sigma(t,x(t))dW(t).
$$

적분한 후 stochastic integral의 mean-zero property를 적용하면 (필요한 적분가능성 조건 아래)

$$
\mathbb E[V(T,x(T))\mid x(0)=x_0]-V(0,x_0)
=\mathbb E\left[\int_0^T\mathcal AV(s,x(s))ds\mid x(0)=x_0\right].
$$

이것이 deterministic horizon에서의 Dynkin's formula이다. 일반적인 spatial infinitesimal generator $\mathcal L$은 $\partial_t V$를 제외하므로, 이 노트의 표기로는 $\mathcal A=\partial_t+\mathcal L$이다.

**Stochastic control과의 연결:** value function의 변화율을 분석할 때 drift, diffusion, 시간 변화가 generator 안에 묶인다. 이 때문에 stochastic HJB equation에서 Hessian에 대한 $\tfrac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2V)$ 항이 등장한다. Stopping time으로 horizon을 확장하려면 martingale에 대한 optional stopping 조건 및 적분가능성 등을 별도로 확인해야 한다.
