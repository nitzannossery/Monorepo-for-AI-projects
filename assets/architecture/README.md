# Architecture Diagrams

System architecture diagrams emphasizing cost-aware and compliance-ready design.

## Files

- `root_architecture_cost_compliance.png` - High-resolution PNG for presentations
- `root_architecture_cost_compliance.svg` - Scalable SVG for GitHub README

## What It Represents

This diagram shows the complete production AI architecture with focus on:
- **Cost Control**: Retrieval-first design, bounded retries, evaluation gates
- **Compliance**: Evidence-based responses, audit trails, deterministic evaluation
- **Agentic Orchestration**: Multi-agent system with specialized roles

## When to Use

### GitHub README
- **File**: `root_architecture_cost_compliance.svg`
- **Location**: Main README.md, "Architecture Highlights" section
- **Size**: 1200px width (auto-scales)
- **Format**: SVG for scalability

### LinkedIn Posts
- **File**: `root_architecture_cost_compliance.png`
- **Use Case**: Hero image for architecture-focused posts
- **Size**: 1200x628px (1.91:1 aspect ratio)
- **Format**: PNG, 300 DPI

### Presentations
- **File**: `root_architecture_cost_compliance.png`
- **Use Case**: Architecture overview slide
- **Size**: 1920x1080px (full-screen)
- **Format**: PNG, 300 DPI

## Export Instructions

### From draw.io

1. **Open**: `../diagrams/root_architecture_a_c_focus.md` for specifications
2. **Create diagram** in draw.io following the specifications
3. **Export Settings**:
   - **Format**: PNG or SVG
   - **Resolution**: 300 DPI (for PNG)
   - **Background**: White (#FFFFFF)
   - **Border**: None
   - **Transparent**: No (for LinkedIn), Yes (for GitHub if preferred)

4. **PNG Export**:
   - Size: 1200x628px (LinkedIn) or 1920x1080px (presentations)
   - Quality: Maximum
   - Format: PNG-24

5. **SVG Export**:
   - Size: 1200px width (auto-height)
   - Format: SVG
   - Embed fonts: Yes

### Key Elements to Include

- **6 Layers**: User → Orchestration → Retrieval → Agents → Evaluation → Storage
- **Cost Control Indicators**: Retrieval-first, bounded retries, evaluation gates
- **Compliance Indicators**: Audit trail, evidence-based, deterministic evaluation
- **Color Coding**: Follow color scheme from specifications
- **Annotations**: Include layer annotations for clarity

## Design Checklist

- [ ] All 6 layers clearly visible
- [ ] Cost control elements highlighted (retrieval-first, bounded retries)
- [ ] Compliance elements highlighted (audit trail, evidence-based)
- [ ] Arrows show clear flow (thick for main flow, dashed for retry/error)
- [ ] Text is readable at 1200px width
- [ ] Colors match enterprise palette
- [ ] No overlapping elements
- [ ] Legend or annotations included

## Alternative Formats

For different use cases:
- **PDF**: Export as PDF for print documentation
- **PNG (transparent)**: For overlaying on colored backgrounds
- **JPG**: Only if file size is critical (not recommended, loses quality)

## File Naming

- Use descriptive names: `root_architecture_cost_compliance`
- No spaces, lowercase with underscores
- Include format extension: `.png`, `.svg`

## Source Reference

See `../diagrams/root_architecture_a_c_focus.md` for complete specifications including:
- Node definitions
- Edge connections
- Color scheme
- Layout instructions
- Annotations

