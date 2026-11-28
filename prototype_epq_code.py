# -*- coding: utf-8 -*-
"""
Created on Sat Nov 14 18:24:29 2026

@author: chidi
"""

## Imports
import cantera as ct
import matplotlib.pyplot as plt



## Main

''' Here I am setting up my variables that I will use in the program,
for the mixture (of fuel and air), the moles of the mixture components,
some lists so I can carry out the simulation and plot out the data later,
and some booleans, so I can change the appearance of the plots depending
on whether the reaction is oxygen lean (excess), oxygen rich (deficient),
or stoichiometric (ideal) '''

gas = ct.Solution('gri30.yaml')
molFuel = float(input("Enter moles of fuel: "))
molAir = float(input("Enter moles of air: "))
simTimes = []
temperatures = []
concentrations = []
lean, rich, stoichiometric = False, False, False


''' Setting the temperature and pressure of the mixture to 1200 kelvin
and one atmosphere (~100,000 pascals). Then, I set the moles of the
components in the mixture that I got from the user '''

gas.TP = 1200, ct.one_atm
gas.X = {'C3H8':(molFuel), 'O2':(molAir * 0.21), 'N2':(molAir * 0.79)}


''' I'm now calculating the stoichiometric air-to-fuel ratio, and the
stoichiometric fuel-to-air ratio. Then, I calculate the actual ratios,
and compare them with the stoichiometric one. The variable "phi"
compares the actual fuel-to-air ratio with the stoichiometric
fuel-to-air ratio. We can use "phi", and its reciprocal "lambd"
(meant to be lambda but you cannot use the word lambda as a variable)
to identify whether the combustion reaction will be lean or rich'''

afrStoichio = (23.8 * 29) / (1 * 44)
farStoichio = 1 / afrStoichio

phi = ((molFuel * 44) / (molAir * 29)) / farStoichio
lambd = 1 / phi

if ((phi < 1) and (lambd > 1)):
    print("Mixture is lean; excess oxygen is a byproduct")
    lean == True
elif ((phi > 1) and (lambd < 1)):
    print("Mixture is rich; unburned hydrocarbons and or soot is formed as a byproduct")
    rich == True
elif ((phi == 1) and (lambd == 1)):
    print("Mixture is stoichiometric; no other products but nitrogen, water and carbon dioxide are formed.")
    stoichiometric == True
else:
    print("Error in calculations. Numbers may be nonsensical")


''' Now I'm going to simulate the reaction. I will make a cantera Reactor
variable of the gas mixture. Then, I will put that variable inside of
a cantera Reactor Network variable. The Reactor Network variable
"simulation" will then allow me to simulate through steps in time. Whilst
the program is progressing through time, it will constantly update in
the reaction, and put its current temperature and concentration of fuel
inside of a list. I need them in lists so I can plot them using
matplotlib '''

combustionReactor = ct.Reactor(gas)
simulation = ct.ReactorNet([combustionReactor])
i_c3h8 = gas.species_index("C3H8")


while (simulation.time < 0.05):
    simulation.step()
    simTimes.append(simulation.time)
    temperatures.append(combustionReactor.T)
    concentrations.append(combustionReactor.thermo.X[i_c3h8])


''' Now that I've gotten the temperatures and concentrations of the
reaction over time, I will plot my data '''

fig = plt.figure(figsize=(11.2, 4.6), facecolor="#f2c7ca")
axes = fig.subplots(1, 2)
fig.suptitle(("Combustion of " + str(molFuel) + " moles of fuel and " + str(molAir) + " moles of air:"))
lineColour = ""

fig.supxlabel("Time (ms)")
axes[0].plot(simTimes, temperatures, color="#bb7a05")
axes[0].set_ylabel("Temperature (K)")
axes[1].plot(simTimes, concentrations, color="#2ca4d7")
axes[1].set_ylabel("Concentration (mol/mol)")
plt.show()