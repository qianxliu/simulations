# Computer Simulation Methods in Photonics

## FresnelR.py and Brewster.py

$r: Real\\ i: Imaginary$

$n = n_r + n_i i$

$\left \{\begin{matrix}
n_1 = n_{air} \approx 1 + 0i\\
n_2 = n_{metal}
\end{matrix}\right.$

$t: Transmission\\ i: Incidence$

$sin_{\theta_t} = \frac{n_1}{n_2} sin_{\theta_i}$

$s: s-polarization, TE\ mode\\ p: p-polarization, TM\ mode$

$r: reflection\\ R:Reflection$

$\left \{\begin{matrix}
r_s = \frac{n_1 \cos_{\theta_i} - n_2 \cos_{\theta_t}} {n_1 \cos_{\theta_i} + n_2 \cos_{\theta_t}} \\
r_p = \frac{n_2 \cos_{\theta_i} - n_1 \cos_{\theta_t}} {n_2 \cos_{\theta_i} + n_1 \cos_{\theta_t}}
\end{matrix}\right.$

$R = |r|^2$

$\argmin R_p(\theta_{i}) = \theta_{i_{Brewster}}$