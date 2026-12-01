import math
from copy import deepcopy

from city.city_helpers import get_travel_time_function, read_all_interventions
from city.city_types import *
from example_city1_CZACIK import EXAMPLE_CITY1

BUDGET: int = 100_000_000_000  # budżet
AMBULANCE_COST = 10000  # koszt pojedyńćzej karetki
BASE_COST = 1000000  # koszt pojedyńczej bazy
TIME_STEP: int = 5  # 15 # ile minut reprezentuje krok symulacji


POTENTIAL_BASES = (
    PotentialBase(region=1, max_no_ambulances=5),
    PotentialBase(region=5, max_no_ambulances=5),
    PotentialBase(region=8, max_no_ambulances=5),
    PotentialBase(region=11, max_no_ambulances=2),
    PotentialBase(region=14, max_no_ambulances=5),
    PotentialBase(region=16, max_no_ambulances=5),
    PotentialBase(region=23, max_no_ambulances=5),
    PotentialBase(region=25, max_no_ambulances=5),
    PotentialBase(region=29, max_no_ambulances=5),
    PotentialBase(region=32, max_no_ambulances=5),
)

CITY = deepcopy(EXAMPLE_CITY1)

STEP_TABLE = read_all_interventions(CITY)

travel_time_func = get_travel_time_function(CITY)

NUM_OF_INTERVENTIONS = len(STEP_TABLE)


def funckja_celu(x: tuple[int, ...]) -> float:
    base = []  # rejon bazy każdej karetki
    free_at = []  # od którego kroku karetka jest wolna
    for n, count in enumerate(x):
        for _ in range(count):
            base.append(POTENTIAL_BASES[n].region)
            free_at.append(0.0)
    if not base:
        return math.inf

    total_wait = 0.0
    for step, calls in enumerate(STEP_TABLE):
        for i, duration in calls:
            # najbliższa DOSTĘPNA karetka
            chosen, wait = None, math.inf
            for k in range(len(base)):
                if free_at[k] <= step and travel_time_func(base[k], i) < wait:
                    chosen, wait = k, travel_time_func(base[k], i)
            # brak dostępnych: ta, która dotrze najszybciej (czekanie + dojazd)
            if chosen is None:
                for k in range(len(base)):
                    w = (free_at[k] - step) + travel_time_func(base[k], i)
                    if w < wait:
                        chosen, wait = k, w
            # blokujemy karetkę na dojazd + interwencję
            start = max(step, free_at[chosen])
            free_at[chosen] = start + travel_time_func(base[chosen], i) + duration
            total_wait += wait

    return total_wait / NUM_OF_INTERVENTIONS


if __name__ == "__main__":
    x = (3, 0, 3, 0, 0, 3, 0, 0, 0, 3)  # rozwiazanie x0
    F = funckja_celu(x)
    print(
        f"Liczba interwencji: {NUM_OF_INTERVENTIONS}, liczba kroków: {len(STEP_TABLE)}"
    )
    print(f"x = {x}  ->  F(x) = {F:.3f} kroków = {F * TIME_STEP:.2f} min")
