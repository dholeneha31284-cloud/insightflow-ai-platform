from analytics.metadata import CATALOG


def main():

    print("=" * 60)

    print("Metadata Catalog Test")

    print("=" * 60)

    for table_name, table in CATALOG.items():

        print()

        print("Table :", table.name)

        print("Description :", table.description)

        print()

        print("Metrics")

        for metric in table.metrics.values():
            print(
                f"  - {metric.name} ({metric.aggregation})"
            )

        print()

        print("Dimensions")

        for dimension in table.dimensions.values():
            print(
                f"  - {dimension.name}"
            )


if __name__ == "__main__":
    main()