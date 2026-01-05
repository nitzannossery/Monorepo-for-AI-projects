#!/usr/bin/env python3
"""
Generate Risk Mitigation Matrix image for LinkedIn.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(14, 10))
fig.patch.set_facecolor('white')

# Risks and mitigations
risks = [
    {'name': 'Hallucinated Responses', 'impact': 'Critical', 'color': '#F44336', 'bg': '#FFEBEE'},
    {'name': 'Unbounded Token Growth', 'impact': 'High', 'color': '#FF9800', 'bg': '#FFF3E0'},
    {'name': 'Non-Auditable Answers', 'impact': 'High', 'color': '#FF9800', 'bg': '#FFF3E0'},
    {'name': 'Model Drift', 'impact': 'Medium', 'color': '#FFC107', 'bg': '#FFFDE7'},
    {'name': 'Over-Reliance on LLM', 'impact': 'Medium', 'color': '#FFC107', 'bg': '#FFFDE7'},
    {'name': 'Inconsistent Outputs', 'impact': 'Medium', 'color': '#FFC107', 'bg': '#FFFDE7'},
    {'name': 'Regulatory Scrutiny', 'impact': 'Critical', 'color': '#F44336', 'bg': '#FFEBEE'}
]

mitigations = [
    'Hard rejection via evaluation gate',
    'Fixed context windows + bounded retries',
    'Structured evaluation artifacts',
    'Deterministic evaluation thresholds',
    'Retrieval-first architecture',
    'Schema-validated JSON responses',
    'Evidence-based, traceable outputs'
]

architectures = [
    'EvaluationAgent with hallucination detection',
    'ManagerAgent enforces retry limits',
    'Audit Log captures everything',
    'Hard thresholds in code',
    'RetrievalAgent before LLM',
    'All agents return JSON',
    'Compliance Gate + Audit Log'
]

# Title
ax.text(7, 9.8, 'Production Risk → Mitigation Matrix', 
       ha='center', va='top', fontsize=22, fontweight='bold', color='#424242')
ax.text(7, 9.5, 'Architectural Mitigations for Real Production Risks', 
       ha='center', va='top', fontsize=13, color='#757575')

# Draw risk boxes (left column)
y_start = 8.5
box_height = 1.0
box_gap = 0.15

for i, risk in enumerate(risks):
    y_pos = y_start - i * (box_height + box_gap)
    
    # Risk box
    risk_box = FancyBboxPatch((0.5, y_pos - box_height/2), 3.5, box_height,
                             boxstyle="round,pad=0.05",
                             facecolor=risk['bg'], alpha=0.8,
                             edgecolor=risk['color'], linewidth=2.5)
    ax.add_patch(risk_box)
    
    # Risk name
    ax.text(2.25, y_pos + 0.2, risk['name'], ha='center', va='center',
           fontsize=13, fontweight='bold', color='#424242')
    
    # Impact
    ax.text(2.25, y_pos - 0.2, f"Impact: {risk['impact']}", 
           ha='center', va='center', fontsize=11, fontweight='bold', 
           color=risk['color'])

# Draw mitigation boxes (right column)
for i, (mitigation, architecture) in enumerate(zip(mitigations, architectures)):
    y_pos = y_start - i * (box_height + box_gap)
    
    # Mitigation box
    mit_box = FancyBboxPatch((4.5, y_pos - box_height/2), 5.5, box_height,
                            boxstyle="round,pad=0.05",
                            facecolor='white',
                            edgecolor='#4CAF50', linewidth=2.5)
    ax.add_patch(mit_box)
    
    # Mitigation text
    ax.text(7.25, y_pos + 0.15, mitigation, ha='center', va='center',
           fontsize=12, fontweight='bold', color='#424242')
    
    # Architecture note
    ax.text(7.25, y_pos - 0.15, f"Architecture: {architecture}", 
           ha='center', va='center', fontsize=10, style='italic', 
           color='#2196F3')
    
    # Arrow from risk to mitigation
    ax.annotate('', xy=(4.5, y_pos), xytext=(3.9, y_pos),
               arrowprops=dict(arrowstyle='->', lw=2.5, 
                             color=risks[i]['color'], alpha=0.7))

# Column headers
ax.text(2.25, 9.2, 'RISK', ha='center', va='center',
       fontsize=14, fontweight='bold', color='#424242')
ax.text(7.25, 9.2, 'MITIGATION', ha='center', va='center',
       fontsize=14, fontweight='bold', color='#424242')

ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# Save
plt.savefig('risk/risk_mitigation_matrix.png', dpi=300, 
           bbox_inches='tight', facecolor='white', edgecolor='none')
print("✅ Created: risk/risk_mitigation_matrix.png")

# Also create LinkedIn version (1.91:1 aspect ratio)
fig2, ax2 = plt.subplots(figsize=(12, 6.28))
fig2.patch.set_facecolor('white')

# Same content but adjusted for landscape
ax2.text(6, 5.8, 'Production Risk → Mitigation Matrix', 
       ha='center', va='top', fontsize=20, fontweight='bold', color='#424242')
ax2.text(6, 5.5, 'Architectural Mitigations for Real Production Risks', 
       ha='center', va='top', fontsize=11, color='#757575')

y_start2 = 4.8
box_height2 = 0.65
box_gap2 = 0.1

for i, risk in enumerate(risks):
    y_pos = y_start2 - i * (box_height2 + box_gap2)
    
    risk_box = FancyBboxPatch((0.3, y_pos - box_height2/2), 2.7, box_height2,
                             boxstyle="round,pad=0.03",
                             facecolor=risk['bg'], alpha=0.8,
                             edgecolor=risk['color'], linewidth=2)
    ax2.add_patch(risk_box)
    
    ax2.text(1.65, y_pos + 0.1, risk['name'], ha='center', va='center',
           fontsize=10, fontweight='bold', color='#424242')
    ax2.text(1.65, y_pos - 0.1, risk['impact'], 
           ha='center', va='center', fontsize=9, fontweight='bold', 
           color=risk['color'])

for i, (mitigation, architecture) in enumerate(zip(mitigations, architectures)):
    y_pos = y_start2 - i * (box_height2 + box_gap2)
    
    mit_box = FancyBboxPatch((3.3, y_pos - box_height2/2), 8.4, box_height2,
                            boxstyle="round,pad=0.03",
                            facecolor='white',
                            edgecolor='#4CAF50', linewidth=2)
    ax2.add_patch(mit_box)
    
    ax2.text(7.5, y_pos + 0.1, mitigation, ha='center', va='center',
           fontsize=10, fontweight='bold', color='#424242')
    ax2.text(7.5, y_pos - 0.1, architecture, 
           ha='center', va='center', fontsize=8, style='italic', 
           color='#2196F3')
    
    ax2.annotate('', xy=(3.3, y_pos), xytext=(2.9, y_pos),
               arrowprops=dict(arrowstyle='->', lw=2, 
                             color=risks[i]['color'], alpha=0.7))

ax2.text(1.65, 5.2, 'RISK', ha='center', va='center',
       fontsize=11, fontweight='bold', color='#424242')
ax2.text(7.5, 5.2, 'MITIGATION', ha='center', va='center',
       fontsize=11, fontweight='bold', color='#424242')

ax2.set_xlim(0, 12)
ax2.set_ylim(0, 6)
ax2.axis('off')

plt.savefig('linkedin/risk_post_image.png', dpi=300, 
           bbox_inches='tight', facecolor='white', edgecolor='none')
print("✅ Created: linkedin/risk_post_image.png (1.91:1 for LinkedIn)")

print("\n✅ All risk matrix images created successfully!")

