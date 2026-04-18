from src.weather import parse_line, subtract_temperatures, find_day_with_smallest_spread, find_smallest_spread_from_file, get_weather_for_day

def test_parse_line_returns_day_max_min():
    line = "   1  88    59    74          53.8"
    result = parse_line(line)

    assert result == {'day': 1, 'max': 88, 'min': 59}

def test_parse_line_returns_none_for_header():
    line = "  Dy MxT   MnT   AvT   HDDay  AvDP 1HrP TPcpn WxType PDir AvSp Dir MxS SkyC MxR MnR AvSLP"
    result = parse_line(line)

    assert result is None

def test_parse_line_returns_none_for_monthly_average():
    line = "  mo  82.9  60.5  71.7    16  58.8       0.00              6.9          5.3"
    result = parse_line(line)

    assert result is None

def test_parse_line_returns_none_for_empty_line():
    line = "\n"
    result = parse_line(line)

    assert result is None

def test_subtract_temperatures():
    line = {'day': 1, 'max': 88, 'min': 59}
    result = subtract_temperatures(line)

    assert result == 29


def test_find_day_with_smallest_spread():
    lines = [
        "   1  88    59    74          53.8",
        "   2  79    63    71          46.5",
        "   3  77    55    66          39.6",
        "   4  77    59    68          51.1",
    ]
    result = find_day_with_smallest_spread(lines)

    assert result == {'day': 2, 'max': 79, 'min': 63}

def test_find_day_with_smallest_spread_with_header_and_footer():
    lines = [
        "  Dy MxT   MnT   AvT   HDDay",
        "   1  88    59    74          53.8",
        "   2  79    63    71          46.5",
        "  mo  82.9  60.5  71.7    16  58.8",
    ]
    result = find_day_with_smallest_spread(lines)

    assert result == {'day': 2, 'max': 79, 'min': 63}

def test_weather_from_file():
    result = find_smallest_spread_from_file("src/weather.dat")
    assert result['day'] == 14


def test_weather_for_file():

    result = get_weather_for_day(1, 'src/weather.dat')
    assert result == {'day': 1, 'max': 88, 'min': 59}


