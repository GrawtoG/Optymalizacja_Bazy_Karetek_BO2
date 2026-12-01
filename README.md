# Optymalizacja_Bazy_Karetek_BO2

#### Projekt na BO2 optymalizacja położenia baz karetek

## Wstęp
[Model opisowy i matematyczny](docs/docs/Optymalizacja_rozmieszczenia_baz_karetek.pdf)

[Prezentacja tabu search](docs/Karpiak_Kiełbasa_Heczko_tabu_search-1.pdf)

## IMPLEMENTACJA

### Struktury wejściowe:
#### Parametry wejściowe:
```python
BUDGET: int = 100_000_000_000  # budżet
```
---
```python
AMBULANCE_COST:int = 10000  # koszt pojedyńćzej karetki
```
---
```python
BASE_COST:int = 1000000  # koszt pojedyńczej bazy
```
---
```python
TIME_STEP: int = 15 # ile minut reprezentuje krok symulacji
```
---
Potencjalne miejsca na bazy:
```python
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
```
---
##### Miasto jako siatka regionów:
```python
REGIONS = (
    Region(  # rejon 1
        center=(0.5, 0.5),
        travel_times=(1.2, 1.8, 2.4, 3, 3.6, 1.8, 2.4, 3, 3.6, 4.2, 4.8,
                      2.4, 3, 3.6, 4.2, 4.8, 5.4, 3, 3.6, 4.2, 5, 5.4,
                      6, 3.6, 4.2, 4.8, 5.4, 6, 6.6, 4.8, 5.4, 6, 6.6),
        interventions=(Intervention(89, 4), Intervention(103, 9),),
    ),
    Region(  # rejon 2
        center=(1.5, 0.5),
        travel_times=(1.8, 1.2, 1.8, 2.4, 3, 2.4, 1.8, 2.4, 3, 3.6, 4.2,
                      3, 2.4, 3, 3.6, 4.2, 4.8, 3.6, 3, 3.6, 4.4, 4.8,
                      5.4, 4.2, 3.6, 4.2, 4.8, 5.4, 6, 4.2, 4.8, 5.4, 6),
        interventions=(Intervention(99, 5), Intervention(211, 7),),
    ),
    Region(  # rejon 3
        center=(2.5, 0.5),
        travel_times=(2.4, 1.8, 1.2, 1.8, 2.4, 3, 2.4, 1.8, 2.4, 3, 3.6,
                      3.6, 3, 2.4, 3, 3.6, 4.2, 4.2, 3.6, 3.2, 3.8, 4.2,
                      4.8, 4.8, 4.2, 3.8, 4.4, 4.8, 5.4, 4.8, 4.4, 5, 5.4),
        interventions=(Intervention(35, 7), Intervention(103, 4),),
    ),
    Region(  # rejon 4
        center=(3.5, 0.5),
        travel_times=(3, 2.4, 1.8, 1.2, 1.8, 3.6, 3, 2.4, 1.8, 2.4, 3,
                      4.2, 3.6, 3, 2.4, 3, 3.6, 4.8, 4.2, 3.8, 3.2, 3.6,
                      4.2, 5.4, 4.8, 4.4, 3.8, 4.2, 4.8, 5.4, 5, 4.4, 4.8),
```


#### Struktury:
```python
@dataclass(frozen=True)
class Intervention:
    """Pojedyńcza interwencja"""

    step: int  # w którym kroku symulacji nastepuje ta interwencja
    duration: int  # czas trwania interwencji
```
```python
@dataclass(frozen=True)
class Region:
    """Pojedyńczy region, kazdy jest kwadratowy i przybliża kształt miasta"""

    center: tuple[float, float]  # środek regiony (kwadratu)
    travel_times: tuple[float, ...]  # czas dojazdu z tego rejonu do każdego innego
    interventions: tuple[Intervention, ...]  # lista interwencji dla tego rejonu
```
```python
@dataclass(frozen=True)
class PotentialBase:
    """Miejsce w którym moga znajdować się bazy"""

    region: int  # indeks rejonu w mieście
    max_no_ambulances: int  # maksymalna liczba karetek w danym mieście
```




### Funckja celu


### Generowanie miast:
### aktualnie:
Czat to wypocił przykład
### Idea:
Dla każdego rejonu generujemy szum czarno-biały 2 wymiarowy szum perlina wybieramy jakiś rejon i znajdujemy najaśniejszy i najciemniejszy kolor i jako najaśniejszy ustalamy że to jest minimalny czas dojazdu a najciemniejszy do najdalszy i sobie transformujemy te miasta na ten szum i na podastawie tego determinujemy czasy dojazdów z tego rejonu do wsyztskich innych.

#### Parametry:
*CROSS_TIME_MIN* - minimalny czas przejazdu do jakiegoś rejonu

*CROSS_TIME_MAX* - maksymalny czas przejazdu do jakiegoś rejonu

*PERLIN_LAYERS* - warstwy szumu perlina (taka będzie strukturka)
