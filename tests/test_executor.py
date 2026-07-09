from analytics.executor import AnalyticsExecutor

engine = AnalyticsExecutor()

result = engine.execute("Show monthly revenue")

print("=" * 80)
print("Analytics Service Test")
print("=" * 80)

for k, v in result.items():
    print(f"{k} : {v}")