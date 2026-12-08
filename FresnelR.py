import numpy as np

def fresnel_calculator(n1, n2_real, n2_imag, theta_deg):
    """
    Calculates Fresnel coefficients and ratios for a complex medium.
    
    Parameters:
    n1      : Refractive index of incident medium (e.g., 1.0 for air)
    n2_real : Real part of the second medium's refractive index (n)
    n2_imag : Imaginary part (extinction coefficient, k)
    theta_deg : Angle of incidence in degrees
    """
    # 1. Setup
    theta_i = np.deg2rad(theta_deg)
    n2 = n2_real + 1j * n2_imag  # Complex refractive index of metal
    
    # 2. Snell's Law (Complex)
    sin_theta_t = (n1 / n2) * np.sin(theta_i)
    cos_theta_t = np.sqrt(1 - sin_theta_t**2)
    
    # Ensure the real part of cos_theta_t is positive (wave propagates forward)
    if cos_theta_t.real < 0:
        cos_theta_t = -cos_theta_t

    cos_theta_i = np.cos(theta_i)

    # 3. Fresnel Reflection Coefficients (Complex)
    rs = (n1 * cos_theta_i - n2 * cos_theta_t) / (n1 * cos_theta_i + n2 * cos_theta_t)
    rp = (n2 * cos_theta_i - n1 * cos_theta_t) / (n2 * cos_theta_i + n1 * cos_theta_t)

    # 5. Reflectance (Power)
    Rs = abs(rs)**2
    Rp = abs(rp)**2

    return {
        "Rs": Rs,
        "Rp": Rp,
    }

# python3 FresnelR.py 81.862 Al.txt 
if __name__ == "__main__":
    import sys
    angle = float(sys.argv[1])
    # angle, n, k  = [float(str) for str in sys.argv[1:]]
    # Download txt at https://refractiveindex.info/.
    f = open(sys.argv[2], "r")
    lines = f.readlines()
    do = 'n'
    wl2ref = {}
    for i in range(len(lines)):
        cur = lines[i].split()
        if cur:
            if cur[1] == 'n':
                continue
            elif cur[1] == 'k':
                do = 'k'
                continue
            if do == 'n':
                wl2ref[cur[0]] = [float(cur[1])]
            else:
                wl2ref[cur[0]] += [float(cur[1])]
    print(wl2ref)

    import matplotlib.pyplot as plt

    res_Rs, res_Rp = [],[]
    for cur in wl2ref.values():
        print(cur)
        results = fresnel_calculator(n1=1.0, n2_real=cur[0], n2_imag=cur[1], theta_deg=angle)
        res_Rs += [results['Rs']]
        res_Rp += [results['Rp']]

    plt.plot(wl2ref.keys(), res_Rs, label='Rs (s-polarization, TE mode)', color='blue')
    plt.plot(wl2ref.keys(), res_Rp, label='Rp (p-polarization, TM mode)', color='red')
    plt.xlabel('Wavelength (µm)')
    plt.ylabel(f'Reflectance at {angle}°')
    plt.legend()
    plt.grid(True)
    plt.show()