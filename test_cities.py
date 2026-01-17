# Exercises 11-1 and 11-2
# City, Country and Population
from city_functions import city_country


def test_city_country():
    formatted_city = city_country("ulaanbaatar", "mongolia")
    assert formatted_city == "Ulaanbaatar, Mongolia"


def test_city_country_population():
    formatted_city = city_country(
        "ulaanbaatar", "mongolia", population=1500000
    )
    assert formatted_city == "Ulaanbaatar, Mongolia – population 1500000"