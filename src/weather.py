
def parse_line(values):
    if not values.strip():
        return None
    try:
        keys = ['day', 'max', 'min']
        res =values.split()
        first_three_values = res[:3]
        res_int = [int(x) for x in first_three_values ]
        key_value_dict = zip(keys, res_int)
        return dict(key_value_dict)
    except ValueError:
        return None

def subtract_temperatures(data):
    return data['max'] - data['min']

def find_day_with_smallest_spread(data):

    parsed_data = [parse_line(line) for line in data]
    parsed_data = [x for x in parsed_data if x is not None]
    return min(parsed_data, key=subtract_temperatures)

def find_smallest_spread_from_file(filepath):
    with open(filepath) as f:
        lines = f.readlines()
    return find_day_with_smallest_spread(lines)

def get_weather_for_day(day, filepath):
    parsed_data = [parse_line(line) for line in open(filepath)]
    parsed_data = [x for x in parsed_data if x is not None]
    for record in parsed_data:
        if record['day'] == day:
            return record
    return None

