def hiring_velocity(current, previous):
    if previous == 0:
        return 1.0 if current > 0 else 0.0
    return round((current - previous) / previous, 2)
