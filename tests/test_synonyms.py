from analytics.synonyms import (
    METRIC_SYNONYMS,
    DIMENSION_SYNONYMS,
    AGGREGATION_SYNONYMS
)

print("=" * 70)
print("Enterprise Synonym Test")
print("=" * 70)

print("\nMetrics\n")

for word in [

    "sales",
    "income",
    "customer",
    "client",
    "product",
    "payment",
    "support",
    "ticket",
    "subscription",
    "dashboard",
    "360"

]:

    print(f"{word:15} -> {METRIC_SYNONYMS.get(word)}")

print("\nDimensions\n")

for word in [

    "monthly",
    "customer",
    "product",
    "region",
    "status"

]:

    print(f"{word:15} -> {DIMENSION_SYNONYMS.get(word)}")

print("\nAggregations\n")

for word in [

    "total",
    "average",
    "count",
    "highest",
    "lowest"

]:

    print(f"{word:15} -> {AGGREGATION_SYNONYMS.get(word)}")