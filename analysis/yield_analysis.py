
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

def clean_and_analyze_yield_data(file_path):
    """
    Cleans the yield data, performs analysis, and creates visualizations.
    """
    # Read the CSV file
    df = pd.read_csv(file_path)

    # Data Cleaning
    # Clean up column names
    def clean_col_names(col):
        col = col.replace('Yield of Cereals_K.G_Hectares_', '')
        col = re.sub(r'_\s*', '', col)
        return col

    df.columns = [clean_col_names(col) for col in df.columns]
    df.rename(columns={'Taluks': 'Taluk'}, inplace=True)

    # Remove rows with all zeros
    df = df[(df.iloc[:, 1:] != 0).any(axis=1)]

    # Save the cleaned data
    df.to_csv('csv database/yield_cleaned.csv', index=False)

    # Data Analysis
    # Calculate the average yield for each crop
    avg_yield_crop = df.drop(columns='Taluk').mean().sort_values(ascending=False)

    print("Average Yield per Crop (KG/Hectare):")
    print(avg_yield_crop)

    # Visualization
    # Set plot style
    sns.set_style("whitegrid")

    # Bar chart of average yield per crop
    plt.figure(figsize=(10, 6))
    sns.barplot(x=avg_yield_crop.index, y=avg_yield_crop.values, palette='plasma')
    plt.xlabel('Crop', fontsize=12)
    plt.ylabel('Average Yield (KG/Hectare)', fontsize=12)
    plt.title('Average Yield per Crop', fontsize=15)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('yield_avg_by_crop.png')
    plt.close()

    print("\nVisualizations saved as PNG files.")

if __name__ == '__main__':
    clean_and_analyze_yield_data('csv database/Yield_of_Important_Crops_2019-20_Part_B.csv')
