program planetary
    implicit none

    integer :: n, nsteps, m, k, i, ios
    real(8) :: dt
    real(8),allocatable :: mass(:), r(:,:), v(:,:)
    character(len=80),allocatable :: name(:)


    open(unit=1,file="run/sun_jupiter.dat",iostat=ios,status="old")
    if (ios/=0) then
        print *, "*** Error in opening file"
        stop
    end if

    read(1,*)
    read(1,*) n
    allocate(name(n))
    allocate(mass(n))
    allocate(r(3,n))
    allocate(v(3,n))
    read(1,*)
    read(1,*) dt, nsteps, m, k
    read(1,*)
    do i=1,n
        read(1,*) name(i), mass(i), r(:,i), v(:,i)
        print *, trim(name(i)), mass(i), r(:,i), v(:,i)
    end do

    close(1)

end program planetary

