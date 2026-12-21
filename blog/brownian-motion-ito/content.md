# **Wiener Process (Brownian Motion) and Itô calculus**

![Wiener process](/images/blog-brownian.png)

## 1. Keys {#section-1}

|  |  |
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

Wiener process의 increment $dW$ 는 $\sqrt{dt}$ 규모이므로 quadratic variation은 0이 아니다. 따라서 $dW$에 대한 적분과 2차항을 포함한 chain rule이 필요하다.

---

## 2. Brownian motion의 정의와 분포 {#section-2}

### 2.1 정의

Wiener process (or Brownian motion) $W(t,\omega)$에서 $t$를 고정하면 random variable, $\omega$를 고정하면 sample path이다. 이 process는 다음 네 성질을 만족한다.

1. $W(0)=0$ a.s.
2. $t\mapsto W(t,\omega)$는 a.s. continuous.
3. Independent increments: 서로 겹치지 않는 시간 구간의 increment들은 서로 독립이다.
4. Stationary Gaussian increments: $0\le s<t$이면

$$
W(t)-W(s)\sim\mathcal N(0,t-s).
$$

Natural filtration을 $\mathcal F(t)=\sigma(W(s):0\le s\le t)$로 두면 $W(t)-W(s)$는 $\mathcal F(s)$와 독립이다. 따라서 $W$는 이 filtration에 adapted된 martingale이다:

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

로 정의한다. scaled random walk는

$$
W_n(t)=\sum_{k=1}^n\sqrt{\Delta t}\,\xi_k
=\sqrt{t}\,\frac{1}{\sqrt n}\sum_{k=1}^n\xi_k.
$$

$\mathbb E[\xi_k]=0$, $\operatorname{Var}(\xi_k)=1$이므로

$$
\mathbb E[W_n(t)]=0,\qquad
\operatorname{Var}(W_n(t))=n\Delta t=t.
$$

by Central limit theorem

$$
\frac1{\sqrt n}\sum_{k=1}^n\xi_k
\xrightarrow{d}\mathcal N(0,1)
\quad\Longrightarrow\quad
W_n(t)\xrightarrow{d}\mathcal N(0,t).
$$

따라서 $W(t)\sim\mathcal N(0,t)$이다. 같은 scaling을 $[s,t]$에 적용하면 증분의 분산은 $t-s$다.

---

## 3. Independent increments와 covariance {#section-3}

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

$W(0)=0$이고 구간 $[0,s]$와 $[s,t]$의 증분은 독립이므로,

$$
\mathbb E[(W(t)-W(s))W(s)]
=\mathbb E[W(t)-W(s)]\mathbb E[W(s)]=0.
$$

$W(s)\sim\mathcal N(0,s)$에서 $\mathbb E[W(s)^2]=s$이므로,

$$
\boxed{\operatorname{Cov}(W(t),W(s))=\min(s,t).}
$$

**핵심:** independent increments는 $W(s)$와 $W(t)$가 독립이라는 뜻이 아니다. $W(t)$에는 과거의 누적 noise $W(s)$가 포함된다.

### 3.2 Increment의 분포상 동치와 pathwise equality

Stationary increments로부터 다음 분포상 동치가 성립한다.

$$
\boxed{W(t)-W(s)\overset{d}{=}W(t-s).}
$$

두 변수의 분포는 모두 $\mathcal N(0,t-s)$이지만, 같은 표본경로에서 값까지 같다는 뜻은 아니다.

예를 들어 $W(2)-W(1)$와 $W(1)$는 독립이고 같은 분포를 갖지만, 거의 확실하게 서로 다른 값을 취한다.

---

## 4. Quadratic variation {#section-4}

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

따라서 확률수렴도 성립한다. **$\mathbb E[S_n]=T$만으로는 $S_n\to T$를 증명할 수 없다.**

**Almost-sure convergence:** 균등분할의 전체 수열에서도 성립한다. $Y_k=Z_k^2-1$이면 $\mathbb E[Y_k]=0$, $\mathbb E[Y_k^2]=2$, $\mathbb E[Y_k^4]=60$이다. 독립성으로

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

Borel–Cantelli lemma를 적용하면 $S_n\to T$ a.s.이다. 각 $n$ 안에서 증분들이 독립이면 충분하며, 서로 다른 $n$의 $S_n$까지 독립일 필요는 없다. 따라서 이 균등분할에 대해

$$
\boxed{[W,W](T)=T\quad\text{a.s.}}
$$

### 4.2 $d[W,W](t)=dt$의 의미

$[W,W](T)$는 시각 $T$까지의 제곱증분 합의 극한이다. $d[W,W](t)=dt$는 그 누적량의 미소 변화를 나타낸다.

$$
d[W,W](t)=dt,\qquad (dW(t))^2=dt.
$$

두 번째 식은 확률미분 계산의 약식 표기다. 각 작은 구간에서 $(\Delta W)^2=\Delta t$가 정확히 성립한다는 뜻은 아니다.

미분 가능한 경로에서는 $\Delta x=O(\Delta t)$이므로 $\sum(\Delta x)^2=O(\Delta t)\to0$이다. 반면 Brownian motion의 증분은 $\sqrt{\Delta t}$ 규모여서 $\sum(\Delta W)^2\to T$다. 이는 표본경로가 연속이지만 a.s. 어디에서도 미분 가능하지 않다는 성질과 연결된다.

---

## 5. SDE와 Brownian motion {#section-5}

controlled SDE:

$$
dx(t)=f(t,x(t),u(t))dt+\sigma(t,x(t),u(t))dW(t),
\qquad x(0)=x_0.
$$

- $f$: drift. 현재 state 및 control에 따른 평균적인 변화 방향.
- $\sigma$: diffusion coefficient. Random perturbation의 방향과 크기.
- $W$: 시간에 따른 확률적 변화의 원천.

여기서 $dW(t)/dt$는 보통의 도함수가 아니다. SDE의 엄밀한 의미는 적분방정식으로 주어진다.

$$
x(t)=x_0+\int_0^t f(s,x(s),u(s))ds
+\int_0^t\sigma(s,x(s),u(s))dW(s).
$$

Brownian noise는 독립적인 Gaussian shock이 시간에 따라 누적되는 모델이다. Euler–Maruyama 이산화는

$$
x_{k+1}\approx x_k+f_k\Delta t
+\sigma_k\sqrt{\Delta t}\,\xi_k,
\qquad \xi_k\sim\mathcal N(0,I).
$$

Drift는 $\Delta t$, 확률적 증분은 $\sqrt{\Delta t}$ 규모다. 이 차이가 확률적 동역학과 제어 문제의 출발점이다.

**제어 관점:** $u(t)=\pi(t,x(t))$에서 policy $\pi$가 결정론적이어도 상태 $x(t)$가 확률적이면 제어 $u(t)$도 확률적이다. $u(t)$는 미래 noise에 의존하지 않아야 한다. $\sigma$가 상태에 의존하면 일반적으로 multiplicative noise이며, 이때 상태가 반드시 Gaussian인 것은 아니다.

---

## 6. Stochastic integration: PWZ와 Itô integral {#section-6}

### 6.1 Stochastic integration의 도입 배경

Brownian 경로의 불규칙성 때문에 적분은 적절한 합의 극한으로 정의한다. **합에서 적분함수를 평가하는 시점**이 결과를 결정한다.

$$
I(T)=\int_0^T g(s)dW(s).
$$

고정된 $T$에서 $I(T)$는 확률변수이고, $T$에 따라 보면 확률과정이다. Brownian 경로는 finite variation이 아니므로 일반적인 Riemann–Stieltjes 적분을 임의의 integrand에 적용할 수 없다. 합의 왼쪽·오른쪽·중간점 중 평가 위치도 명시해야 한다.

### 6.2 Paley–Wiener–Zygmund (PWZ) integral

$g$를 smooth deterministic functions $g_m$으로 $L^2$ 근사한다. 각 $g_m$에 대해 integration by parts를 이용해

$$
I_m=g_m(T)W(T)-g_m(0)W(0)
-\int_0^T W(s)g'_m(s)ds
$$

로 정의하고, $L^2(\Omega)$에서 극한을 취한다.

$$
\int_0^T g(s)dW(s):=\lim_{m\to\infty}^{L^2(\Omega)} I_m.
$$

이렇게 결정론적 제곱적분 가능 함수에 대한 Brownian 적분을 정의한다.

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

$g_k$는 구간 시작 시점의 정보로 정해진다. 따라서 $g_k=W(t_k)$는 가능하지만, 미래 값을 쓰는 $g_k=W(t_{k+1})$는 이 Itô 합에 사용할 수 없다.

일반적인 predictable (또는 적절한 progressively measurable) process $g$에 대해서는 단순 process들로 근사하여 확장한다. 기본적인 square-integrability 조건은

$$
\mathbb E\left[\int_0^T |g(s)|^2ds\right]<\infty.
$$

**세 가지 핵심 성질**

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

두 번째는 Itô isometry, 세 번째는 결정론적 시각에 대한 martingale 성질이다. 평균이 0이므로 isometry의 좌변은 분산이다.

$g_k$는 현재 정보로 정해지고 $\Delta W_k$는 그 정보와 독립이다. 따라서 $\mathbb E[g_k\Delta W_k]=0$이며, 서로 다른 구간의 교차항도 조건부기댓값을 취하면 0이다.

### 6.4 Itô integral의 분포: Gaussianity와 integrand

결정론적 제곱적분 가능 integrand의 Itô 적분은 Gaussian이다. 단순 함수 $g$에서는 독립적인 Gaussian 증분들의 선형결합이기 때문이다.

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

Stochastic $g$에 대해서는 일반적으로 Gaussian이 아니다. 대표적인 반례는

$$
\int_0^T W(s)dW(s)=\frac12(W(T)^2-T).
$$

$T>0$에서 이 변수는 $-T/2$보다 작을 수 없으므로 비퇴화 Gaussian 분포가 아니다. 평균과 분산이 존재해도 Gaussian일 필요는 없다.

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

이는 분포상 동치가 아니라 같은 Brownian motion에서 성립하는 등식이다. 따라서 평균은 0, 분산은 $\sigma^2 T$이며 분포도 바로 구할 수 있다.

반면 $g_k$가 변하면

$$
\sum_k g_k\Delta W_k
=g_{n-1}W(T)-g_0W(0)
-\sum_{k=1}^{n-1}(g_k-g_{k-1})W(t_k).
$$

중간 항은 상쇄되지 않는다. 다만 상수가 아닌 integrand도 부분적분이나 Itô formula로 단순화되는 경우가 있다.

---

## 7. Itô formula와 exact differential {#section-7}

### 7.1 Itô formula

Itô formula는 $V(t,x(t))$에 대한 확률적 chain rule이다. $V(t,x)$는 시간과 현재 상태의 함수이며, 시간에 한 번, 상태에 두 번 연속 미분 가능하다고 가정한다 ($C^{1,2}$).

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

**2차항이 남는 이유:** $dW$는 $\sqrt{dt}$ 규모이므로 $(\sigma dW)^2$가 $dt$ 규모로 남는다. $(dt)^2=dt\,dW=0$, $(dW)^2=dt$는 이 quadratic variation을 계산하는 약식 규칙이다.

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

- Itô integral은 $\int g(s)dW(s)$를 정의한다.
- Itô formula는 $V(t,x(t))$의 변화를 drift와 Itô integral로 나타낸다. 이때 이미 정의한 적분과 quadratic variation을 사용한다.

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

$\int_0^T d(W(s)^2)$는 $W^2$에 대한 적분이므로, 각 분할에서

$$
\sum_{k=0}^{n-1}1\cdot (W(t_{k+1})^2-W(t_k)^2)
=W(T)^2-W(0)^2.
$$

항들이 정확히 상쇄된다. $W^2$가 미분 가능할 필요는 없다. **$d(W^2)$를 $dW$와 $dt$로 풀어 쓸 때** Itô formula를 사용한다.

### 7.4 Itô integral의 정의와 telescoping을 통한 직접 유도

각 구간마다 성립하는 항등식은

$$
W(t_{k+1})^2-W(t_k)^2
=2W(t_k)\Delta W_k+(\Delta W_k)^2.
$$

모든 구간을 더하면

$$
W(T)^2-W(0)^2
=2\sum_k W(t_k)\Delta W_k+\sum_k(\Delta W_k)^2.
$$

왼쪽 합은 정확히 상쇄된다. 오른쪽 첫째 합은 Itô 적분의 왼쪽 끝점 근사, 둘째 합은 quadratic variation이다. 극한에서

$$
W(T)^2-W(0)^2=2\int_0^T W(s)dW(s)+T.
$$

이는 $V(w)=w^2$에 대한 Itô formula의 직접적인 유도다. 오른쪽 끝점을 쓰면 보정항이 달라지므로 평가 시점을 명시해야 한다.

---

## 8. 응용: OU process, geometric Brownian motion {#section-8}

### 8.1 Ornstein–Uhlenbeck (OU) process

Mean-reverting OU process는 ($a>0$, $\sigma>0$)

$$
dx(t)=a(\theta-x(t))dt+\sigma dW(t).
$$

$y(t)=x(t)-\theta$로 두면 $dy(t)=-ay(t)dt+\sigma dW(t)$다. 적분인자 $V(t,y)=e^{at}y$에 Itô formula를 적용한다.

$$
\begin{aligned}
d(e^{at}y(t))
&=ae^{at}y(t)dt+e^{at}dy(t)
+\tfrac12\underbrace{V_{yy}}_{=0}d[y,y](t)\\
&=\sigma e^{at}dW(t).
\end{aligned}
$$

적분하고 rearrange하면:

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

따라서 $x(t)$도 Gaussian이다. 적분인자가 $y$에 선형이어서 $V_{yy}=0$이므로 여기서는 ODE 방식과 결과가 같다. 일반적인 SDE에서는 Itô의 2차항을 확인해야 한다.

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

시간 상관은 이전의 **실현값** $\epsilon_k$가 현재 값에 영향을 주기 때문에 생긴다. 정상상태 OU 과정에서는

$$
\operatorname{Cov}(\epsilon(s),\epsilon(t))
=\frac{\sigma^2}{2a}e^{-a|t-s|},
\qquad
\operatorname{Corr}(\epsilon(s),\epsilon(t))=e^{-a|t-s|}.
$$

$a$가 클수록 과거 값의 영향이 빨리 줄어든다. 이 시간 상관만으로 특정 RL 과제의 탐색 성능을 예측할 수는 없다.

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

따라서 Eq. (22):

$$
\boxed{x(t)=x_0\exp\left((a-\tfrac12\sigma^2)t+\sigma W(t)\right).}
$$

$\ln$을 사용하려면 해가 양수여야 한다. 양의 영역에서 Itô formula를 적용한 뒤 해의 양성을 확인하거나, 얻은 양의 해가 원래 SDE를 만족하는지 검증할 수 있다.

| 방법 | 결과 |
|---|---|
| Incorrect ODE-style chain rule | $x_0e^{at+\sigma W(t)}$ |
| Correct Itô calculus | $x_0e^{(a-\sigma^2/2)t+\sigma W(t)}$ |

차이는 $V_{xx}\ne0$에서 생긴 **Itô correction** $-\frac12\sigma^2t$다. Itô 해의 평균은 $x_0e^{at}$, 보정항을 빠뜨린 해의 평균은 $x_0e^{(a+\sigma^2/2)t}$로 서로 다르다.

GBM의 분포는 Gaussian이 아닌 log-normal이다. 구동하는 Brownian motion이 Gaussian이어도 상태의 분포는 다를 수 있다.

---

## 9. Generator와 Dynkin's formula {#section-9}

Itô formula의 drift part를 operator로 묶으면 (시간 미분항을 포함하여 $\mathcal A$로 표기)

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

이는 고정된 시간에 대한 Dynkin's formula다. 공간 generator $\mathcal L$에는 $\partial_t V$가 없으므로, 여기서는 $\mathcal A=\partial_t+\mathcal L$로 쓴다.

**확률적 제어와의 연결:** generator는 value function의 시간 변화와 drift·diffusion 효과를 함께 나타낸다. 따라서 HJB 방정식에 $\tfrac12\operatorname{tr}(\sigma\sigma^\top\nabla_x^2V)$ 항이 나타난다. 종료 시점을 stopping time으로 바꾸려면 optional stopping과 적분가능성 조건을 확인해야 한다.
