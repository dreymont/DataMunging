def parse_line_football(values):
    if not values.strip():
        return None
    try:
        parts = values.split()
        return {
            'team': parts[1],
            'for': int(parts[6]),
            'against': int(parts[8]),
        }
    except (ValueError, IndexError):
        return None

def parse_line_weather(values):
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

def subtract_scores(data):
    return abs(data['for'] - data['against'])

def subtract_temperatures(data):
    return data['max'] - data['min']

def find_smallest_difference_from_file(filepath, parse_fn, diff_fn):
    with open(filepath) as f:
        lines = f.readlines()
    parsed_data = [parse_fn(line) for line in lines]
    parsed_data = [x for x in parsed_data if x is not None]
    return min(parsed_data, key=diff_fn)