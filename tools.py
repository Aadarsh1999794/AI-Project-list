# tools.py


def calculate_delay_compensation(
    shipment_value: float,
    delay_days: int
) -> dict:
    """
    Calculate compensation for a delayed shipment.

    Replace these example rules with the exact Northwind
    compensation policy from your assignment.
    """

    if delay_days <= 0:
        amount = 0
    elif delay_days <= 2:
        amount = 25
    elif delay_days <= 5:
        amount = 50
    else:
        amount = 100

    return {
        "amount": float(amount),
        "reason": f"Shipment delayed by {delay_days} day(s)."
    }


def calculate_damage_compensation(
    shipment_value: float,
    damage_percentage: float
) -> dict:
    """
    Calculate compensation for damaged goods.

    Example policy:
    compensation = percentage of shipment value.

    Replace with the actual assignment policy.
    """

    damage_percentage = max(0, min(damage_percentage, 100))

    amount = shipment_value * (damage_percentage / 100)

    return {
        "amount": round(amount, 2),
        "reason": (
            f"Damaged shipment with "
            f"{damage_percentage:.0f}% damage."
        )
    }


def calculate_lost_compensation(
    shipment_value: float
) -> dict:
    """
    Calculate compensation for a lost shipment.

    Example policy:
    compensate the shipment value up to a maximum.

    Replace with the actual assignment policy.
    """

    maximum_compensation = 1000

    amount = min(shipment_value, maximum_compensation)

    return {
        "amount": round(amount, 2),
        "reason": "Shipment was lost in transit."
    }