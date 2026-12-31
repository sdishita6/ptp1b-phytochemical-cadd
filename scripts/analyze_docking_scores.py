
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]

input_file = ROOT / "results" / "docking_scores.csv"
output_dir = ROOT / "figures"
output_dir.mkdir(exist_ok=True)

df = pd.read_csv(input_file)

score_col = "Best_Vina_Score_kcal_mol"

df = df.sort_values(score_col, ascending=True)

print("\nPTP1B DOCKING SCORE RANKING")
print("-" * 40)

for rank, (_, row) in enumerate(df.iterrows(), start=1):
    print(
        f"{rank}. {row['Compound']}: "
        f"{row[score_col]:.3f} kcal/mol"
    )

plt.figure(figsize=(9, 5))

plt.barh(
    df["Compound"],
    df[score_col]
)

plt.xlabel("Best Vina Score (kcal/mol)")
plt.ylabel("Compound")
plt.title("PTP1B Docking Score Comparison")
plt.gca().invert_yaxis()
plt.tight_layout()

output_file = output_dir / "docking_score_comparison_reproduced.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")
plt.close()

print("\nGraph saved:", output_file)
