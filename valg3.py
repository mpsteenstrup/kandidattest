import matplotlib.pyplot as plt
import numpy as np

# --- 1. Data Generering ---
np.random.seed(42)
kandidater_n = 30
Y = np.random.uniform(1, 4, (kandidater_n, 3)) 
farveListe = ['blue', 'green', 'red', 'orange']
X_kategorier = np.random.randint(0, len(farveListe), size=kandidater_n) 
mit_punkt = [2, 3, 2]
emner = ["Boligskat", "Ukraine", "Storebededag"]

# --- 2. Funktion til at lave 2D plots ---
def lav_2d_plot(idx1, idx2):
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Plot kandidater
    for k in range(kandidater_n):
        ax.scatter(Y[k, idx1], Y[k, idx2], color=farveListe[X_kategorier[k]], s=80, alpha=0.6)
    
    # Plot "Mig"
    ax.scatter(mit_punkt[idx1], mit_punkt[idx2], color='magenta', s=200, edgecolor='black', label='Mig', zorder=5)
    
    ax.set_xlabel(emner[idx1], fontweight='bold')
    ax.set_ylabel(emner[idx2], fontweight='bold')
    ax.set_title(f"2D Sammenligning: {emner[idx1]} vs {emner[idx2]}", fontsize=14)
    ax.set_xlim(1, 4)
    ax.set_ylim(1, 4)
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()
    
    print(f"Viser {emner[idx1]} vs {emner[idx2]}. Luk vinduet for at fortsætte...")
    plt.show() # Scriptet pauser her, indtil vinduet lukkes

# --- 3. Kør de tre 2D plots sekventielt ---
kombinationer = [(0, 1), (0, 2), (1, 2)]
for i1, i2 in kombinationer:
    lav_2d_plot(i1, i2)

# --- 4. Det endelige 3D plot ---
fig3d = plt.figure(figsize=(10, 8))
ax3d = fig3d.add_subplot(111, projection='3d')

for k in range(kandidater_n):
    ax3d.scatter(Y[k, 0], Y[k, 1], Y[k, 2], color=farveListe[X_kategorier[k]], s=100, alpha=0.6)

ax3d.scatter(mit_punkt[0], mit_punkt[1], mit_punkt[2], color='magenta', s=400, edgecolor='black', label='Mig')

ax3d.set_title("Endelig 3D Visualisering", fontsize=18, fontweight='bold')
ax3d.set_xlabel(emner[0])
ax3d.set_ylabel(emner[1])
ax3d.set_zlabel(emner[2])

# Opdateret pane-farve (Matplotlib 3.4+)
ax3d.xaxis.set_pane_color((0.95, 0.95, 0.95, 1.0))
ax3d.yaxis.set_pane_color((0.95, 0.95, 0.95, 1.0))
ax3d.zaxis.set_pane_color((0.95, 0.95, 0.95, 1.0))

ax3d.set_xlim(1, 4)
ax3d.set_ylim(1, 4)
ax3d.set_zlim(1, 4)

print("Viser 3D overblik. Dette er det sidste plot.")
plt.show()
