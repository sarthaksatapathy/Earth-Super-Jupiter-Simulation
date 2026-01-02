import numpy as np
import matplotlib.pyplot as plt

#-----Physical Constants-----
G = 6.67430e-11 

#----Masses(kg)----

M_earth = 5.972e24
M_jupiter = 1.898e27
M_super_jupiter = 500 * M_jupiter

#-----Postion (Meters)----

earth_pos = np.array([1.5e11, 0.0])
jupiter_pos = np.array([0.0, 0.0])

#----Velocities(m/s)------

earth_vel = np.array([0.0, 30000.0])
jupiter_vel = np.array([0.0, 0.0])

#---Time Settings----

dt = 60*60
steps = 15000

#---Storage for Plotting-----

earth_positions = []
jupiter_positions = []

#----Simulation Loop-----

for _ in range(steps):
    r = jupiter_pos - earth_pos
    distance = np.linalg.norm(r)

    force = G * M_earth * M_jupiter * M_super_jupiter / distance ** 2

    force_dir = r/distance

    earth_acc = force * force_dir / M_earth
    jupiter_acc = force * force_dir / M_super_jupiter

    earth_vel += earth_acc * dt
    jupiter_vel += jupiter_acc *dt

    earth_pos += earth_vel * dt 
    jupiter_pos += jupiter_vel * dt

    earth_positions.append(earth_pos.copy())
    jupiter_positions.append(jupiter_pos.copy())

#-----Convert To Arrays-----

earth_positions = np.array(earth_positions)
jupiter_positions = np.array(jupiter_positions)

#-----Visualization

plt.figure(figsize=(8, 8))
plt.plot(earth_positions[:, 0], earth_positions[:, 1], label="Earth Orbit")
plt.scatter(0, 0, color="red", s=100, label="Super Jupiter")

plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("Gravitational Simulation: Earth and Super Jupiter")
plt.legend()
plt.grid()
plt.axis("equal")

plt.savefig("orbit_plot.png")
plt.show()