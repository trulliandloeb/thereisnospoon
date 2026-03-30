"""
Loss landscape visualization: 2D surface with gradient descent path,
showing saddle points, flat minima, and sharp minima.
Bilingual version (English + Chinese).
"""
import numpy as np
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['Noto Sans CJK JP', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib import cm

fig, axes = plt.subplots(1, 2, figsize=(16, 7))  # ~17% taller

# --- Panel 1: Loss surface with gradient descent path ---
ax = axes[0]

# Create a loss landscape with interesting features
x = np.linspace(-3, 3, 200)
y = np.linspace(-3, 3, 200)
X, Y = np.meshgrid(x, y)

# Landscape with a flat minimum, a sharp minimum, and a saddle
Z = (0.5 * (X**2 + Y**2)
     - 2.0 * np.exp(-((X - 1.5)**2 + (Y - 1.5)**2) / 0.15)   # sharp minimum
     - 1.5 * np.exp(-((X + 1)**2 + (Y + 1)**2) / 1.5)          # flat minimum
     + 0.3 * np.sin(2 * X) * np.cos(2 * Y))                     # texture

# Contour plot
levels = np.linspace(Z.min(), Z.min() + 5, 25)
ax.contourf(X, Y, Z, levels=levels, cmap='viridis_r', alpha=0.8, rasterized=True)
ax.contour(X, Y, Z, levels=levels, colors='white', linewidths=0.3, alpha=0.5)

# Gradient descent path (simulated)
path_x = [2.5, 2.2, 1.9, 1.7, 1.55, 1.5, 1.5]
path_y = [2.5, 2.3, 2.0, 1.8, 1.6, 1.52, 1.5]
ax.plot(path_x, path_y, 'o-', color='#e74c3c', markersize=5, linewidth=2, label='Gradient descent path')
ax.plot(path_x[0], path_y[0], '*', color='#e74c3c', markersize=15, zorder=5)
ax.text(path_x[0] + 0.1, path_y[0] + 0.15, 'start 起点', fontsize=10, color='#e74c3c', fontweight='bold')

# Label features
ax.annotate('Sharp 尖锐\nminimum 极小值', xy=(1.5, 1.5), xytext=(2.8, 0.5),
            fontsize=10, fontweight='bold', color='white',
            arrowprops=dict(arrowstyle='->', color='white', lw=1.5),
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#333333', alpha=0.8))

ax.annotate('Flat 平坦\nminimum 极小值', xy=(-1, -1), xytext=(-2.5, 0.5),
            fontsize=10, fontweight='bold', color='white',
            arrowprops=dict(arrowstyle='->', color='white', lw=1.5),
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#333333', alpha=0.8))

ax.set_xlabel('Weight 1 权重1', fontsize=12)
ax.set_ylabel('Weight 2 权重2', fontsize=12)
ax.set_title('Loss Landscape (top-down view)\n损失地形（俯视图）', fontsize=14, fontweight='bold')

# --- Panel 2: Cross-section showing sharp vs flat minima ---
ax = axes[1]

x_cross = np.linspace(-4, 4, 300)

# Sharp minimum
y_sharp = 3 * x_cross**2
# Flat minimum
y_flat = 0.2 * x_cross**4 - 1.5 * x_cross**2 + 2

# Saddle region
y_saddle = -0.3 * x_cross**2 + 0.05 * x_cross**4 + 1.5

ax.plot(x_cross, y_sharp, '-', color='#e74c3c', linewidth=2.5, label='Sharp minimum 尖锐极小值')
ax.plot(x_cross, y_flat, '-', color='#27ae60', linewidth=2.5, label='Flat minimum 平坦极小值')
ax.plot(x_cross, y_saddle, '-', color='#f39c12', linewidth=2.5, label='Saddle point 鞍点')

# Annotate
ax.annotate('Sharp: low loss but fragile.\nSmall perturbation → big loss increase.\n'
            '尖锐：损失低但脆弱。小扰动→大损失增加。',
            xy=(0, 0), xytext=(1.5, 8),
            fontsize=9, color='#e74c3c',
            arrowprops=dict(arrowstyle='->', color='#e74c3c', lw=1.5))

ax.annotate('Flat: robust to perturbation.\nGeneralizes better.\n'
            '平坦：对扰动鲁棒。泛化更好。',
            xy=(0, 2), xytext=(-3.5, 8),
            fontsize=9, color='#27ae60',
            arrowprops=dict(arrowstyle='->', color='#27ae60', lw=1.5))

ax.annotate('Saddle: gradient is zero\nbut escape routes exist.\n'
            '鞍点：梯度为零但有逃逸路径。',
            xy=(0, 1.5), xytext=(1.5, 12),
            fontsize=9, color='#f39c12',
            arrowprops=dict(arrowstyle='->', color='#f39c12', lw=1.5))

ax.set_xlabel('Weight value 权重值', fontsize=12)
ax.set_ylabel('Loss 损失', fontsize=12)
ax.set_title('Cross-Section: Why Shape Matters\n截面：为何形状很重要', fontsize=14, fontweight='bold')
ax.set_ylim(-2, 15)
ax.legend(fontsize=10, loc='upper right')
ax.axhline(0, color='#cccccc', linewidth=0.5)

plt.suptitle('The Loss Landscape: Where Training Gets Stuck and Why\n损失地形：训练卡住的原因',
             fontsize=16, fontweight='bold', y=1.04)
plt.tight_layout()
plt.savefig('figures_zh/11_loss_landscape.svg', format='svg', bbox_inches='tight')
plt.savefig('figures_zh/11_loss_landscape.png', format='png', dpi=150, bbox_inches='tight')
print("Saved 11_loss_landscape (bilingual)")
