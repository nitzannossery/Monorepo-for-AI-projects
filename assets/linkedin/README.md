# LinkedIn-Optimized Images

Production-ready images optimized for LinkedIn posts and carousels.

## Files

- `hero_post_image.png` - Main architecture diagram (1.91:1)
- `metrics_post_image.png` - Production metrics dashboard (square)
- `risk_post_image.png` - Risk mitigation matrix (1.91:1)

## What They Represent

### Hero Post Image
Complete system architecture emphasizing cost-aware and compliance-ready design. Use for:
- Architecture-focused posts
- System overview discussions
- "How it works" explanations

### Metrics Post Image
Production metrics dashboard showing cost and quality achievements. Use for:
- Metrics-focused posts
- Cost/quality discussions
- Performance highlights

### Risk Post Image
Risk mitigation matrix showing how architecture addresses production risks. Use for:
- Risk management posts
- Compliance discussions
- Architecture defense

## LinkedIn Specifications

### Aspect Ratios
- **Hero Image**: 1.91:1 (1200x628px) - Best for single image posts
- **Square Images**: 1:1 (1080x1080px) - Best for carousel posts
- **Portrait**: 4:5 (1080x1350px) - Alternative for carousel

### Recommended Sizes
- **Single Image Post**: 1200x628px (1.91:1)
- **Carousel Post**: 1080x1080px (square) each slide
- **High Resolution**: 1920x1080px (for zoom/quality)

### Format Requirements
- **Format**: PNG
- **DPI**: 300 (for quality)
- **Background**: White (#FFFFFF)
- **File Size**: < 5MB (LinkedIn limit)
- **Color Mode**: RGB

## Export Instructions

### Hero Post Image (Architecture)

1. **Source**: Use `../architecture/root_architecture_cost_compliance.png`
2. **Resize** to 1200x628px (1.91:1)
3. **Optimize**:
   - Compress PNG (use TinyPNG or similar)
   - Ensure file size < 5MB
   - Maintain 300 DPI

4. **Alternative**: Create from `../diagrams/root_architecture_a_c_focus.md`
   - Follow draw.io instructions
   - Export at 1200x628px
   - White background

### Metrics Post Image

1. **Source**: Use `../metrics/production_metrics_dashboard.png`
2. **Resize** to 1080x1080px (square)
3. **Optimize**:
   - Center dashboard in square frame
   - Add subtle border if needed
   - Compress PNG

4. **Alternative**: Create from `../diagrams/production_metrics_visualization.md`
   - Use dashboard style (3x2 grid)
   - Export at 1080x1080px
   - White background

### Risk Post Image

1. **Source**: Use `../risk/risk_mitigation_matrix.png`
2. **Resize** to 1200x628px (1.91:1)
3. **Optimize**:
   - Ensure two-column layout fits
   - Text readable at size
   - Compress PNG

4. **Alternative**: Create from `../diagrams/risk_mitigation_matrix.md`
   - Follow draw.io instructions
   - Export at 1200x628px
   - White background

## LinkedIn Post Templates

### Template 1: Architecture Post

```
🎯 Production AI Architecture: Cost-Aware + Compliance-Ready

[hero_post_image.png]

Key principles:
✅ Retrieval-first design (cost control)
✅ Bounded retries (predictable costs)
✅ Evaluation gates (quality assurance)
✅ Full audit trail (compliance)

Built for production, not demos.

#AI #MachineLearning #ProductionAI #CostOptimization
```

### Template 2: Metrics Post

```
📊 Production AI Metrics - Achieved Through Architecture

[metrics_post_image.png]

Results:
• 50% token reduction
• $3.50 per 1K requests
• <2% hallucination rate
• 92% evaluation pass rate

These metrics are enforced by design, not monitoring.

#AI #ProductionMetrics #CostOptimization
```

### Template 3: Risk Management Post

```
🛡️ Production AI Risks → Architectural Mitigations

[risk_post_image.png]

7 critical production risks addressed through architecture:
1. Hallucinations → Hard rejection gates
2. Cost explosion → Bounded retries
3. Audit failures → Structured outputs
...

Real production risks, not demo-level concerns.

#AI #RiskManagement #Compliance #ProductionAI
```

## Design Best Practices

### Text on Images
- **Minimal text**: Let the image speak
- **Large font**: 24pt minimum for readability
- **High contrast**: Dark text on white background
- **Key messages only**: Don't overcrowd

### Color Usage
- **Consistent palette**: Use enterprise colors
- **High contrast**: Ensure accessibility
- **Brand colors**: Primary blue (#1976D2), success green (#4CAF50)

### Layout
- **Rule of thirds**: Important elements at intersection points
- **White space**: Don't overcrowd
- **Visual hierarchy**: Most important element largest

## Optimization Tools

### Image Compression
- **TinyPNG**: https://tinypng.com
- **ImageOptim**: For Mac
- **Squoosh**: Google's compression tool

### Resizing
- **Photoshop**: Best quality
- **GIMP**: Free alternative
- **Online tools**: ResizeImage.net

### Format Conversion
- **PNG to JPG**: Only if file size critical (loses quality)
- **SVG to PNG**: For LinkedIn (SVG not supported)

## File Naming Convention

- Descriptive names: `hero_post_image.png`
- No spaces: Use underscores
- Lowercase: For consistency
- Include purpose: `_post_image` suffix

## Quality Checklist

Before posting:
- [ ] Correct aspect ratio (1.91:1 or square)
- [ ] File size < 5MB
- [ ] Text readable at LinkedIn size
- [ ] White background
- [ ] Colors match brand palette
- [ ] No pixelation or blur
- [ ] Professional appearance
- [ ] Optimized for mobile viewing

## Source Files

All LinkedIn images are derived from:
- `../architecture/` - Architecture diagrams
- `../metrics/` - Metrics visualizations
- `../risk/` - Risk matrices

See respective README.md files for export instructions.

