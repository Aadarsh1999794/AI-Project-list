# main.py

from pipeline import process_exception


def main():

    report = """
    My shipment arrived two days late.
    The products are fine, but the delivery was delayed.
    """

    shipment_value = 400

    customer_tier = "standard"

    result = process_exception(
        report=report,
        shipment_value=shipment_value,
        customer_tier=customer_tier,
        delay_days=2
    )

    print("\n==============================")
    print("SHIPMENT EXCEPTION RESULT")
    print("==============================")

    print(
        f"Category: {result['category']}"
    )

    print(
        f"Compensation: "
        f"${result['compensation']['amount']:.2f}"
    )

    print(
        f"Action: {result['action']}"
    )

    print("\nSteps:")

    for step in result["steps"]:
        print(f"  ✓ {step}")

    print("\nMessage:")
    print(result["message"])


if __name__ == "__main__":
    main()