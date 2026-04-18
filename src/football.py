
def parse_line(values):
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

def subtract_scores(data):
    return abs(data['for'] - data['against'])

def find_team_with_smallest_score_difference(data):

    parsed_data = [parse_line(line) for line in data]
    parsed_data = [x for x in parsed_data if x is not None]
    return min(parsed_data, key=subtract_scores)

def find_smallest_score_difference_from_file(filepath):
    with open(filepath) as f:
        lines = f.readlines()
    return find_team_with_smallest_score_difference(lines)

def get_scores_for_team(team, filepath):
    parsed_data = [parse_line(line) for line in open(filepath)]
    parsed_data = [x for x in parsed_data if x is not None]
    for record in parsed_data:
        if record['team'] == team:
            return record
    return None