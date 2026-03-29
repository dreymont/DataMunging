from src.shared import (
    parse_line_weather, parse_line_football,
    subtract_temperatures, subtract_scores,
    find_smallest_difference_from_file,
)

def test_parse_weather_line():
    line = "   1  88    59    74          53.8"
    result = parse_line_weather(line)
    assert result == {'day': 1, 'max': 88, 'min': 59}

def test_parse_weather_line_returns_none_for_header():
    line = "  Dy MxT   MnT   AvT   HDDay  AvDP 1HrP TPcpn WxType PDir AvSp Dir MxS SkyC MxR MnR AvSLP"
    result = parse_line_weather(line)
    assert result is None

def test_parse_weather_line_returns_none_for_monthly_average():
    line = "  mo  82.9  60.5  71.7    16  58.8       0.00              6.9          5.3"
    result = parse_line_weather(line)
    assert result is None

def test_parse_weather_line_returns_none_for_empty_line():
    line = "\n"
    result = parse_line_weather(line)
    assert result is None

# --- Football parsing ---

def test_parse_football_line():
    line = "    1. Arsenal         38    26   9   3    79  -  36    87"
    result = parse_line_football(line)
    assert result == {'team': 'Arsenal', 'for': 79, 'against': 36}

def test_parse_football_line_returns_none_for_header():
    line = "    Team            P     W    L   D    F      A     Pts"
    result = parse_line_football(line)
    assert result is None

def test_parse_football_line_returns_none_for_slashes():
    line = " -------------------------------------------------------"
    result = parse_line_football(line)
    assert result is None

def test_parse_football_line_returns_none_for_empty_line():
    line = "\n"
    result = parse_line_football(line)
    assert result is None


def test_subtract_temperatures():
    record = {'day': 1, 'max': 88, 'min': 59}
    assert subtract_temperatures(record) == 29

def test_subtract_scores():
    record = {'team': 'Arsenal', 'for': 79, 'against': 36}
    assert subtract_scores(record) == 43


def test_weather_from_file():
    result = find_smallest_difference_from_file("src/weather.dat", parse_line_weather, subtract_temperatures)
    assert result['day'] == 14

def test_football_from_file():
    result = find_smallest_difference_from_file("src/football.dat", parse_line_football, subtract_scores)
    assert result['team'] == 'Aston_Villa'