import pandas as pd
dataset = pd.read_csv('../ruspini.csv')
dataX = dataset['X']
minVal = dataX.min()
maxVal = dataX.max()
avgval = dataX.mean()
stdval = dataX.std()
print('nilai minimum = ', minVal)
print('nilai maximum = ', maxVal)
print('Nilai rata-rata = ', avgval)
print('Nilai sandard deviasi =', stdval)