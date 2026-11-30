2D NMOS Semiconductor Device Simulation using DEVSIM TCAD

1. Project Overview

This project focuses on creating a 2D NMOS (N-channel Metal Oxide Semiconductor) device structure using DEVSIM TCAD.

The project demonstrates semiconductor device geometry creation, electrical contacts, doping concentration models, and 2D doping profile visualization.

2. Tools and Technologies

- Python 3.12
- DEVSIM TCAD
- NumPy
- Matplotlib
- Visual Studio Code

3. Project Structure

Semiconductor_Project/
├── data/
├── documentation/
├── results/
│   └── nmos_doping_profile.png
├── src/
│   ├── device_geometry.py
│   ├── doping.py
│   └── mosfet_simulation.py
└── README.md

4. Project Features

- 2D NMOS device geometry creation
- Silicon substrate and gate oxide regions
- Source, drain and gate contacts
- Donor and acceptor doping models
- Net doping concentration calculation
- 2D doping profile visualization

5. Doping Parameters

- Substrate acceptor concentration: 1 × 10¹⁶ cm⁻³
- Source and drain donor concentration: 1 × 10¹⁹ cm⁻³

6. Simulation Result

2D NMOS Net Doping Concentration Profile

![NMOS Doping Profile](results/nmos_doping_profile.png)

The graph shows the N-type source and drain regions and the P-type substrate/channel region.

7. Current Project Status

Completed:

- Device geometry
- Electrical contacts
- Doping models
- Doping concentration verification
- 2D doping profile visualization

Future work:

- Semiconductor device physics
- Electrical characteristics
- Transfer characteristics (Id–VGS)
- Output characteristics (Id–VDS)

8. Learning Objective

To understand NMOS device structure, semiconductor doping, and numerical device simulation using Python and DEVSIM TCAD.