import pytest
import pathlib



from city_country_functions import *
#First test for 11-1
def test_city_function():
  assert city_function('dubai', 'uae',) == 'Dubai, Uae'

#Tests for 11-2

def test_city_population_optional_function():
  assert city_function('dubai', 'uae',500000) == 'Dubai, Uae - population 500000'

def test_city_population_function():
  assert city_population_function('dubai', 'uae',500000) == 'Dubai, Uae - population 500000'