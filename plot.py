import pandas as pd
import matplotlib
matplotlib.use("Agg")  # force saving plots without a GUI
import matplotlib.pyplot as plt

print("SCRIPT STARTED")

# Load CSV
path = "data/GSE60450_GeneLevel_Normalized(CPM.and.TMM)_data.csv"
df = pd.read_csv(path)

# Sample columns start from column index 2 (after gene_id and gene_symbol)
sample_cols = df.columns[2:]
sample = sample_cols[0]

plt.figure(figsize=(8, 5))
plt.hist(df[sample], bins=50)
plt.xlabel("Expression (CPM/TMM)")
plt.ylabel("Number of genes")
plt.title(f"Expression distribution in {sample}")

# Save the plot
plt.savefig("plot_hist_sample.png", dpi=300, bbox_inches="tight")
plt.close()

print("PLOT SAVED: plot_hist_sample.png")
