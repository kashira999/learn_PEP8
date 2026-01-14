def validate_age(age):
    if age < 0 or age > 150:
        return "invalid"
    elif age < 18:
        return "minor"
    elif age <= 65:
        return "adult"
    else:
        return "senior"