import pandas as pd

def task_1_series_creation():
    print("--- Task 1: Building Series ---")
    buildings = {
        "Gillet": 4,
        "Carman": 3,
        "Music": 3,
        "Library": 4
    }
    series = pd.Series(buildings)
    print(series)

def task_2_dataframe_creation():
    print("\n--- Task 2: Course DataFrame ---")
    data = {
        'CourseCode': ['CMP168', 'CMP269', 'CMP338'],
        'Credits': [4, 4, 4],
        'Enrolled': [25, 30, 20]
    }
    df = pd.DataFrame(data)
    print(df)

def task_3_data_manipulation():
    print("\n--- Task 3: Filtering and Math ---")
    data = {
        'CourseCode': ['CMP168', 'CMP269', 'CMP338'],
        'Credits': [4, 4, 4],
        'Enrolled': [25, 30, 20]
    }
    df = pd.DataFrame(data)
    filtered = df[df['Enrolled'] > 20]
    print(filtered)
    total = df['Enrolled'].sum()
    print(f"Total students across all courses: {total}")

def task_4_csv_integration():
    print("\n--- Task 4: Easy CSV I/O ---")
    data = {
        'Symbol': ['AAPL', 'GOOGL', 'MSFT', 'AMZN'],
        'Price': [189.30, 172.45, 415.20, 183.75]
    }
    df = pd.DataFrame(data)
    df.to_csv('stocks.csv', index=False)
    df_loaded = pd.read_csv('stocks.csv')
    print(df_loaded)

if __name__ == "__main__":
    task_1_series_creation()
    task_2_dataframe_creation()
    task_3_data_manipulation()
    task_4_csv_integration()
