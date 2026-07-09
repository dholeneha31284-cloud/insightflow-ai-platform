from agents.services.gold_data_service import gold_data_service

for table in gold_data_service.list_tables():

    df = gold_data_service.get_table(table)

    print("=" * 80)
    print(table)
    print("=" * 80)
    print(df.columns.tolist())
    print(df.head(2))