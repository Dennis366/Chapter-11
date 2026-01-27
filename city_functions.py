## Exercises 11-1 and 11-2    
def city_country(city, country, population=None):
    if population is not None:
        return f"{city.title()}, {country.title()} – population {population}"
    return f"{city.title()}, {country.title()}"

