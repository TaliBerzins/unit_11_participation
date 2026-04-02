import pytest

from city_country_functions import city_function

def test_city_function():
  assert city_function('dubai', 'uae') == 'Dubai, Uae'