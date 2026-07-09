from analytics.intent_parser import IntentParser
from analytics.analytics_planner import AnalyticsPlanner
from analytics.validator import AnalyticsValidator
from analytics.sql_builder import SQLBuilder


parser = IntentParser()
planner = AnalyticsPlanner()
validator = AnalyticsValidator()
builder = SQLBuilder()


QUESTIONS = [

    "Show monthly revenue",

    "Average profit",

    "Count orders",

    "Region profit",

    "Explain AWS Glue"

]


print("=" * 70)
print("SQL Builder Test")
print("=" * 70)

for question in QUESTIONS:

    print()

    print("=" * 70)

    print(question)

    intent = parser.parse(question)

    plan = planner.create_plan(intent)

    result = validator.validate(plan)

    if not result.valid:

        print(result.message)

        continue

    sql = builder.build(plan)

    print(sql)