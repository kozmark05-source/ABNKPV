import datetime


def km_calculate_calories(amount, intensity, unit):
    base_per_minute = 4
    base_per_rep = 0.5
    factors = {
        "alacsony": 0.8,
        "közepes": 1.0,
        "magas": 1.3,
    }
    factor = factors.get(intensity, 1.0)
    if unit == "perc":
        calories = amount * base_per_minute * factor
    else:
        calories = amount * base_per_rep * factor
    return int(calories)


def km_current_time_text():
    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M")


def km_default_exercises():
    return ["Futás", "Guggolás", "Fekvőtámasz", "Plank", "Ugrókötelezés"]


def km_append_workout_line(filename, line):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(line + "\n")
