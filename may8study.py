
import pandas as pd

"""
INSTRUCTIONS:
Complete the following 4 tasks using the pandas library. 
Run your script frequently to see how the DataFrames look in the console!
"""

def task_1_series_creation():
    """
    TASK 1: Create a Series
    """
    print("--- Task 1: Building Series ---")

    # 1. Dictionary of building names and floors
    buildings = {
        "Gillet": 4,
        "Carman": 3,
        "Music": 3,
        "Library": 4
    }

    # 2. Convert to Pandas Series
    building_series = pd.Series(buildings)

    # 3. Print it
    print(building_series)


def task_2_dataframe_creation():
    """
    TASK 2: Create a DataFrame
    """
    print("\n--- Task 2: Course DataFrame ---")

    # 1. Dictionary of lists
    data = {
        "CourseCode": ["CMP168", "CMP269", "CMP338"],
        "Credits": [4, 4, 4],
        "Enrolled": [25, 30, 20]
    }

    # 2. Convert to DataFrame
    df = pd.DataFrame(data)

    # 3. Print DataFrame
    print(df)


def task_3_data_manipulation():
    """
    TASK 3: Filtering and Math
    """
    print("\n--- Task 3: Filtering and Math ---")

    # 1. Recreate DataFrame
    data = {
        "CourseCode": ["CMP168", "CMP269", "CMP338"],
        "Credits": [4, 4, 4],
        "Enrolled": [25, 30, 20]
    }

    df = pd.DataFrame(data)

    # 2. Filter courses with more than 20 students
    filtered_df = df[df["Enrolled"] > 20]
    print("Courses with more than 20 students:")
    print(filtered_df)

    # 3. Total students across all courses
    total_students = df["Enrolled"].sum()
    print("\nTotal students across all courses:", total_students)


def task_4_csv_integration():
    """
    TASK 4: The Pandas CSV Advantage
    """
    print("\n--- Task 4: Easy CSV I/O ---")

    # 1. Create stock DataFrame
    stocks = {
        "Symbol": ["AAPL", "GOOGL", "TSLA"],
        "Price": [190.25, 2750.10, 720.50]
    }

    df = pd.DataFrame(stocks)

    # 2. Save to CSV
    df.to_csv("stocks.csv", index=False)

    # 3. Read it back
    df_loaded = pd.read_csv("stocks.csv")

    # 4. Print loaded data
    print(df_loaded)


if __name__ == "__main__":
    task_1_series_creation()
    task_2_dataframe_creation()
    task_3_data_manipulation()
    task_4_csv_integration()
