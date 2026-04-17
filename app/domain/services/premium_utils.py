def get_annual_premium(modal_premium, frequency):
    if frequency == "Yearly":
        return modal_premium
    elif frequency == "Half-Yearly":
        return modal_premium * 2
    elif frequency == "Monthly":
        return modal_premium * 12
    else:
        raise ValueError("Invalid premium frequency")