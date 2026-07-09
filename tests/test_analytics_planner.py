from analytics.intent_parser import IntentParser
from analytics.analytics_planner import AnalyticsPlanner


parser = IntentParser()

planner = AnalyticsPlanner()


QUESTIONS = [

    "Show monthly revenue",

    "Monthly sales",

    "Average profit",

    "Highest revenue",

    "Region profit",

    "Count orders",

    "Explain AWS Glue"

]


print("=" * 70)
print("Analytics Planner Test")
print("=" * 70)

for q in QUESTIONS:

    intent = parser.parse(q)

    plan = planner.create_plan(intent)

    print()

    print("Question :", q)

    print("Intent :", intent)

    print("Plan :", plan)