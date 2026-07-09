from pathlib import Path

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

# Project Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC_PATH = PROJECT_ROOT / "data" / "documents"

# Create documents folder if it doesn't exist
DOC_PATH.mkdir(parents=True, exist_ok=True)

# PDF Styles
styles = getSampleStyleSheet()


def create_pdf(filename: str, title: str, body: str) -> None:
    """
    Creates a PDF document.
    """

    file_path = DOC_PATH / filename

    pdf = SimpleDocTemplate(str(file_path))

    story = [
        Paragraph(title, styles["Heading1"]),
        Paragraph(body, styles["BodyText"])
    ]

    pdf.build(story)

    print(f"{filename} created")


def main():

    create_pdf(
        "Refund Policy.pdf",
        "Refund Policy",
        """
        Customers are eligible for a full refund within 30 days of purchase.

        Refund requests must be submitted through the customer portal.

        Refunds are processed within seven business days after approval.

        Enterprise subscriptions are governed by separate contractual agreements.
        """
    )

    create_pdf(
        "Subscription Guide.pdf",
        "Subscription Guide",
        """
        Customers can subscribe to Basic, Premium, Professional and Enterprise plans.

        Plans can be upgraded or downgraded at any time.

        Subscription renewals occur automatically unless cancelled.

        Customers can pause subscriptions for up to three months.
        """
    )

    create_pdf(
        "FAQ.pdf",
        "Frequently Asked Questions",
        """
        Q: How do I cancel my subscription?

        A: Login to the customer portal and select Cancel Subscription.

        Q: How do I change my payment method?

        A: Navigate to Billing Settings.

        Q: How do I upgrade my subscription?

        A: Click Upgrade Plan from your dashboard.

        Q: How do I contact support?

        A: Raise a support ticket through the Support Portal.
        """
    )

    print("\nAll PDF documents created successfully.")


if __name__ == "__main__":
    main()