from collections.abc import Callable

from city.city_types import Region


def get_travel_time_function(city: tuple[Region, ...]) -> Callable[[int, int], float]:
    """ogólnie to jest szybsze @partial
    chodzi o to że to zwróci wam funkcje co wam pozwala po prostu sprawdzać dla danego regionu w parametrze czasy po 2 indeksach
    """

    def travel_time(src: int, dst: int) -> float:
        return city[src - 1].travel_times[dst - 1]

    return travel_time


def read_all_interventions(regions: tuple[Region, ...]) -> list[list[tuple[int, int]]]:
    """No tam daliśmy w że sobie region to przetrzeymuje ale ogólnie lepiej zrobić to że jest jedna lista z której do czytamy zamiast w kazdym kroku skakać po wsyztkich kwadratach xd"""
    last_step = max(it.step for region in regions for it in region.interventions)
    table = [[] for _ in range(last_step + 1)]
    for i, region in enumerate(regions, start=1):
        for it in region.interventions:
            table[it.step].append((i, it.duration))
    return table
