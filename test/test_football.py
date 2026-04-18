from src.football import (parse_line, subtract_scores,
                          find_team_with_smallest_score_difference,
                          find_smallest_score_difference_from_file,
                          get_scores_for_team)

def test_parse_line_returns_team_for_against():
    line = "    1. Arsenal         38    26   9   3    79  -  36    87"
    result = parse_line(line)

    assert result == {'team': 'Arsenal', 'for': 79, 'against': 36}

def test_parse_line_returns_none_for_header():
    line = "    Team            P     W    L   D    F      A     Pts"
    result = parse_line(line)

    assert result is None

def test_parse_line_returns_none_with_slashes():
    line = " -------------------------------------------------------"
    result = parse_line(line)

    assert result is None

def test_parse_line_returns_none_for_empty_line():
    line = "\n"
    result = parse_line(line)

    assert result is None

def test_subtract_scores():
    line = {'team': 'Arsenal', 'for': 79, 'against': 36}
    result = subtract_scores(line)

    assert result == 43


def test_find_team_with_smallest_score_difference():
    lines = [
        " 1. Arsenal         38    26   9   3    79  -  36    87",
        " 2. Liverpool       38    24   8   6    67  -  30    80",
        " 3. Manchester_U    38    24   5   9    87  -  45    77",
        " 4. Newcastle       38    21   8   9    74  -  52    71",
    ]
    result = find_team_with_smallest_score_difference(lines)

    assert result == {'team': 'Newcastle', 'for': 74, 'against': 52}

def test_find_team_with_smallest_score_difference_with_header_and_slashes():
    lines = [
        "    Team            P     W    L   D    F      A     Pts",
        " 1. Arsenal         38    26   9   3    79  -  36    87",
        " 2. Liverpool       38    24   8   6    67  -  30    80",
        " 3. Manchester_U    38    24   5   9    87  -  45    77",
        " 4. Newcastle       38    21   8   9    74  -  52    71",
        " -------------------------------------------------------",
    ]
    result = find_team_with_smallest_score_difference(lines)

    assert result == {'team': 'Newcastle', 'for': 74, 'against': 52}

def test_football_from_file():
    result = find_smallest_score_difference_from_file("src/football.dat")
    assert result['team'] == 'Aston_Villa'


def test_get_scores_for_team():

    result = get_scores_for_team("Newcastle", 'src/football.dat')
    assert result ==  {'team': 'Newcastle', 'for': 74, 'against': 52}