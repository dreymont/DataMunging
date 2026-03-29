# DataMunging

A Python solution to the classic Data Munging coding kata, demonstrating refactoring and code reuse.

## Problem

This project solves two similar data parsing problems:

1. **Weather Data** - Find the day with the smallest temperature spread (difference between max and min temperature)
2. **Football Data** - Find the team with the smallest goal difference (goals for vs goals against)

## Project Structure

```
src/
├── weather.py    # Weather-specific solution
├── football.py   # Football-specific solution
├── shared.py     # Refactored generic solution for both problems
├── weather.dat   # Weather data file
└── football.dat  # Football league data file

test/
├── test_weather.py
├── test_football.py
└── test_shared.py
```

## Usage

```python
from src.weather import find_smallest_spread_from_file
from src.football import find_smallest_score_difference_from_file

# Find day with smallest temperature spread
day = find_smallest_spread_from_file('src/weather.dat')

# Find team with smallest goal difference
team = find_smallest_score_difference_from_file('src/football.dat')
```

## Running Tests

```bash
pytest
```