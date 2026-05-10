#In this activity, you will plot housing rent and show the output  in a Scatterplot
#Importing the libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#Importing the dataset
data = pd.read_csv('USA_Housing.csv')
#Plotting the scatterplot
sns.scatterplot(x='Avg. Area Income', y='Price', data=data)
plt.title('Scatterplot of Average Area Income vs Price')
plt.xlabel('Average Area Income')
plt.ylabel('Price')
plt.show()
