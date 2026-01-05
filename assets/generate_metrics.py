#!/usr/bin/env python3
"""
Generate Production Metrics Dashboard image for LinkedIn.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyBboxPatch
import numpy as np

# Set style
plt.style.use('default')
fig = plt.figure(figsize=(12, 8))
fig.patch.set_facecolor('white')

# Metrics data
metrics = {
    'Token Reduction': {'value': 50, 'unit': '%', 'color': '#4CAF50', 'target': 40, 'icon': '↓', 'subtitle': ''},
    'Cost per 1K': {'value': 3.50, 'unit': '$', 'color': '#2196F3', 'target': 5, 'icon': '', 'subtitle': ''},
    'Hallucination Rate (Post-Evaluation)': {'value': 1.2, 'unit': '%', 'color': '#F44336', 'target': 2, 'icon': '', 'subtitle': 'rejected by evaluation gate'},
    'Avg Latency': {'value': 2.1, 'unit': 's', 'color': '#FF9800', 'target': 2.5, 'icon': '', 'subtitle': ''},
    'Evaluation Pass Rate': {'value': 92, 'unit': '%', 'color': '#4CAF50', 'target': 90, 'icon': '', 'subtitle': ''}
}

# Create 3x2 grid (5 metrics, leave one empty or combine)
gs = fig.add_gridspec(2, 3, hspace=0.35, wspace=0.3, left=0.05, right=0.95, top=0.9, bottom=0.1)

metric_list = list(metrics.items())
for idx, (metric_name, metric_data) in enumerate(metric_list):
    row = idx // 3
    col = idx % 3
    ax = fig.add_subplot(gs[row, col])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    # Card background with shadow effect
    card = FancyBboxPatch((0.05, 0.05), 0.9, 0.9,
                         boxstyle="round,pad=0.02",
                         facecolor='white',
                         edgecolor='#E0E0E0', linewidth=2,
                         transform=ax.transData)
    ax.add_patch(card)
    
    # Title
    ax.text(0.5, 0.85, metric_name, ha='center', va='top',
           fontsize=12, fontweight='bold', color='#424242',
           transform=ax.transAxes)
    
    # Value with icon
    value_str = f"{metric_data['icon']} {metric_data['value']}{metric_data['unit']}"
    ax.text(0.5, 0.5, value_str, ha='center', va='center',
           fontsize=28, fontweight='bold', color=metric_data['color'],
           transform=ax.transAxes)
    
    # Subtitle if exists
    if metric_data.get('subtitle'):
        ax.text(0.5, 0.35, metric_data['subtitle'], ha='center', va='top',
               fontsize=9, style='italic', color='#757575',
               transform=ax.transAxes)
    
    # Progress bar background
    bar_bg = Rectangle((0.1, 0.25), 0.8, 0.08, 
                       facecolor='#F5F5F5', edgecolor='#E0E0E0', linewidth=1,
                       transform=ax.transAxes)
    ax.add_patch(bar_bg)
    
    # Progress bar
    progress = min(metric_data['value'] / metric_data['target'], 1.0)
    if 'Hallucination Rate' in metric_name:
        # Inverted for hallucination (lower is better)
        progress = 1.0 - (metric_data['value'] / metric_data['target'])
    
    bar = Rectangle((0.1, 0.25), 0.8 * progress, 0.08, 
                   facecolor=metric_data['color'], edgecolor='none',
                   transform=ax.transAxes)
    ax.add_patch(bar)
    
    # Target indicator
    target_x = 0.1 + 0.8 * (metric_data['target'] / metric_data['target'])
    if target_x <= 0.9:
        ax.plot([target_x, target_x], [0.25, 0.33], 'k--', linewidth=1, alpha=0.3, transform=ax.transAxes)

# Evaluation Mode Badge
badge_y = 0.97
badge_bg = Rectangle((0.35, badge_y-0.03), 0.3, 0.05, 
                     facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=2,
                     transform=fig.transFigure)
fig.patches.append(badge_bg)
fig.text(0.5, badge_y, 'Evaluation Mode: ON', ha='center', va='center',
        fontsize=11, fontweight='bold', color='#2E7D32', transform=fig.transFigure)
fig.text(0.5, badge_y-0.02, 'LLM-as-a-Judge · Hard Pass/Fail', ha='center', va='center',
        fontsize=9, color='#757575', transform=fig.transFigure)

# Main title
fig.suptitle('Production AI Metrics — Cost, Evaluation & Control', 
            fontsize=20, fontweight='bold', y=0.90)
fig.suptitle('Cost-Aware + Compliance-Ready Architecture', 
            fontsize=12, fontweight='normal', y=0.87, color='#757575')

# Save
plt.savefig('metrics/production_metrics_dashboard.png', dpi=300, 
           bbox_inches='tight', facecolor='white', edgecolor='none')
print("✅ Created: metrics/production_metrics_dashboard.png")

# Also create square version for LinkedIn
fig2 = plt.figure(figsize=(10, 10))
fig2.patch.set_facecolor('white')

gs2 = fig2.add_gridspec(2, 3, hspace=0.35, wspace=0.3, left=0.05, right=0.95, top=0.92, bottom=0.08)

for idx, (metric_name, metric_data) in enumerate(metric_list):
    row = idx // 3
    col = idx % 3
    ax = fig2.add_subplot(gs2[row, col])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    card = FancyBboxPatch((0.05, 0.05), 0.9, 0.9,
                         boxstyle="round,pad=0.02",
                         facecolor='white',
                         edgecolor='#E0E0E0', linewidth=2,
                         transform=ax.transData)
    ax.add_patch(card)
    
    ax.text(0.5, 0.85, metric_name, ha='center', va='top',
           fontsize=12, fontweight='bold', color='#424242',
           transform=ax.transAxes)
    
    value_str = f"{metric_data['icon']} {metric_data['value']}{metric_data['unit']}"
    ax.text(0.5, 0.5, value_str, ha='center', va='center',
           fontsize=28, fontweight='bold', color=metric_data['color'],
           transform=ax.transAxes)
    
    # Subtitle if exists
    if metric_data.get('subtitle'):
        ax.text(0.5, 0.35, metric_data['subtitle'], ha='center', va='top',
               fontsize=9, style='italic', color='#757575',
               transform=ax.transAxes)
    
    bar_bg = Rectangle((0.1, 0.25), 0.8, 0.08, 
                       facecolor='#F5F5F5', edgecolor='#E0E0E0', linewidth=1,
                       transform=ax.transAxes)
    ax.add_patch(bar_bg)
    
    progress = min(metric_data['value'] / metric_data['target'], 1.0)
    if 'Hallucination Rate' in metric_name:
        progress = 1.0 - (metric_data['value'] / metric_data['target'])
    
    bar = Rectangle((0.1, 0.25), 0.8 * progress, 0.08, 
                   facecolor=metric_data['color'], edgecolor='none',
                   transform=ax.transAxes)
    ax.add_patch(bar)

# Evaluation Mode Badge for square version
badge_bg2 = Rectangle((0.35, 0.94), 0.3, 0.04, 
                      facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=2,
                      transform=fig2.transFigure)
fig2.patches.append(badge_bg2)
fig2.text(0.5, 0.95, 'Evaluation Mode: ON', ha='center', va='center',
         fontsize=10, fontweight='bold', color='#2E7D32', transform=fig2.transFigure)
fig2.text(0.5, 0.93, 'LLM-as-a-Judge · Hard Pass/Fail', ha='center', va='center',
         fontsize=8, color='#757575', transform=fig2.transFigure)

fig2.suptitle('Production AI Metrics — Cost, Evaluation & Control', 
             fontsize=18, fontweight='bold', y=0.89)
fig2.suptitle('Cost-Aware + Compliance-Ready Architecture', 
             fontsize=11, fontweight='normal', y=0.86, color='#757575')

plt.savefig('linkedin/metrics_post_image.png', dpi=300, 
           bbox_inches='tight', facecolor='white', edgecolor='none')
print("✅ Created: linkedin/metrics_post_image.png (square for LinkedIn)")

print("\n✅ All metrics images created successfully!")

