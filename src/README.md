Planetary motion simulator

The program simulates motion of the objects in each others gravitational field

Folder src contains
Files:
    functions.f90    - module: contains a function to calculate the accelerations of the objects  and the verlet step fuctions for x,v and a

    main.f90         - main program, calls the modules, saves the results and prints all the importatns values in the beginning, middle and end  of the simulation

    reading.f90      - module: reads input data into parameters and arrays, skipping the comment lines

n      = number of bodies
nsteps = number of time steps
m      = screen print interval (steps)
k      = save interval (steps)
i      = loop index over bodies
ios    = status of file opening
step   = current time step
iter   = number of time moments written to the output file
dt     = time step (s)
mass   = masses (kg)
r,v,a  = positions, velocities and accelerations
name   = names of the objects


Before compiling the program, define the filename (line 10, main.f90) into desired input file

To compile the program, modules has to be compiled before the main program
Compilation:  
gfortran src/functions.f90 src/reading.f90 src/main.f90 -o planetary

Execution:
./planetary

Results are saved into run/output.dat

https://github.com/misskitoko/pulkkinen_saana_sc2_project3


