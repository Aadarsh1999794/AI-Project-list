# app.py

import gradio as gr

from pipeline import process_exception
from session import TriageSession


# ---------------------------------------------------------
# Session
# ---------------------------------------------------------

session = TriageSession()


# ---------------------------------------------------------
# Helper: format daily log
# ---------------------------------------------------------

def format_daily_log():

    results = session.get_results()

    if not results:

        return "No exceptions processed yet."

    lines = []

    for index, result in enumerate(
        results,
        start=1
    ):

        amount = result[
            "compensation"
        ]["amount"]

        action = result["action"]

        lines.append(
            f"{index}. "
            f"{result['category']} | "
            f"${amount:.2f} | "
            f"{action}"
        )

    return "\n".join(lines)


# ---------------------------------------------------------
# Process exception
# ---------------------------------------------------------

def handle_exception(
    report,
    shipment_value,
    customer_tier,
    delay_days,
    damage_percentage
):

    if not report or not report.strip():

        return (
            "Please enter an exception report.",
            "",
            format_daily_log()
        )

    if shipment_value is None:

        return (
            "Please enter shipment value.",
            "",
            format_daily_log()
        )

    result = process_exception(
        report=report,
        shipment_value=float(shipment_value),
        customer_tier=customer_tier,
        delay_days=int(delay_days or 0),
        damage_percentage=float(
            damage_percentage or 0
        )
    )

    session.add_result(result)

    # -----------------------------------------------------
    # Outcome
    # -----------------------------------------------------

    action_text = (
        "ESCALATED TO HUMAN"
        if result["escalated"]
        else "AUTO-RESOLVED"
    )

    outcome = f"""
## Outcome

**Category:** `{result['category']}`

**Confidence:** `{result['confidence']:.2f}`

**Shipment Value:** `${result['shipment_value']:.2f}`

**Compensation:** `${result['compensation']['amount']:.2f}`

**Decision:** **{action_text}**

**Reason:**  
{result['escalation_reason']}
"""

    # -----------------------------------------------------
    # Steps
    # -----------------------------------------------------

    steps = "## Processing Steps\n\n"

    for step in result["steps"]:

        steps += f"✓ {step}\n\n"

    steps += "\n## Generated Message\n\n"

    steps += result["message"]

    # -----------------------------------------------------
    # Daily log
    # -----------------------------------------------------

    daily_log = format_daily_log()

    return (
        outcome,
        steps,
        daily_log
    )


# ---------------------------------------------------------
# Daily summary
# ---------------------------------------------------------

def get_daily_summary():

    summary = session.generate_daily_summary()

    if summary["total_exceptions"] == 0:

        return "No exceptions have been processed today."

    category_lines = []

    for category, amount in (
        summary["category_totals"]
        .items()
    ):

        category_lines.append(
            f"- **{category}:** "
            f"${amount:.2f}"
        )

    category_text = "\n".join(
        category_lines
    )

    costliest = (
        summary["costliest_category"]
        or "N/A"
    )

    return f"""
# Daily Triage Summary

**Exceptions processed:**  
{summary['total_exceptions']}

**Total compensation:**  
${summary['total_compensation']:.2f}

**Escalated cases:**  
{summary['escalated_count']}

**Escalation rate:**  
{summary['escalation_rate']:.2f}%

**Costliest category:**  
**{costliest}**

## Compensation by Category

{category_text}
"""


# ---------------------------------------------------------
# Gradio UI
# ---------------------------------------------------------

with gr.Blocks(
    title="Shipment Exception Desk"
) as demo:

    gr.Markdown(
        """
# Shipment Exception Desk

Automated shipment exception triage for
Northwind Logistics.
"""
    )

    with gr.Row():

        # -------------------------------------------------
        # INPUTS
        # -------------------------------------------------

        with gr.Column():

            gr.Markdown("## Submit Exception")

            report = gr.Textbox(
                label="Exception Report",
                placeholder=(
                    "Enter the customer's shipment "
                    "exception report..."
                ),
                lines=8
            )

            shipment_value = gr.Number(
                label="Shipment Value",
                minimum=0,
                value=100
            )

            customer_tier = gr.Dropdown(
                choices=[
                    "standard",
                    "premium"
                ],
                value="standard",
                label="Customer Tier"
            )

            delay_days = gr.Number(
                label="Delay Days",
                minimum=0,
                value=0,
                precision=0
            )

            damage_percentage = gr.Number(
                label="Damage Percentage",
                minimum=0,
                maximum=100,
                value=0
            )

            process_button = gr.Button(
                "Process Exception",
                variant="primary"
            )

        # -------------------------------------------------
        # OUTPUT
        # -------------------------------------------------

        with gr.Column():

            outcome = gr.Markdown(
                label="Outcome"
            )

            steps = gr.Markdown(
                label="Processing Steps"
            )

    # -----------------------------------------------------
    # DAILY LOG
    # -----------------------------------------------------

    gr.Markdown("## Daily Triage Log")

    daily_log = gr.Textbox(
        label="Processed Exceptions",
        lines=8,
        interactive=False
    )

    # -----------------------------------------------------
    # DAILY SUMMARY
    # -----------------------------------------------------

    gr.Markdown("## Daily Summary")

    summary_button = gr.Button(
        "Get Daily Summary"
    )

    daily_summary = gr.Markdown()

    # -----------------------------------------------------
    # Events
    # -----------------------------------------------------

    process_button.click(
        fn=handle_exception,
        inputs=[
            report,
            shipment_value,
            customer_tier,
            delay_days,
            damage_percentage
        ],
        outputs=[
            outcome,
            steps,
            daily_log
        ]
    )

    summary_button.click(
        fn=get_daily_summary,
        inputs=[],
        outputs=daily_summary
    )


# ---------------------------------------------------------
# Launch
# ---------------------------------------------------------

if __name__ == "__main__":

    demo.launch()