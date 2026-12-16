module functions
    implicit none
    real(8),parameter :: G = 6.67259e-11_8            !Nm2/kg2
contains

    ! Calculating acceleration of the objects
    subroutine acceleration(mass,r,a)
        real(8),intent(in) :: mass(:), r(:,:)
        real(8),intent(out) :: a(:,:)
        integer :: i, j, n
        real(8) :: dr(3), s

        n = size(mass)

        do i = 1,n
            a(:,i) = 0
            do j = 1,n
                if (i == j) cycle
                dr = r(:,j)-r(:,i)
                s = norm2(dr)
                a(:,i) = a(:,i)+G*mass(j)*dr/(s**3)
            end do
        end do

    end subroutine acceleration

end module functions