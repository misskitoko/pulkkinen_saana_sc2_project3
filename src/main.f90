program planetary
    use reading     ! module for reading the input file
    use functions   ! module for acceleration and the Verlet step
    implicit none

    integer :: n, nsteps, m, k, i, ios, step, iter
    real(8) :: dt
    real(8),allocatable :: mass(:), r(:,:), v(:,:), a(:,:)
    character(len=80),allocatable :: name(:)
    character(len=80) :: filename = "run/earth_moon.dat"   !Define filename 


    call read_data(filename,n,nsteps,m,k,dt,mass,r,v,name)

    allocate(a(3,n))
    
    ! Printing the initial data of each object
    do i=1,n
        print *
        print *, trim(name(i))
        print *, "Mass (kg):", mass(i)
        print *, "Position (m):", r(:,i)
        print *, "Velocity (m/s):", v(:,i)
    end do


    print *
    print *, "Acceleration (m/s^2):" 

    ! initial accelerations for the first Verlet step
    call acceleration(mass,r,a)
    do i=1,n
        print *, trim(name(i)), a(:,i)
    end do
 

    print *

    ! Opening the output file
    open(unit=10,file="run/output.dat",iostat=ios,status="replace")
    if (ios/=0) then
            print *, "*** Error in opening file output.dat"
            stop
    end if

    ! Beginning of the simulation
    iter = 0
    write(10,*) 0.0_8, r
    iter = iter+1
    print *, "The number of objects:", n
    print *, "Time (s):", "0.0"
    print *, "Number of steps from the beginning of the simulation:", "0"
    print *, "Iteration steps written to file:", iter
    print *, "Positions of the objects:"
    do i = 1,n
        print *, trim(name(i)), r(:,i)
    end do

    print *

    ! Main loop: one Verlet step per round
    do step = 1,nsteps  
        call verlet_step(mass,dt,r,v,a)

        ! Saving the positions every k steps
        if (mod(step,k) == 0) then
            write(10,*) step*dt, r
            iter = iter+1
        end if

        ! Simulation info every m steps
        if (mod(step,m) == 0) then
            print *
            print *, "The number of objects:", n
            print *
            print *, "Time (s):", step*dt
            print *
            print *, "Number of steps from the beginning of the simulation:", step
            print *
            print *, "Iteration steps written to file:", iter
            print *
            print *, "Positions of the objects:"
            do i = 1,n
                print *, trim(name(i)), r(:,i)
            end do
        end if
    end do
   
    print *

    ! End of the simulation, saved and printed
    if (mod(nsteps,k) /= 0) then
        write(10,*) nsteps*dt, r
        iter = iter+1
    end if

    if (mod(nsteps,m) /= 0) then
        print *
        print *, "The number of objects:", n
        print *
        print *, "Time (s):", nsteps*dt 
        print *
        print *, "Number of steps from the beginning of the simulation:", nsteps
        print *
        print *, "Iteration steps written to file:", iter
        print *
        print *, "Positions of the objects:"
        do i = 1,n
            print *, trim(name(i)), r(:,i)
        end do
    end if
    
    close(10)   ! Closing the output file

end program planetary

