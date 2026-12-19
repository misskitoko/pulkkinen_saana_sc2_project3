Input files:
    sun_jupiter.dat     - input file, data for the Sun and Jupiter
    sun_earth.dat       - input file, data for the Sun and Earth
    planets.dat         - input file, data for all the planets
    
    Comment lines are skipped in the program

Output file:
    output.dat          - The results of the program run, planet positions 
                          (components x, y and z) in different moment of time

visualization:
    Plots and animations of the results on each scenario using Python and matplotlib
    period.py is used to calculate the orbital periods for the planets

After compiling the program with (compiling guide in src/README)
gfortran src/functions.f90 src/reading.f90 src/main.f90 -o planetary

Execution:
./planetary
Results are saved into run/output.dat

Task 1: 
python run/visualization/period.py run/sun_jupiter.dat
python run/visualization/plot_sun_jupiter.py
python run/visualization/animate_sun_jupiter.py

Task 2:
python run/visualization/period.py run/sun_earth.dat
python run/visualization/period.py run/earth_moon.dat
python run/visualization/plot_sun_earth.py
python run/visualization/plot_earth_moon.py

Task 3:
python run/visualization/period.py run/planets.dat
python run/visualization/plot_planets.py
python run/visualization/animate_planets.py

https://github.com/misskitoko/pulkkinen_saana_sc2_project3 