from analytics.intent_parser import IntentParser
from analytics.analytics_planner import AnalyticsPlanner
from analytics.validator import AnalyticsValidator


parser = IntentParser()
planner = AnalyticsPlanner()
validator = AnalyticsValidator()


QUESTIONS = [

    "Show monthly revenue",

    "Average profit",

    "Count orders",

    "Explain AWS Glue",

    "Top hospitals"

]


print("=" * 70)
print("Analytics Validator Test")
print("=" * 70)

for question in QUESTIONS:

    intent = parser.parse(question)

    plan = planner.create_plan(intent)

    result = validator.validate(plan)

    print()

    print("Question :", question)

    print("Intent :", intent)

    print("Plan :", plan)

    print("Validation :", result)