"""Primitives geometriques pour le comptage au passage d'une ligne.

Ces fonctions sont volontairement independantes de toute bibliotheque de
vision : elles ne manipulent que des points (x, y) et sont donc facilement
testables unitairement.
"""
from __future__ import annotations

from typing import Sequence

Point = Sequence[float]


def side_of_line(a: Point, b: Point, p: Point) -> float:
    """Retourne le produit vectoriel indiquant de quel cote de la ligne (AB)
    se trouve le point P.

    Le signe du resultat donne le cote :
      - > 0 : P est d'un cote de la ligne,
      - < 0 : P est de l'autre cote,
      - = 0 : P est exactement sur la ligne.
    """
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def has_crossed(a: Point, b: Point, p_prev: Point, p_curr: Point) -> int:
    """Indique si le deplacement de ``p_prev`` vers ``p_curr`` franchit la
    ligne (AB).

    Retourne :
      -  0 : pas de franchissement,
      - +1 : franchissement dans un sens,
      - -1 : franchissement dans l'autre sens.
    """
    s_prev = side_of_line(a, b, p_prev)
    s_curr = side_of_line(a, b, p_curr)
    # Un point exactement sur la ligne est ignore pour eviter les doubles comptes.
    if s_prev == 0 or s_curr == 0:
        return 0
    # Pas de changement de cote => pas de franchissement.
    if (s_prev > 0) == (s_curr > 0):
        return 0
    return 1 if s_prev < 0 else -1


def centered_line(orientation: str, width: int, height: int):
    """Retourne les deux extremites d'une ligne de comptage centree.

    - ``"vertical"``   : ligne verticale au milieu (passage horizontal, EDP se
      deplacant de gauche a droite) ;
    - ``"horizontal"`` : ligne horizontale au milieu (passage vertical, EDP se
      deplacant de haut en bas).
    """
    if orientation == "vertical":
        x = width // 2
        return (x, 0), (x, height)
    if orientation == "horizontal":
        y = height // 2
        return (0, y), (width, y)
    raise ValueError(f"Orientation inconnue : {orientation!r}")
