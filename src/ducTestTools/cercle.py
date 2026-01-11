from numbers import Real
import numpy as np
from ._validators import validate_positive

@validate_positive("rayon")
def area_circle(rayon:Real)-> float:
    """
    Calcul de l'aire d'un cercle à partir du rayon
    
    :param rayon: Rayon du cercle
    :type rayon: Real
    :return: Aire
    :rtype: float
    """

    return (np.pi*rayon**2)

@validate_positive("rayon", "angle")
def area_circle_part(rayon:Real, angle:Real)->float:
    """
    Calcul de l'aire d'une portion de cercle
    
    :param rayon: Rayon du cercle
    :type rayon: Real
    :param angle: Angle en degrès
    :type angle: Real
    :return: Aire
    :rtype: float
    """

    return (angle*np.pi/360.*rayon**2)

