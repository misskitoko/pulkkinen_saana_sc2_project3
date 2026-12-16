Planetary motion simulator

Reading the input file and computing accelerations

Files:
    functions.f90       - module: contains a function to calculate the accelerations of the objects
    main.f90            - main program
    reading.f90         - module: reads input file


Compilation:  
gfortran src/functions.f90 src/reading.f90 src/main.f90 -o planetary

    


