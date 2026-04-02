def city_function(city,country,population = None):
    city = city.capitalize()
    country = country.capitalize()
    if population == None:
     city_and_country = f"{city}, {country}"
     return city_and_country
    else:
       city_and_country_population = f"{city}, {country} - population {population}"
       return city_and_country_population


def city_population_function(city,country,population):
    city = city.capitalize()
    country = country.capitalize()
    city_and_country_population = f"{city}, {country} - population {population}"
    return city_and_country_population