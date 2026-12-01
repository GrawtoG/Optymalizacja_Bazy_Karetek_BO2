"""
Typy danych dla programu
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Intervention:
    """Pojedyńcza interwencja"""

    step: int  # w którym kroku symulacji nastepuje ta interwencja
    duration: int  # czas trwania interwencji


@dataclass(frozen=True)
class Region:
    """Pojedyńczy region, kazdy jest kwadratowy i przybliża kształt miasta"""

    center: tuple[float, float]  # środek regiony (kwadratu)
    travel_times: tuple[float, ...]  # czas dojazdu z tego rejonu do każdego innego
    interventions: tuple[Intervention, ...]  # lista interwencji dla tego rejonu


@dataclass(frozen=True)
class PotentialBase:
    """Miejsce w którym moga znajdować się bazy"""

    region: int  # indeks rejonu w mieście
    max_no_ambulances: int  # maksymalna liczba karetek w danym mieście
