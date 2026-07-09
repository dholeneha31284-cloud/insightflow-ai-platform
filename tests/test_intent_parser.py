from analytics.intent_parser import IntentParser


parser = IntentParser()


QUESTIONS = [

    "Show monthly revenue",

    "Monthly sales",

    "Total income by month",

    "Average profit",

    "Highest revenue",

    "Count orders",

    "Customer revenue",

    "Product sales",

    "Region profit",

    "Explain AWS Glue"

]


print("=" * 70)
print("Enterprise Intent Parser Test")
print("=" * 70)

for q in QUESTIONS:

    intent = parser.parse(q)

    print()

    print("Question :", q)

    print(intent)