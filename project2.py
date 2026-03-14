import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Flow parameters
velocity = 40          # m/s
kinematic_viscosity = 1.5e-5

# Distance along plate
x = np.linspace(0.01, 1, 100)

# Reynolds number
Re = velocity * x / kinematic_viscosity

# Boundary layer thickness (laminar)
delta = 5 * x / np.sqrt(Re)

# Store data
df = pd.DataFrame({
    "Distance": x,
    "Reynolds_Number": Re,
    "Boundary_Layer_Thickness": delta
})

print(df.head())

# Plot boundary layer growth
plt.figure()
plt.plot(x, delta)
plt.xlabel("Distance along surface (m)")
plt.ylabel("Boundary Layer Thickness (m)")
plt.title("Boundary Layer Growth over Flat Plate")
plt.grid()
plt.show()
