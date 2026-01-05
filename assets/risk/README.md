# Risk Mitigation Matrix

Visual representation of production risks and architectural mitigations.

## Files

- `risk_mitigation_matrix.png` - Two-column risk → mitigation matrix

## What It Represents

This diagram shows 7 critical production risks and how the architecture mitigates them:
1. **Hallucinated Responses** → Hard rejection via evaluation gate
2. **Unbounded Token Growth** → Fixed context windows + bounded retries
3. **Non-Auditable Answers** → Structured evaluation artifacts
4. **Model Drift** → Deterministic evaluation thresholds
5. **Over-Reliance on LLM** → Retrieval-first architecture
6. **Inconsistent Outputs** → Schema-validated JSON responses
7. **Regulatory Scrutiny** → Evidence-based, traceable outputs

## When to Use

### GitHub README
- **File**: `risk_mitigation_matrix.png`
- **Location**: "Production Risk → Mitigation Matrix" section
- **Size**: 1000px width
- **Format**: PNG

### LinkedIn Posts
- **File**: `risk_mitigation_matrix.png`
- **Use Case**: Risk management posts, compliance discussions
- **Size**: 1200x628px (1.91:1) or 1080x1080px (square)
- **Format**: PNG, 300 DPI

### Presentations
- **File**: `risk_mitigation_matrix.png`
- **Use Case**: Risk management slide, architecture defense
- **Size**: 1920x1080px (full-screen)
- **Format**: PNG, 300 DPI

## Export Instructions

### From draw.io

1. **Open**: `../diagrams/risk_mitigation_matrix.md` for specifications
2. **Create two-column layout**:
   - Left column: 400px wide (Risks)
   - Right column: 600px wide (Mitigations)
   - Gap: 20px between columns

3. **Create Risk Boxes** (Left Column):
   - Size: 380x100px each
   - Color: Based on impact
     - Critical: Red background (#FFEBEE), red border (#F44336)
     - High: Orange background (#FFF3E0), orange border (#FF9800)
     - Medium: Yellow background (#FFFDE7), yellow border (#FFC107)
   - Text: Risk name (bold, 16pt), Impact (regular, 12pt)

4. **Create Mitigation Boxes** (Right Column):
   - Size: 580x100px each
   - Color: White background, green border (#4CAF50, 2px)
   - Text: Mitigation description (14pt) + Architecture note (italic, 12pt, blue)

5. **Connect with Arrows**:
   - From risk to mitigation: Colored arrow (red/orange/yellow)
   - Arrow label: "Mitigated by"
   - Style: Solid, 2px width

6. **Export Settings**:
   - Format: PNG
   - Resolution: 300 DPI
   - Size: 1200x628px (LinkedIn) or 1920x1080px (presentations)
   - Background: White (#FFFFFF)

### Using Python (matplotlib)

```python
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(12, 10))
fig.patch.set_facecolor('white')

# Risks and mitigations
risks = [
    {'name': 'Hallucinated Responses', 'impact': 'Critical', 'color': '#F44336'},
    {'name': 'Unbounded Token Growth', 'impact': 'High', 'color': '#FF9800'},
    {'name': 'Non-Auditable Answers', 'impact': 'High', 'color': '#FF9800'},
    {'name': 'Model Drift', 'impact': 'Medium', 'color': '#FFC107'},
    {'name': 'Over-Reliance on LLM', 'impact': 'Medium', 'color': '#FFC107'},
    {'name': 'Inconsistent Outputs', 'impact': 'Medium', 'color': '#FFC107'},
    {'name': 'Regulatory Scrutiny', 'impact': 'Critical', 'color': '#F44336'}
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

# Draw risk boxes (left column)
y_start = 9
for i, risk in enumerate(risks):
    y_pos = y_start - i * 1.2
    
    # Risk box
    risk_box = FancyBboxPatch((0.5, y_pos-0.4), 3.5, 0.8,
                             boxstyle="round,pad=0.1",
                             facecolor=risk['color'], alpha=0.2,
                             edgecolor=risk['color'], linewidth=2)
    ax.add_patch(risk_box)
    
    ax.text(2.25, y_pos, risk['name'], ha='center', va='center',
           fontsize=14, fontweight='bold', color='#424242')
    ax.text(2.25, y_pos-0.25, f"Impact: {risk['impact']}", 
           ha='center', va='center', fontsize=11, color=risk['color'])

# Draw mitigation boxes (right column)
for i, mitigation in enumerate(mitigations):
    y_pos = y_start - i * 1.2
    
    # Mitigation box
    mit_box = FancyBboxPatch((4.5, y_pos-0.4), 5.5, 0.8,
                            boxstyle="round,pad=0.1",
                            facecolor='white',
                            edgecolor='#4CAF50', linewidth=2)
    ax.add_patch(mit_box)
    
    ax.text(7.25, y_pos, mitigation, ha='center', va='center',
           fontsize=12, color='#424242')
    
    # Arrow
    ax.annotate('', xy=(4.5, y_pos), xytext=(3.9, y_pos),
               arrowprops=dict(arrowstyle='->', lw=2, 
                             color=risks[i]['color']))

# Title
ax.text(5, 9.8, 'Production Risk → Mitigation Matrix', 
       ha='center', va='top', fontsize=20, fontweight='bold')
ax.text(5, 9.5, 'Architectural Mitigations for Real Production Risks', 
       ha='center', va='top', fontsize=12, color='#757575')

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

plt.savefig('risk_mitigation_matrix.png', dpi=300, 
           bbox_inches='tight', facecolor='white')
```

## Design Specifications

### Layout
- **Two Columns**: Risks (left, 40%), Mitigations (right, 60%)
- **Row Height**: 120px per risk-mitigation pair
- **Total Height**: ~900px (7 rows + header)
- **Gap**: 20px between columns

### Color Coding
- **Critical Impact**: Red (#F44336)
- **High Impact**: Orange (#FF9800)
- **Medium Impact**: Yellow (#FFC107)
- **Mitigation Box**: Green border (#4CAF50), white background

### Typography
- **Risk Title**: Bold, 16pt, black
- **Impact Label**: Regular, 12pt, colored
- **Mitigation Text**: Regular, 14pt, dark gray (#424242)
- **Architecture Note**: Italic, 12pt, blue (#2196F3)

## Design Checklist

- [ ] All 7 risks included
- [ ] Impact color coding correct (Critical/High/Medium)
- [ ] Mitigations clearly linked to risks
- [ ] Architecture notes included
- [ ] Two-column layout balanced
- [ ] Text readable at export size
- [ ] Professional, enterprise style
- [ ] White background

## Source Reference

See `../diagrams/risk_mitigation_matrix.md` for:
- Complete risk-mitigation pairs
- Alternative layout options
- Detailed design specifications
- Draw.io instructions

