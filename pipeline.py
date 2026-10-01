# pipeline.py

from chains import (
    classify_chain,
    escalate_chain,
    draft_email_chain
)

from tools import (
    calculate_delay_compensation,
    calculate_damage_compensation,
    calculate_lost_compensation
)


# ---------------------------------------------------------
# Threshold configuration
# ---------------------------------------------------------

# Replace these with the exact values from your assignment.

STANDARD_ESCALATION_THRESHOLD = 200.0
PREMIUM_ESCALATION_THRESHOLD = 100.0


def get_escalation_threshold(customer_tier: str) -> float:
    """
    Premium customers have a lower escalation threshold.
    """

    if customer_tier.lower() == "premium":
        return PREMIUM_ESCALATION_THRESHOLD

    return STANDARD_ESCALATION_THRESHOLD


def process_exception(
    report: str,
    shipment_value: float,
    customer_tier: str,
    delay_days: int = 0,
    damage_percentage: float = 0
) -> dict:

    steps = []

    # -----------------------------------------------------
    # STEP 1: Classification
    # -----------------------------------------------------

    classification = classify_chain.invoke({
        "report": report,
        "shipment_value": shipment_value
    })

    category = classification.category
    confidence = classification.confidence

    steps.append(
        f"Classified report as: {category}"
    )

    # -----------------------------------------------------
    # STEP 2: Compensation
    # -----------------------------------------------------

    if category == "delayed":

        compensation = calculate_delay_compensation(
            shipment_value,
            delay_days
        )

        steps.append(
            "Applied delay compensation policy"
        )

    elif category == "damaged":

        compensation = calculate_damage_compensation(
            shipment_value,
            damage_percentage
        )

        steps.append(
            "Applied damage compensation policy"
        )

    elif category == "lost":

        compensation = calculate_lost_compensation(
            shipment_value
        )

        steps.append(
            "Applied lost-shipment compensation policy"
        )

    else:

        compensation = {
            "amount": 0.0,
            "reason": "Exception could not be classified."
        }

        steps.append(
            "No compensation policy applied because category is unknown"
        )

    amount = compensation["amount"]

    # -----------------------------------------------------
    # STEP 3: Escalation decision
    # -----------------------------------------------------

    threshold = get_escalation_threshold(
        customer_tier
    )

    # UNKNOWN MUST ALWAYS ESCALATE.
    if category == "unknown":

        should_escalate = True

        escalation_reason = (
            "Exception could not be reliably classified."
        )

    elif amount > threshold:

        should_escalate = True

        escalation_reason = (
            f"Compensation ${amount:.2f} exceeds "
            f"the ${threshold:.2f} threshold for "
            f"{customer_tier} customers."
        )

    else:

        should_escalate = False

        escalation_reason = (
            f"Compensation ${amount:.2f} is within "
            f"the ${threshold:.2f} threshold."
        )

    steps.append(
        f"Escalation threshold: ${threshold:.2f}"
    )

    steps.append(
        f"Escalation decision: "
        f"{'YES' if should_escalate else 'NO'}"
    )

    # -----------------------------------------------------
    # STEP 4: Draft appropriate message
    # -----------------------------------------------------

    if should_escalate:

        message = escalate_chain.invoke({
            "customer_tier": customer_tier,
            "category": category,
            "shipment_value": shipment_value,
            "compensation_amount": amount,
            "compensation_reason": compensation["reason"],
            "report": report,
            "escalation_reason": escalation_reason
        })

        action = "escalated"

        steps.append(
            "Generated internal manager escalation note"
        )

    else:

        message = draft_email_chain.invoke({
            "customer_tier": customer_tier,
            "category": category,
            "shipment_value": shipment_value,
            "compensation_amount": amount,
            "compensation_reason": compensation["reason"],
            "report": report
        })

        action = "auto_resolved"

        steps.append(
            "Generated customer-facing email"
        )

    # -----------------------------------------------------
    # STEP 5: Return structured result
    # -----------------------------------------------------

    return {
        "category": category,
        "confidence": confidence,

        "shipment_value": shipment_value,

        "customer_tier": customer_tier,

        "compensation": compensation,

        "escalated": should_escalate,

        "action": action,

        "threshold": threshold,

        "escalation_reason": escalation_reason,

        "message": message,

        "steps": steps
    }