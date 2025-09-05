import pandas as pd
dataset = pd.read_csv('../ruspini.csv')
print(dataset)
dataset = dataset.fillna(dataset.groupby('CLASS').transform('mean'))
print('\n\nDataset setelah peengisian missing value:\n',dataset)