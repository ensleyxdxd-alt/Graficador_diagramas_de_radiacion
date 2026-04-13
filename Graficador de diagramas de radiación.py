import numpy as np
import matplotlib.pyplot as plt

def patron_angular(theta_deg, phi_deg):
    """Tu expresión angular (sin 1/r ni constantes)"""
    theta = np.radians(theta_deg)
    phi = np.radians(phi_deg)
    
    # Evitar divisiones por cero
    eps = 1e-12
    
    # Numerador de la raíz
    sin_phi = np.sin(phi)
    tan_phi = np.tan(phi)
    cos_theta = np.cos(theta)
    
    numerador_raiz = sin_phi**2 + tan_phi**2 * cos_theta**2
    raiz = np.sqrt(np.maximum(numerador_raiz, 0))
    
    # Denominador
    denominador = (np.sin(theta) * sin_phi)**3 - 4
    
    # Términos trigonométricos
    term1 = np.sin((np.pi/4) * np.sin(theta) * np.cos(phi))
    term2 = np.cos(2 * np.pi * np.sin(theta) * np.cos(phi))
    term3 = np.cos((np.pi/4) * np.sin(theta) * sin_phi)
    
    # Producto total (manejar singularidades)
    
    denominador_seguro = np.where(np.abs(denominador) < eps, eps, denominador)
    F = raiz / denominador_seguro * term1 * term2 * term3
    return np.abs(F)

# Graficar para verificar
def graficar_patron():
    fig, axes = plt.subplots(1, 3, figsize=(15, 6), subplot_kw={'projection': 'polar'})
    
    # Plano z=0 (θ=90°)
    phi = np.linspace(0, 360, 361)
    theta = 90
    F_z0 = patron_angular(theta, phi)
    axes[0].plot(np.radians(phi), np.abs(F_z0)/np.max(np.abs(F_z0)+1e-12), 'b-')
    axes[0].set_title('Plano z=0 (θ=90°)', pad=30)
    
    # Plano x=0 (φ=90°)
    theta = np.linspace(0, 180, 181)
    phi = 90
    F_x0 = patron_angular(theta, phi)
    axes[1].plot(np.radians(theta), np.abs(F_x0)/np.max(np.abs(F_x0)+1e-12), 'r-')
    axes[1].set_title('Plano x=0 (φ=90°)', pad=30)
    
    # Plano y=0 (φ=0°)
    theta = np.linspace(0, 180, 181)
    phi = 0
    F_y0 = patron_angular(theta, phi)
    axes[2].plot(np.radians(theta), np.abs(F_y0)/np.max(np.abs(F_y0)+1e-12), 'g-')
    axes[2].set_title('Plano y=0 (φ=0°)', pad=30)
    
    for ax in axes:
        ax.set_ylim([0,1])
        ax.grid(True)
    
    plt.tight_layout()
    plt.show()

graficar_patron()