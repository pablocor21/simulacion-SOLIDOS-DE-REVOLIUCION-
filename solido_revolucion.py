"""
=============================================================================
  SÓLIDO DE REVOLUCIÓN - Simulación 3D Interactiva
=============================================================================
  f(x) = x + 1  y  g(x) = 1  en [0, 3]
  Girando alrededor del eje y = 5
  Método de Arandelas (Washers)
=============================================================================
  Universidad Cooperativa de Colombia - Cálculo Integral
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.gridspec as gridspec


# ─────────────────────────────────────────────────────────────────────────────
# PARÁMETROS
# ─────────────────────────────────────────────────────────────────────────────
a, b = 0, 3             # Intervalo [a, b]
eje_rotacion = 5         # Eje de rotación: y = 5
n_theta = 120            # Resolución angular (puntos alrededor del eje)
n_x = 200                # Resolución en x
n_discos = 15            # Número de discos para la aproximación visual


# ─────────────────────────────────────────────────────────────────────────────
# FUNCIONES
# ─────────────────────────────────────────────────────────────────────────────
def f(x):
    """Función superior: f(x) = x + 1"""
    return x + 1

def g(x):
    """Función inferior: g(x) = 1"""
    return np.ones_like(x)


# ─────────────────────────────────────────────────────────────────────────────
# CÁLCULO DEL VOLUMEN (Método de Arandelas)
# ─────────────────────────────────────────────────────────────────────────────
# Girando alrededor de y = 5:
#   Radio exterior R(x) = |5 - g(x)| = |5 - 1| = 4
#   Radio interior r(x) = |5 - f(x)| = |5 - (x+1)| = 4 - x
#
# V = π ∫₀³ [R(x)² - r(x)²] dx
#   = π ∫₀³ [16 - (4-x)²] dx
#   = π ∫₀³ [16 - 16 + 8x - x²] dx
#   = π ∫₀³ [8x - x²] dx
#   = π [4x² - x³/3]₀³
#   = π [4(9) - 9]
#   = π [36 - 9]
#   = 27π ≈ 84.823

def volumen_exacto():
    """Calcula el volumen exacto analíticamente."""
    return 27 * np.pi

def volumen_numerico(n=10000):
    """Calcula el volumen numéricamente usando la regla de Simpson."""
    x = np.linspace(a, b, n + 1)
    R = np.abs(eje_rotacion - g(x))   # Radio exterior
    r = np.abs(eje_rotacion - f(x))   # Radio interior
    integrando = R**2 - r**2
    # Regla de Simpson
    dx = (b - a) / n
    vol = np.pi * (dx / 3) * (integrando[0] + integrando[-1] +
                                4 * np.sum(integrando[1::2]) +
                                2 * np.sum(integrando[2:-1:2]))
    return vol


# ─────────────────────────────────────────────────────────────────────────────
# FIGURA 1: VISTA 2D - Región y radios
# ─────────────────────────────────────────────────────────────────────────────
def grafica_2d():
    """Genera la vista 2D con la región sombreada y los radios."""
    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor('#1a1a2e')
    ax.set_facecolor('#16213e')

    x = np.linspace(a, b, 300)

    # Región entre las curvas
    ax.fill_between(x, f(x), g(x), alpha=0.35, color='#e94560',
                     label='Región entre f(x) y g(x)')

    # Funciones
    ax.plot(x, f(x), color='#00d2ff', linewidth=2.5, label=r'$f(x) = x + 1$')
    ax.plot(x, g(x), color='#ff6b6b', linewidth=2.5, label=r'$g(x) = 1$')

    # Eje de rotación
    ax.axhline(y=eje_rotacion, color='#ffd93d', linewidth=2, linestyle='--',
               label=f'Eje de rotación: y = {eje_rotacion}')

    # Mostrar radios en un punto ejemplo (x = 1.5)
    x_ej = 1.5
    # Radio exterior: de y=5 a g(x_ej)=1
    ax.annotate('', xy=(x_ej, g(np.array([x_ej]))[0]), xytext=(x_ej, eje_rotacion),
                arrowprops=dict(arrowstyle='<->', color='#ff9f43', lw=2))
    ax.text(x_ej + 0.15, 3.0, r'$R(x) = 4$', color='#ff9f43', fontsize=12,
            fontweight='bold')

    # Radio interior: de y=5 a f(x_ej)=x_ej+1
    x_ej2 = 2.0
    ax.annotate('', xy=(x_ej2, f(np.array([x_ej2]))[0]), xytext=(x_ej2, eje_rotacion),
                arrowprops=dict(arrowstyle='<->', color='#6c5ce7', lw=2))
    ax.text(x_ej2 + 0.15, 3.8, r'$r(x) = 4 - x$', color='#6c5ce7', fontsize=12,
            fontweight='bold')

    # Líneas verticales en los límites
    ax.axvline(x=a, color='white', linewidth=0.8, linestyle=':', alpha=0.5)
    ax.axvline(x=b, color='white', linewidth=0.8, linestyle=':', alpha=0.5)

    # Estilo
    ax.set_xlabel('x', fontsize=14, color='white')
    ax.set_ylabel('y', fontsize=14, color='white')
    ax.set_title('Región a rotar y radios de arandela',
                 fontsize=16, fontweight='bold', color='white', pad=15)
    ax.legend(fontsize=11, loc='upper left',
              facecolor='#1a1a2e', edgecolor='#e94560', labelcolor='white')
    ax.tick_params(colors='white')
    ax.set_xlim(-0.5, 4)
    ax.set_ylim(-0.5, 6.5)
    ax.grid(True, alpha=0.15, color='white')

    for spine in ax.spines.values():
        spine.set_color('#e94560')
        spine.set_linewidth(1.2)

    # Anotación del volumen
    V = volumen_exacto()
    texto_vol = (f"Volumen = 27π ≈ {V:.4f} u³")
    ax.text(0.98, 0.05, texto_vol, transform=ax.transAxes, fontsize=13,
            verticalalignment='bottom', horizontalalignment='right',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#0f3460',
                      edgecolor='#e94560', alpha=0.9),
            color='#00d2ff', fontweight='bold')

    plt.tight_layout()
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# FIGURA 2: SÓLIDO DE REVOLUCIÓN 3D
# ─────────────────────────────────────────────────────────────────────────────
def grafica_3d():
    """Genera la vista 3D del sólido de revolución."""
    fig = plt.figure(figsize=(12, 9))
    fig.patch.set_facecolor('#1a1a2e')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('#1a1a2e')

    x = np.linspace(a, b, n_x)
    theta = np.linspace(0, 2 * np.pi, n_theta)
    X_mesh, Theta_mesh = np.meshgrid(x, theta)

    # ── Superficie exterior (generada por g(x) = 1, más lejos del eje) ──
    R_ext = np.abs(eje_rotacion - g(x))   # = 4 para todo x
    Y_ext = eje_rotacion - R_ext[np.newaxis, :] * np.cos(Theta_mesh)
    Z_ext = R_ext[np.newaxis, :] * np.sin(Theta_mesh)

    # ── Superficie interior (generada por f(x) = x+1, más cerca del eje) ──
    R_int = np.abs(eje_rotacion - f(x))   # = 4 - x
    Y_int = eje_rotacion - R_int[np.newaxis, :] * np.cos(Theta_mesh)
    Z_int = R_int[np.newaxis, :] * np.sin(Theta_mesh)

    # Colores con gradiente
    norm_ext = plt.Normalize(X_mesh.min(), X_mesh.max())
    colors_ext = cm.cool(norm_ext(X_mesh))
    colors_ext[..., 3] = 0.45  # transparencia

    colors_int = cm.magma(norm_ext(X_mesh))
    colors_int[..., 3] = 0.55

    # Dibujar superficies
    ax.plot_surface(X_mesh, Y_ext, Z_ext, facecolors=colors_ext,
                    rstride=2, cstride=2, shade=True)
    ax.plot_surface(X_mesh, Y_int, Z_int, facecolors=colors_int,
                    rstride=2, cstride=2, shade=True)

    # ── Tapas en x = 0 y x = 3 ──
    theta_tapa = np.linspace(0, 2 * np.pi, n_theta)
    for x_tapa in [a, b]:
        R_out = np.abs(eje_rotacion - g(np.array([x_tapa]))[0])
        R_in = np.abs(eje_rotacion - f(np.array([x_tapa]))[0])
        r_tapa = np.linspace(R_in, R_out, 30)
        R_grid, T_grid = np.meshgrid(r_tapa, theta_tapa)
        X_tapa = np.full_like(R_grid, x_tapa)
        Y_tapa = eje_rotacion - R_grid * np.cos(T_grid)
        Z_tapa = R_grid * np.sin(T_grid)
        ax.plot_surface(X_tapa, Y_tapa, Z_tapa, color='#e94560',
                        alpha=0.3, rstride=3, cstride=3)

    # ── Eje de rotación ──
    x_eje = np.linspace(a - 0.5, b + 0.5, 50)
    ax.plot(x_eje, np.full_like(x_eje, eje_rotacion),
            np.zeros_like(x_eje), color='#ffd93d', linewidth=2,
            linestyle='--', label=f'Eje y = {eje_rotacion}')

    # ── Curvas generatrices (sin rotar) ──
    x_curva = np.linspace(a, b, 100)
    ax.plot(x_curva, f(x_curva), np.zeros_like(x_curva),
            color='#00d2ff', linewidth=3, label=r'$f(x) = x + 1$')
    ax.plot(x_curva, g(x_curva), np.zeros_like(x_curva),
            color='#ff6b6b', linewidth=3, label=r'$g(x) = 1$')

    # Estilo del eje 3D
    ax.set_xlabel('X', fontsize=12, color='white', labelpad=10)
    ax.set_ylabel('Y', fontsize=12, color='white', labelpad=10)
    ax.set_zlabel('Z', fontsize=12, color='white', labelpad=10)
    ax.set_title('Sólido de revolución alrededor de y = 5',
                 fontsize=16, fontweight='bold', color='white', pad=20)
    ax.legend(fontsize=10, loc='upper left',
              facecolor='#1a1a2e', edgecolor='#e94560', labelcolor='white')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.tick_params(axis='z', colors='white')

    # Ángulo de vista inicial
    ax.view_init(elev=20, azim=-60)

    # Color de los paneles
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor('#e94560')
    ax.yaxis.pane.set_edgecolor('#e94560')
    ax.zaxis.pane.set_edgecolor('#e94560')

    plt.tight_layout()

    # ── Animación de rotación automática ──
    def rotar(frame):
        ax.view_init(elev=20, azim=-60 + frame)
        return []

    anim = FuncAnimation(fig, rotar, frames=range(360),
                         interval=50, blit=False, repeat=True)

    return fig, anim


# ─────────────────────────────────────────────────────────────────────────────
# FIGURA 3: ARANDELAS (WASHERS) - Aproximación por discos
# ─────────────────────────────────────────────────────────────────────────────
def grafica_arandelas():
    """Muestra las arandelas individuales que aproximan el volumen."""
    fig = plt.figure(figsize=(12, 9))
    fig.patch.set_facecolor('#1a1a2e')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('#1a1a2e')

    theta = np.linspace(0, 2 * np.pi, n_theta)
    x_discos = np.linspace(a, b, n_discos + 1)
    dx = (b - a) / n_discos

    colores = cm.plasma(np.linspace(0.2, 0.9, n_discos))

    vol_aprox = 0

    for i in range(n_discos):
        x_mid = (x_discos[i] + x_discos[i + 1]) / 2
        R_out = np.abs(eje_rotacion - g(np.array([x_mid]))[0])  # = 4
        R_in = np.abs(eje_rotacion - f(np.array([x_mid]))[0])   # = 4 - x_mid

        # Volumen de esta arandela
        vol_disco = np.pi * (R_out**2 - R_in**2) * dx
        vol_aprox += vol_disco

        # Superficie exterior del disco
        T, Xd = np.meshgrid(theta, [x_discos[i], x_discos[i + 1]])
        Y_out = eje_rotacion - R_out * np.cos(T)
        Z_out = R_out * np.sin(T)
        ax.plot_surface(Xd, Y_out, Z_out, color=colores[i], alpha=0.5,
                        rstride=1, cstride=5)

        # Superficie interior del disco
        Y_in = eje_rotacion - R_in * np.cos(T)
        Z_in = R_in * np.sin(T)
        ax.plot_surface(Xd, Y_in, Z_in, color=colores[i], alpha=0.6,
                        rstride=1, cstride=5)

        # Tapas del disco (anillos)
        r_tapa = np.linspace(R_in, R_out, 10)
        R_grid, T_grid = np.meshgrid(r_tapa, theta)
        for x_pos in [x_discos[i], x_discos[i + 1]]:
            X_tapa = np.full_like(R_grid, x_pos)
            Y_tapa = eje_rotacion - R_grid * np.cos(T_grid)
            Z_tapa = R_grid * np.sin(T_grid)
            ax.plot_surface(X_tapa, Y_tapa, Z_tapa, color=colores[i],
                            alpha=0.25, rstride=5, cstride=5)

    # Eje de rotación
    x_eje = np.linspace(a - 0.3, b + 0.3, 50)
    ax.plot(x_eje, np.full_like(x_eje, eje_rotacion),
            np.zeros_like(x_eje), color='#ffd93d', linewidth=2,
            linestyle='--', label=f'Eje y = {eje_rotacion}')

    ax.set_xlabel('X', fontsize=12, color='white', labelpad=10)
    ax.set_ylabel('Y', fontsize=12, color='white', labelpad=10)
    ax.set_zlabel('Z', fontsize=12, color='white', labelpad=10)
    ax.set_title(f'Aproximación por {n_discos} arandelas\n'
                 f'V ≈ {vol_aprox:.4f}  (exacto = {volumen_exacto():.4f})',
                 fontsize=14, fontweight='bold', color='white', pad=15)
    ax.legend(fontsize=10, facecolor='#1a1a2e', edgecolor='#e94560',
              labelcolor='white')
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.tick_params(axis='z', colors='white')
    ax.view_init(elev=25, azim=-50)
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor('#e94560')
    ax.yaxis.pane.set_edgecolor('#e94560')
    ax.zaxis.pane.set_edgecolor('#e94560')

    plt.tight_layout()
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# FIGURA 4: DEMOSTRACIÓN PASO A PASO (Panel combinado)
# ─────────────────────────────────────────────────────────────────────────────
def grafica_resumen():
    """Crea un panel resumen con toda la información relevante."""
    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor('#1a1a2e')
    gs = gridspec.GridSpec(2, 2, hspace=0.35, wspace=0.3)

    x = np.linspace(a, b, 300)

    # ── Panel 1: Funciones originales ──
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor('#16213e')
    ax1.fill_between(x, f(x), g(x), alpha=0.3, color='#e94560')
    ax1.plot(x, f(x), '#00d2ff', lw=2.5, label=r'$f(x)=x+1$')
    ax1.plot(x, g(x), '#ff6b6b', lw=2.5, label=r'$g(x)=1$')
    ax1.axhline(y=5, color='#ffd93d', lw=1.5, ls='--', label='y = 5')
    ax1.set_title('① Funciones y región', color='white', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=9, facecolor='#1a1a2e', edgecolor='#e94560', labelcolor='white')
    ax1.tick_params(colors='white')
    ax1.grid(True, alpha=0.1, color='white')
    for s in ax1.spines.values(): s.set_color('#e94560')

    # ── Panel 2: Radios ──
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_facecolor('#16213e')
    R_ext = np.abs(eje_rotacion - g(x))
    r_int = np.abs(eje_rotacion - f(x))
    ax2.fill_between(x, R_ext, r_int, alpha=0.3, color='#6c5ce7')
    ax2.plot(x, R_ext, '#ff9f43', lw=2.5, label=r'$R(x) = 4$')
    ax2.plot(x, r_int, '#6c5ce7', lw=2.5, label=r'$r(x) = 4-x$')
    ax2.set_title('② Radios exterior e interior', color='white', fontsize=13, fontweight='bold')
    ax2.legend(fontsize=9, facecolor='#1a1a2e', edgecolor='#e94560', labelcolor='white')
    ax2.tick_params(colors='white')
    ax2.grid(True, alpha=0.1, color='white')
    for s in ax2.spines.values(): s.set_color('#e94560')

    # ── Panel 3: Integrando ──
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.set_facecolor('#16213e')
    integrando = R_ext**2 - r_int**2
    ax3.fill_between(x, integrando, alpha=0.35, color='#00b894')
    ax3.plot(x, integrando, '#00d2ff', lw=2.5, label=r'$R^2 - r^2 = 8x - x^2$')
    ax3.set_title('③ Integrando (Área de arandela)', color='white',
                  fontsize=13, fontweight='bold')
    ax3.legend(fontsize=9, facecolor='#1a1a2e', edgecolor='#e94560', labelcolor='white')
    ax3.tick_params(colors='white')
    ax3.grid(True, alpha=0.1, color='white')
    for s in ax3.spines.values(): s.set_color('#e94560')

    # ── Panel 4: Fórmula y resultado ──
    ax4 = fig.add_subplot(gs[1, 1])
    ax4.set_facecolor('#16213e')
    ax4.axis('off')

    V_exacto = volumen_exacto()
    V_num = volumen_numerico()

    texto = (
        r"$\bf{Método\ de\ Arandelas\ (Washers)}$" + "\n\n"
        r"$V = \pi \int_{0}^{3} \left[ R(x)^2 - r(x)^2 \right] dx$" + "\n\n"
        r"$R(x) = |5 - g(x)| = |5 - 1| = 4$" + "\n"
        r"$r(x) = |5 - f(x)| = |5 - (x+1)| = 4 - x$" + "\n\n"
        r"$V = \pi \int_{0}^{3} \left[ 16 - (4-x)^2 \right] dx$" + "\n\n"
        r"$V = \pi \int_{0}^{3} \left[ 8x - x^2 \right] dx$" + "\n\n"
        r"$V = \pi \left[ 4x^2 - \frac{x^3}{3} \right]_{0}^{3}$" + "\n\n"
        r"$V = \pi \left[ 36 - 9 \right] = 27\pi$" + "\n\n"
        f"V = 27π ≈ {V_exacto:.4f} u³\n"
        f"V (numérico) ≈ {V_num:.4f} u³"
    )
    ax4.text(0.05, 0.95, texto, transform=ax4.transAxes, fontsize=12,
             verticalalignment='top', color='white', family='monospace',
             bbox=dict(boxstyle='round,pad=0.8', facecolor='#0f3460',
                       edgecolor='#e94560', alpha=0.95))
    ax4.set_title('④ Desarrollo analítico', color='white', fontsize=13,
                  fontweight='bold')
    for s in ax4.spines.values(): s.set_color('#e94560')

    fig.suptitle('Sólido de Revolución — f(x)=x+1, g(x)=1 en [0,3] — Eje y=5',
                 fontsize=18, fontweight='bold', color='#00d2ff', y=0.98)

    plt.subplots_adjust(left=0.05, right=0.95, top=0.92, bottom=0.05,
                         hspace=0.35, wspace=0.3)
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
def main():
    print("=" * 65)
    print("  SOLIDO DE REVOLUCION")
    print("  f(x) = x + 1,  g(x) = 1,  en [0, 3]")
    print("  Girando alrededor del eje y = 5")
    print("=" * 65)

    V_exacto = volumen_exacto()
    V_num = volumen_numerico()

    print(f"\n  Volumen exacto:   27*pi = {V_exacto:.6f} u^3")
    print(f"  Volumen numerico:       {V_num:.6f} u^3")
    print(f"  Error relativo:         {abs(V_exacto - V_num)/V_exacto * 100:.10f} %")
    print()

    # Generar todas las figuras
    print("  Generando graficas...")

    fig1 = grafica_2d()
    fig2, anim2 = grafica_3d()
    fig3 = grafica_arandelas()
    fig4 = grafica_resumen()

    print("  [OK] Grafica 2D - Region y radios")
    print("  [OK] Grafica 3D - Solido completo")
    print("  [OK] Grafica 3D - Aproximacion por arandelas")
    print("  [OK] Panel resumen con desarrollo analitico")
    print()
    print("  Cierra las ventanas de gráficas para finalizar.")
    print("=" * 65)

    plt.show()


if __name__ == "__main__":
    main()
