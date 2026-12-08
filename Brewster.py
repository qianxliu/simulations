import numpy as np

def find_principal_angle(n, k, n1=1.0):
    n2 = n + 1j*k
    
    # Create an array of angles from 0 to 90 degrees (every 0.001 degrees)
    angles_deg = np.linspace(0, 90, 90001)
    angles_rad = np.deg2rad(angles_deg)
    
    # Vectorized calculation for all angles at once
    sin_t = (n1 * np.sin(angles_rad)) / n2
    cos_t = np.sqrt(1 - sin_t**2)
    
    # Ensure the real part of cos_t is positive
    cos_t = np.where(cos_t.real < 0, -cos_t, cos_t)
    cos_i = np.cos(angles_rad)
    
    # Fresnel reflection for p-polarization
    rp = (n2 * cos_i - n1 * cos_t) / (n2 * cos_i + n1 * cos_t)
    Rp = np.abs(rp)**2
    
    # Find the index of the minimum value
    min_idx = np.argmin(Rp)
    
    return angles_deg[min_idx], Rp[min_idx]


if __name__ == "__main__":
    # Example for Al at ~820 nm, True Principal Angle: 81.862°, Minimum Rp value:     57.51%
    n, k = 1.88656, 6.86302

    # import sys; n, k = float(sys.argv[1]), float(sys.argv[2])
    angle, min_Rp = find_principal_angle(n, k)
    print(f"True Principal Angle: {angle:.3f}°")
    print(f"Minimum Rp value:     {min_Rp*100:.2f}%")