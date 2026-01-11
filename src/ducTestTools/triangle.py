from numbers import Real
import numpy as np
from ._validators import validate_positive

@validate_positive("cote_a","cote_b","cote_c")
def area_triangle(cote_a:Real,cote_b:Real,cote_c:Real)-> float:
    """
    Calcul de l'aire d'un triangle à partir de la formule de Heron
    
    :param cote_a: 1er coté du triangle
    :type cote_a: Real
    :param cote_b: 2nd coté du triangle
    :type cote_b: Real
    :param cote_c: 3ème coté du triangle
    :type cote_c: Real
    :return: Aire
    :rtype: float
    """

    ac = cote_a**2
    bc = cote_b**2
    cc = cote_c**2
    val = 4*ac*bc - (ac+bc-cc)**2
    aire = 0.25 * np.sqrt(val)

    return aire

