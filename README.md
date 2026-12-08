# Computer Simulation Methods in Photonics

## FresnelR.py and Brewster.py

$r: Real\\ i: Imaginary$

$n = n_r + n_i i$

$n_1 = n_{air} \approx 1 + 0i\\
n_2 = n_{metal}$

$t: Transmission\\ i: Incidence$

$sin_{\theta_t} = \frac{n_1}{n_2} sin_{\theta_i}$

$s: s-polarization, TE\ mode\\ p: p-polarization, TM\ mode$

$r: reflection$

$
r_s = \frac{n_1 \cos_{\theta_i} - n_2 \cos_{\theta_t}} {n_1 \cos_{\theta_i} + n_2 \cos_{\theta_t}} \\
r_p = \frac{n_2 \cos_{\theta_i} - n_1 \cos_{\theta_t}} {n_2 \cos_{\theta_i} + n_1 \cos_{\theta_t}}
$

$R: Reflection$

$R = |r|^2$

$\operatorname*{arg\,min}_{\theta_{i}}R_p = \theta_{i_{Brewster}}$