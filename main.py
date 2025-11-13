#### Fonctions secondaires
# imports
"""Module pour calculer et afficher la suite de Syracuse.

Ce module fournit quelques utilitaires pour générer la suite de Syracuse,
calculer des métriques simples et afficher la suite avec Plotly.
"""

from typing import List

from plotly.graph_objects import Figure, Scatter


def syr_plot(lsyr: List[int]) -> None:
    """Affiche la suite de Syracuse à l'aide de Plotly.

    Args:
        lsyr: la suite de Syracuse à tracer.
    """
    title = f"Syracuse (n = {lsyr[0]})"
    fig = Figure(
        {
            "layout": {
                "title": {"text": title},
                "xaxis": {"title": {"text": "x"}},
                "yaxis": {"title": {"text": "y"}},
            }
        }
    )
    x = list(range(len(lsyr)))
    trace = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color="blue")
    fig.add_trace(trace)
    fig.show()

def syracuse_l(n: int) -> List[int]:
    """Retourne la suite de Syracuse de source ``n``.

    Args:
        n: la valeur de départ (entier positif).

    Returns:
        Liste des termes de la suite jusqu'à 1 inclus.
    """
    sequence: List[int] = [n]
    while n > 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = n * 3 + 1
        sequence.append(n)
    return sequence


def temps_de_vol(sequence: List[int]) -> int:
    """Retourne le temps de vol (nombre d'itérations jusqu'à 1).

    Args:
        sequence: la suite de Syracuse.

    Returns:
        Le nombre d'étapes pour atteindre 1.
    """
    return max(len(sequence) - 1, 0)


def temps_de_vol_en_altitude(sequence: List[int]) -> int:
    """Retourne l'indice du premier terme strictement inférieur au départ.

    Défini ici comme le premier indice i tel que sequence[i] < sequence[0].
    Si ce cas n'arrive pas, on retourne le temps total de vol.
    """
    if not sequence:
        return 0
    start = sequence[0]
    for i, value in enumerate(sequence):
        if value < start:
            return i
    return max(len(sequence) - 1, 0)


def altitude_maximale(sequence: List[int]) -> int:
    """Retourne l'altitude maximale atteinte dans la suite.

    Args:
        sequence: la suite de Syracuse.

    Returns:
        La valeur maximale (0 si la suite est vide).
    """
    if not sequence:
        return 0
    return max(sequence)


def main() -> None:
    """Exemple d'utilisation des fonctions du module."""
    lsyr = syracuse_l(15)
    syr_plot(lsyr)
    print(temps_de_vol(lsyr))
    print(temps_de_vol_en_altitude(lsyr))
    print(altitude_maximale(lsyr))


if __name__ == "__main__":
    main()
