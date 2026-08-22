"""
generate_eda_figures.py
=======================
Re-generates high-quality EDA plots from data/features.csv for inclusion
in the B.Tech documentation. All outputs are saved to docs/figures/.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

FEATURES_CSV = "data/features.csv"
FIGURES_DIR = "docs/figures"
os.makedirs(FIGURES_DIR, exist_ok=True)

# ── Load data ────────────────────────────────────────────────────────────────
df = pd.read_csv(FEATURES_CSV)
meta_cols = ['label', 'path', 'source_stem', 'duration']
feat_cols = [c for c in df.columns if c not in meta_cols]

df_real = df[df['label'] == 0]
df_fake = df[df['label'] == 1]

X = df[feat_cols]
y = df['label']
label_names = {0: 'REAL', 1: 'FAKE'}

# Seaborn style
sns.set_style("whitegrid")
PALETTE = {0: "#2E8B57", 1: "#A62020"}
PALETTE_LIST = ["#2E8B57", "#A62020"]

def save(fig, name, dpi=200):
    path = os.path.join(FIGURES_DIR, name)
    fig.savefig(path, dpi=dpi, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"  Saved: {path}")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-01: Class Distribution Bar Chart
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(6, 4))
counts = df['label'].value_counts().sort_index()
bars = ax.bar(['REAL (0)', 'FAKE (1)'], counts.values,
               color=["#2E8B57", "#A62020"], width=0.5, edgecolor='white', linewidth=1.5)
ax.bar_label(bars, fmt='%d', fontsize=11, fontweight='bold', padding=4)
ax.set_title("Class Distribution — Balanced Modeling Dataset", fontsize=12, fontweight='bold', pad=12)
ax.set_ylabel("Number of Samples", fontsize=10)
ax.set_xlabel("Class Label", fontsize=10)
ax.set_ylim(0, 750)
ax.text(0.5, 0.94, f"Total: {len(df)} samples (perfectly balanced)", ha='center',
        transform=ax.transAxes, fontsize=9, color='#555')
ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
save(fig, "eda_01_class_distribution.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-02: Duration Distribution by Class
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 4.5))
for lbl, color in PALETTE.items():
    subset = df[df['label'] == lbl]['duration']
    ax.hist(subset, bins=30, alpha=0.72, color=color,
            label=f"{label_names[lbl]}  (n={len(subset)})", edgecolor='white')
ax.axvline(0.5, color='navy', linestyle='--', lw=1.8, label='MIN_DURATION = 0.5 s')
ax.set_title("Audio Duration Distribution by Class", fontsize=12, fontweight='bold', pad=10)
ax.set_xlabel("Duration (seconds)", fontsize=10)
ax.set_ylabel("Frequency", fontsize=10)
ax.legend(fontsize=9)
ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
save(fig, "eda_02_duration_distribution.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-03: MFCC Mean Feature Distributions (REAL vs FAKE) — first 6 MFCCs
# ─────────────────────────────────────────────────────────────────────────────
mfcc_mean_cols = [c for c in feat_cols if c.startswith('mfcc_mean_')][:6]
fig, axes = plt.subplots(2, 3, figsize=(12, 6))
axes = axes.flatten()
for i, col in enumerate(mfcc_mean_cols):
    ax = axes[i]
    for lbl, color in PALETTE.items():
        vals = df[df['label'] == lbl][col]
        ax.hist(vals, bins=30, alpha=0.7, color=color, label=label_names[lbl], edgecolor='white')
    ax.set_title(col.replace('_', ' ').upper(), fontsize=9, fontweight='bold')
    ax.set_xlabel("Feature Value", fontsize=8)
    ax.set_ylabel("Count", fontsize=8)
    ax.tick_params(labelsize=7)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    if i == 0:
        ax.legend(fontsize=8)
fig.suptitle("MFCC Mean Feature Distributions — REAL vs FAKE (First 6 Coefficients)",
             fontsize=11, fontweight='bold', y=1.01)
plt.tight_layout()
save(fig, "eda_03_mfcc_mean_distributions.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-04: Spectral Features Box Plot — REAL vs FAKE
# ─────────────────────────────────────────────────────────────────────────────
spectral_cols = ['spectral_centroid_mean', 'spectral_bandwidth_mean',
                 'spectral_rolloff_mean', 'zcr_mean', 'rms_mean']
fig, axes = plt.subplots(1, 5, figsize=(14, 5))
for i, col in enumerate(spectral_cols):
    ax = axes[i]
    data_to_plot = [df_real[col].values, df_fake[col].values]
    bp = ax.boxplot(data_to_plot, patch_artist=True,
                    tick_labels=['REAL', 'FAKE'], widths=0.5)
    bp['boxes'][0].set_facecolor("#2E8B57")
    bp['boxes'][0].set_alpha(0.8)
    bp['boxes'][1].set_facecolor("#A62020")
    bp['boxes'][1].set_alpha(0.8)
    for element in ['whiskers', 'fliers', 'means', 'medians', 'caps']:
        plt.setp(bp[element], color='#333', linewidth=1.2)
    ax.set_title(col.replace('_mean', '').replace('_', '\n').title(), fontsize=8.5, fontweight='bold')
    ax.tick_params(labelsize=7.5)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
fig.suptitle("Spectral Feature Box Plots — REAL vs FAKE",
             fontsize=11, fontweight='bold', y=1.02)
plt.tight_layout()
save(fig, "eda_04_spectral_boxplots.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-05: Feature Scale Comparison (mean absolute values, normalized)
# ─────────────────────────────────────────────────────────────────────────────
feat_means = X.abs().mean().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(7, 10))
colors = ['#2E6DA4' if 'mfcc' in c else '#D2691E' if 'spectral' in c
          else '#2E8B57' if 'zcr' in c else '#6A3D9A'
          for c in feat_means.index]
bars = ax.barh(feat_means.index, feat_means.values, color=colors, edgecolor='white', height=0.7)
ax.set_title("Mean Absolute Feature Values\n(Illustrating Scale Differences Across Feature Groups)",
             fontsize=10, fontweight='bold', pad=10)
ax.set_xlabel("Mean |Value|", fontsize=9)
ax.tick_params(axis='y', labelsize=7)
ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)

# Legend
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='#2E6DA4', label='MFCC features'),
    Patch(facecolor='#D2691E', label='Spectral features'),
    Patch(facecolor='#2E8B57', label='ZCR features'),
    Patch(facecolor='#6A3D9A', label='RMS features'),
]
ax.legend(handles=legend_elements, loc='lower right', fontsize=8)
plt.tight_layout()
save(fig, "eda_05_feature_scales.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-06: Correlation Heatmap (select features)
# ─────────────────────────────────────────────────────────────────────────────
# Use a representative subset (spectral + a few MFCCs + ZCR + RMS)
selected = (
    [c for c in feat_cols if c.startswith('mfcc_mean_')][:5]
    + [c for c in feat_cols if c.startswith('mfcc_std_')][:3]
    + ['spectral_centroid_mean', 'spectral_bandwidth_mean',
       'spectral_rolloff_mean', 'zcr_mean', 'rms_mean']
)
corr = df[selected].corr()
fig, ax = plt.subplots(figsize=(10, 8))
mask = np.zeros_like(corr, dtype=bool)
mask[np.triu_indices_from(mask, k=1)] = True
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap='coolwarm',
            center=0, linewidths=0.5, ax=ax, annot_kws={"size": 7},
            cbar_kws={"shrink": 0.8})
ax.set_title("Correlation Heatmap — Selected Features\n(Lower Triangle)",
             fontsize=11, fontweight='bold', pad=12)
ax.tick_params(axis='x', labelsize=7.5, rotation=45)
ax.tick_params(axis='y', labelsize=7.5, rotation=0)
plt.tight_layout()
save(fig, "eda_06_correlation_heatmap.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-07: Top Feature Class Separation (mean difference REAL vs FAKE)
# ─────────────────────────────────────────────────────────────────────────────
mean_diff = (df_real[feat_cols].mean() - df_fake[feat_cols].mean()).abs().sort_values(ascending=False)
top10 = mean_diff.head(10)
fig, ax = plt.subplots(figsize=(9, 5))
colors = ['#2E6DA4' if 'mfcc' in c else '#D2691E' if 'spectral' in c
          else '#2E8B57' if 'zcr' in c else '#6A3D9A'
          for c in top10.index]
ax.bar(range(len(top10)), top10.values, color=colors, edgecolor='white', width=0.65)
ax.set_xticks(range(len(top10)))
ax.set_xticklabels([c.replace('_', '\n') for c in top10.index],
                   fontsize=8, rotation=0, ha='center')
ax.set_title("Top 10 Features by Class-Mean Absolute Difference (REAL vs FAKE)",
             fontsize=11, fontweight='bold', pad=10)
ax.set_ylabel("|Mean(REAL) − Mean(FAKE)|", fontsize=9)
ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='#2E6DA4', label='MFCC'), Patch(facecolor='#D2691E', label='Spectral'),
    Patch(facecolor='#2E8B57', label='ZCR'),  Patch(facecolor='#6A3D9A', label='RMS'),
]
ax.legend(handles=legend_elements, fontsize=8, loc='upper right')
plt.tight_layout()
save(fig, "eda_07_top10_discriminative_features.png")

# ─────────────────────────────────────────────────────────────────────────────
# EDA-08: Model Comparison Bar Chart
# ─────────────────────────────────────────────────────────────────────────────
models = ['Logistic\nRegression', 'Random\nForest', 'SVM\n(RBF)']
acc_rs = [85.71, 96.43, 98.41]
f1_rs  = [85.60, 96.41, 98.39]
auc_rs = [93.56, 98.88, 99.27]

acc_ca = [82.95, 96.59, 96.59]
f1_ca  = [81.93, 96.68, 96.65]
auc_ca = [93.32, 99.11, 99.31]

x = np.arange(len(models))
w = 0.18

fig, axes = plt.subplots(1, 3, figsize=(14, 5.5))
fig.suptitle("Model Performance Comparison — Random Split vs Conversion-Aware",
             fontsize=12, fontweight='bold', y=1.02)

for ax, metric_rs, metric_ca, title in [
        (axes[0], acc_rs, acc_ca, "Accuracy (%)"),
        (axes[1], f1_rs,  f1_ca,  "F1-Score (%)"),
        (axes[2], auc_rs, auc_ca, "ROC-AUC (%)"),
]:
    b1 = ax.bar(x - w/2, metric_rs, w, label='Random Split', color='#2E6DA4', edgecolor='white')
    b2 = ax.bar(x + w/2, metric_ca, w, label='Conv.-Aware', color='#D2691E', edgecolor='white')
    ax.bar_label(b1, fmt='%.1f', fontsize=7.5, padding=2, rotation=90)
    ax.bar_label(b2, fmt='%.1f', fontsize=7.5, padding=2, rotation=90)
    ax.set_title(title, fontsize=10, fontweight='bold')
    ax.set_xticks(x); ax.set_xticklabels(models, fontsize=9)
    ax.set_ylim(70, 102)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    if ax == axes[0]:
        ax.legend(fontsize=8.5)

plt.tight_layout()
save(fig, "eda_08_model_comparison_chart.png")

print("\nAll EDA figures generated.")
