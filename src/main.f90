program planetary
    use reading
    use functions
    implicit none

    integer :: n, nsteps, m, k, i
    real(8) :: dt
    real(8),allocatable :: mass(:), r(:,:), v(:,:), a(:,:)
    character(len=80),allocatable :: name(:)
    character(len=80) :: filename = "run/sun_jupiter.dat"

    call read_data(filename,n,nsteps,m,k,dt,mass,r,v,name)

    allocate(a(3,n))
    
    do i=1,n
        print *
        print *, trim(name(i))
        print *, "Mass (kg):", mass(i)
        print *, "Position (m):", r(:,i)
        print *, "Velocity (m/s):", v(:,i)
    end do

    print *
    print *, "Acceleration (m/s^2):" 

    call acceleration(mass,r,a)
    do i=1,n
        print *, trim(name(i)), a(:,i)
    end do

end program planetary

