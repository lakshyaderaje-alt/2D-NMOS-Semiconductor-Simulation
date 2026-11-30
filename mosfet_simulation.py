import devsim
import numpy as np
import matplotlib.pyplot as plt
# Device dimensions (in cm)
xmin = -1e-4
xmax =  1e-4

ymin = 0.0
ysi = 1e-4
yox = 1.05e-4
ymetal = 1.55e-4
yair = 1.60e-4
# Create 2D mesh
devsim.create_2d_mesh(mesh="nmos_mesh")

# X direction
for x in [xmin, -4e-5, 0.0, 4e-5, xmax]:
    devsim.add_2d_mesh_line(
        mesh="nmos_mesh", dir="x", pos=x, ps=1e-6
    )

# Y direction
for y in [ymin, ysi, yox, ymetal, yair]:
    devsim.add_2d_mesh_line(
        mesh="nmos_mesh", dir="y", pos=y, ps=1e-6
    )

# Silicon substrate
devsim.add_2d_region(
    mesh="nmos_mesh",
    region="silicon",
    material="Silicon",
    xl=xmin, xh=xmax,
    yl=ymin, yh=ysi
)

# Gate oxide
devsim.add_2d_region(
    mesh="nmos_mesh",
    region="oxide",
    material="Oxide",
    xl=-4e-5, xh=4e-5,
    yl=ysi, yh=yox
)

# Gate material
devsim.add_2d_region(
    mesh="nmos_mesh",
    region="gate",
    material="Metal",
    xl=-4e-5, xh=4e-5,
    yl=yox, yh=ymetal
)
# Air region above gate
devsim.add_2d_region(
    mesh="nmos_mesh",
    region="air",
    material="Air",
    xl=-4e-5,
    xh=4e-5,
    yl=ymetal,
    yh=yair
)
# Interfaces
devsim.add_2d_interface(
    mesh="nmos_mesh",
    name="silicon_oxide",
    region0="silicon",
    region1="oxide",
    xl=-4e-5, xh=4e-5,
    yl=ysi, yh=ysi
)

devsim.add_2d_interface(
    mesh="nmos_mesh",
    name="oxide_gate",
    region0="oxide",
    region1="gate",
    xl=-4e-5, xh=4e-5,
    yl=yox, yh=yox
)
# Add electrical contacts

# Source contact
devsim.add_2d_contact(
    mesh="nmos_mesh",
    name="source",
    region="silicon",
    material="metal",
    xl=xmin,
    xh=-4e-5,
    yl=ysi,
    yh=ysi
)

# Drain contact
devsim.add_2d_contact(
    mesh="nmos_mesh",
    name="drain",
    region="silicon",
    material="metal",
    xl=4e-5,
    xh=xmax,
    yl=ysi,
    yh=ysi
)

# Gate contact
devsim.add_2d_contact(
    mesh="nmos_mesh",
    name="gate",
    region="gate",
    material="metal",
    xl=-4e-5,
    xh=4e-5,
    yl=ymetal,
    yh=ymetal
)
# Finalize device
devsim.finalize_mesh(mesh="nmos_mesh")
devsim.create_device(mesh="nmos_mesh", device="NMOS")
# NMOS doping models

# P-type substrate doping
devsim.node_model(
    device="NMOS",
    region="silicon",
    name="Acceptors",
    equation="1e16"
)

# N-type source and drain doping
devsim.node_model(
    device="NMOS",
    region="silicon",
    name="Donors",
    equation="1e19*(step(-4e-5-x)+step(x-4e-5))"
)

# Net doping concentration
devsim.node_model(
    device="NMOS",
    region="silicon",
    name="NetDoping",
    equation="Donors-Acceptors"
)
print("NMOS doping models created successfully!")
# Verify doping concentrations
donor_values = devsim.get_node_model_values(
    device="NMOS", region="silicon", name="Donors"
)

acceptor_values = devsim.get_node_model_values(
    device="NMOS", region="silicon", name="Acceptors"
)

net_values = devsim.get_node_model_values(
    device="NMOS", region="silicon", name="NetDoping"
)

print("Donor range:", min(donor_values), max(donor_values))
print("Acceptor range:", min(acceptor_values), max(acceptor_values))
print("Net doping range:", min(net_values), max(net_values))
# Get actual device coordinates
x_values = devsim.get_node_model_values(
    device="NMOS", region="silicon", name="x"
)

y_values = devsim.get_node_model_values(
    device="NMOS", region="silicon", name="y"
)

net_array = np.asarray(net_values, dtype=float)
x_array = np.asarray(x_values, dtype=float)
y_array = np.asarray(y_values, dtype=float)

# Convert doping values to signed logarithmic scale
signed_log_doping = np.sign(net_array) * np.log10(np.abs(net_array))

# Create doping profile graph
plt.figure(figsize=(9, 5))

scatter = plt.scatter(
    x_array * 1e4,
    y_array * 1e4,
    c=signed_log_doping,
    cmap="coolwarm",
    s=4
)

plt.colorbar(scatter, label="Signed log10(|Net doping| [cm^-3])")
plt.xlabel("X position (µm)")
plt.ylabel("Y position (µm)")
plt.title("2D NMOS Net Doping Concentration Profile")
plt.tight_layout()

plt.savefig("results/nmos_doping_profile.png", dpi=300)
plt.close()

print("Doping profile saved successfully!")
print("NMOS 2D geometry created successfully!")
print("Regions:", devsim.get_region_list(device="NMOS"))
print("Contacts:", devsim.get_contact_list(device="NMOS"))