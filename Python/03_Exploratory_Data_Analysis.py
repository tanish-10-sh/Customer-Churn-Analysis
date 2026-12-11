import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Folder setup 
Data_path="Dataset/Cleaned_Customer_Data.csv"
Output_dir="Visualizations"

os.makedirs(Output_dir,exist_ok=True)

# Load dataset
df= pd.read_csv(Data_path)

sns.set_theme(style="whitegrid")


