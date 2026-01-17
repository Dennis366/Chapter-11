# Exercises 11-1 and 11-2
# City, Country and Population
def city_country(city, country, population=None):
    if population:
        return f"{city.title()}, {country.title()} – population {population}"
    else:
        return f"{city.title()}, {country.title()}"
