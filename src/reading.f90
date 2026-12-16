module reading
    implicit none
contains

    ! Read input file
    subroutine read_data(filename,n,nsteps,m,k,dt,mass,r,v,name)
        character(len=*),intent(in) :: filename
        integer,intent(out) :: n, nsteps, m, k
        real(8),intent(out) :: dt
        real(8),allocatable,intent(out) :: mass(:), r(:,:), v(:,:)
        character(len=80),allocatable,intent(out) :: name(:)
        integer :: i, ios
 
        open(unit=1,file=filename,iostat=ios,status="old")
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
        end do

        close(1)

     end subroutine read_data

end module reading