# triage_check.py

from pipeline import process_exception


def check(
    name,
    report,
    shipment_value,
    customer_tier,
    expected_action,
    delay_days=0,
    damage_percentage=0
):

    result = process_exception(
        report=report,
        shipment_value=shipment_value,
        customer_tier=customer_tier,
        delay_days=delay_days,
        damage_percentage=damage_percentage
    )

    actual_action = result["action"]

    passed = actual_action == expected_action

    status = "PASS" if passed else "FAIL"

    print(
        f"[{status}] {name}"
    )

    print(
        f"  Category: "
        f"{result['category']}"
    )

    print(
        f"  Compensation: "
        f"${result['compensation']['amount']:.2f}"
    )

    print(
        f"  Expected: {expected_action}"
    )

    print(
        f"  Actual:   {actual_action}"
    )

    print()

    return passed


def main():

    results = []

    # -----------------------------------------------------
    # 1. Mild delay
    # -----------------------------------------------------

    results.append(
        check(
            name="Mild delay",
            report="""
            The shipment arrived two days late.
            Everything in the shipment is fine.
            """,
            shipment_value=400,
            customer_tier="standard",
            expected_action="auto_resolved",
            delay_days=2
        )
    )

    # -----------------------------------------------------
    # 2. High-value loss
    # -----------------------------------------------------

    results.append(
        check(
            name="High-value loss",
            report="""
            The shipment was lost in transit.
            Please provide compensation for the shipment.
            """,
            shipment_value=1500,
            customer_tier="standard",
            expected_action="escalated"
        )
    )

    # -----------------------------------------------------
    # 3. Minor damage
    # -----------------------------------------------------

    results.append(
        check(
            name="Minor damage",
            report="""
            The shipment arrived with minor damage.
            Approximately 10 percent of the goods were damaged.
            """,
            shipment_value=400,
            customer_tier="standard",
            expected_action="auto_resolved",
            damage_percentage=10
        )
    )

    # -----------------------------------------------------
    # 4. Garbled / unknown
    # -----------------------------------------------------

    results.append(
        check(
            name="Garbled report",
            report="""
            asdf 9348 @@ shipment ??? blah
            xxyy 1299 qqq
            """,
            shipment_value=50,
            customer_tier="standard",
            expected_action="escalated"
        )
    )

    print("==============================")

    if all(results):

        print("ALL TRIAGE CHECKS PASSED")

    else:

        print("SOME TRIAGE CHECKS FAILED")


if __name__ == "__main__":
    main()