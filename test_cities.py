## Exercises 11-1 and 11-2
from city_functions import city_country


def test_city_country():
    assert city_country("ulaanbaatar", "mongolia") == "Ulaanbaatar, Mongolia"


def test_city_country_population():
    assert city_country(
        "ulaanbaatar", "mongolia", population=1500000
    ) == "Ulaanbaatar, Mongolia – population 1500000"
