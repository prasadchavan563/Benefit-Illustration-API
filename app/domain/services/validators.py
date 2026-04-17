from app.domain.services.age_calculator import calculate_acb

class ValidationError(Exception):
    pass


def validate_policy(data):
    errors = []

    age = calculate_acb(data.dob)

    # Rule 1: Min/Max
    if not (5 <= data.ppt <= 10):
        errors.append("PPT must be between 5 and 10")

    if not (10 <= data.pt <= 20):
        errors.append("PT must be between 10 and 20")

    if not (10000 <= data.modal_premium <= 50000):
        errors.append("Premium must be between 10000 and 50000")

    # Rule 2
    if data.pt <= data.ppt:
        errors.append("PT must be greater than PPT")

    # Rule 3
    if data.premium_frequency not in ["Yearly", "Half-Yearly", "Monthly"]:
        errors.append("Invalid premium frequency")

    # Rule 4 (Corrected)
    min_sum_assured = max(10 * data.modal_premium, 500000)
    if data.sum_assured < min_sum_assured:
        errors.append(f"Minimum sum assured required is {min_sum_assured}")

    # Rule 5
    if not (23 <= age <= 56):
        errors.append("Age must be between 23 and 56")

    if errors:
        raise ValidationError(errors)

    return True