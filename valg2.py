import matplotlib.pyplot as plt
import numpy as np

# --- 1. Data Generering ---
np.random.seed(42)
Y = np.random.uniform(1, 5, (30, 3)) 
farveListe = ['blue', 'green', 'red', 'orange']
X_kategorier = np.random.randint(0, len(farveListe), size=30) 
mit_punkt = [2, 3, 2]

# --- 2. Opsætning ---
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# --- 3. Plot kandidaterne ---
for i in range(len(Y)):
    ax.scatter(Y[i, 0], Y[i, 1], Y[i, 2], 
               color=farveListe[X_kategorier[i]], 
               s=150, alpha=0.7)

# --- 4. Plot "mig" ---
ax.scatter(mit_punkt[0], mit_punkt[1], mit_punkt[2], 
           color='magenta', s=500, edgecolor='black', label='Mig')

# --- 5. Formatering (DEN RETTEDE DEL) ---
ax.set_title("Kandidattest Visualisering", fontsize=24, fontweight='bold')
ax.set_xlabel("Boligskat", fontsize=16)
ax.set_ylabel("Ukraine", fontsize=16)
ax.set_zlabel("Storebededag", fontsize=16)

# Her er rettelsen: w_xaxis -> xaxis
ax.xaxis.set_pane_color((0.95, 0.95, 0.95, 1.0)) 
ax.yaxis.set_pane_color((0.95, 0.95, 0.95, 1.0))
ax.zaxis.set_pane_color((0.95, 0.95, 0.95, 1.0))

ax.set_xlim(1, 5)
ax.set_ylim(1, 5)
ax.set_zlim(1, 5)

plt.show()
