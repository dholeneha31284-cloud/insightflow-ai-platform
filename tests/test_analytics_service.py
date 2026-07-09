from analytics.intent_parser import IntentParser
from analytics.analytics_planner import AnalyticsPlanner
from analytics.validator import AnalyticsValidator

parser = IntentParser()
planner = AnalyticsPlanner()
validator = AnalyticsValidator()

questions = [

    "Show monthly revenue",
    "Total customers",
    "Active subscriptions",
    "Product details",
    "Payment summary",
    "Support tickets"

]

for question in questions:

    print("=" * 80)

    print(question)

    intent = parser.parse(question)

    print("Intent")

    print(intent)

    plan = planner.create_plan(intent)

    print("Plan")

    print(plan)

    validation = validator.validate(plan)

    print("Validation")

    print(validation)