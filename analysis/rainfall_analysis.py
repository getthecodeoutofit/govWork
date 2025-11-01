
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def clean_and_analyze_rainfall_data(file_path):
    """
    Cleans the rainfall data, performs analysis, and creates visualizations.
    """
    # Read the CSV file
    df = pd.read_csv(file_path)

    # Data Cleaning
    # Select relevant columns
    df_cleaned = df[['subdivision', 'year', 'rain_mm']].copy()

    # Rename columns for clarity
    df_cleaned.columns = ['Subdivision', 'Year', 'Rainfall_mm']

    # Convert data types
    df_cleaned['Year'] = pd.to_numeric(df_cleaned['Year'], errors='coerce')
    df_cleaned['Rainfall_mm'] = pd.to_numeric(df_cleaned['Rainfall_mm'], errors='coerce')

    # Drop rows with missing values
    df_cleaned.dropna(inplace=True)

    # Save the cleaned data
    df_cleaned.to_csv('csv database/rainfall_cleaned.csv', index=False)

    # Data Analysis
    # Calculate average rainfall per subdivision
    avg_rainfall_subdivision = df_cleaned.groupby('Subdivision')['Rainfall_mm'].mean().sort_values(ascending=False)

    print("Average Rainfall per Subdivision (Top 5):")
    print(avg_rainfall_subdivision.head())

    # Visualization
    # Set plot style
    sns.set_style("whitegrid")

    # Bar chart of average rainfall per subdivision
    plt.figure(figsize=(12, 8))
    sns.barplot(x=avg_rainfall_subdivision.index, y=avg_rainfall_subdivision.values, palette='viridis')
    plt.xlabel('Subdivision', fontsize=12)
    plt.ylabel('Average Rainfall (mm)', fontsize=12)
    plt.title('Average Rainfall per Subdivision', fontsize=15)
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig('rainfall_avg_by_subdivision.png')
    plt.close()

    print("\nVisualizations saved as PNG files.")

if __name__ == '__main__':
    clean_and_analyze_rainfall_data('csv database/rainfall_tidy.csv')
