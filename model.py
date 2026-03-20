def calculate_premium(city, weather):
    base = 100

    if weather == "rain":
        base += 20
    elif weather == "heat":
        base += 15
    elif weather == "pollution":
        base += 25

    return base


def check_risk(weather):
    risky_conditions = ["rain", "flood", "storm"]
    return weather in risky_conditions