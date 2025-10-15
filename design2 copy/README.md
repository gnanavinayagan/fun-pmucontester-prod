# PMU Tester Design 2 - Terminal/CLI Style Mockups

This folder contains KAPI-inspired terminal-style mockups for the PMU Connection Tester.

## Design Philosophy

Inspired by the KAPI welcome interface, these mockups feature:
- **Dark terminal aesthetic** with gradient backgrounds
- **Monospace fonts** for technical authenticity
- **Border-box card layouts** with rounded corners
- **Blue accent colors** (#3b82f6) for interactive elements
- **Status indicators** with color coding (green/red/yellow)
- **Minimal, focused UI** with clear visual hierarchy

## Color Scheme

### Background
- Primary Dark: `#0f172a`
- Secondary Dark: `#1e293b`
- Gradient: Dark blue gradient from `#0f172a` to `#1e293b`

### Accents
- Primary Blue: `#3b82f6`
- Light Blue: `#60a5fa`
- Hover Blue: `#2563eb`

### Status Colors
- Success/Valid: `#22c55e` (Green)
- Error/Invalid: `#ef4444` (Red)
- Warning: `#eab308` (Yellow)

### Text
- Primary Text: `#e2e8f0`
- Secondary Text: `#94a3b8`
- Muted Text: `#64748b`
- Borders: `#475569`

## Files

### 1. pmu_welcome.svg
**Purpose:** Initial welcome screen for PMU Tester setup
**Key Features:**
- Friendly greeting with emoji
- Single input field for IP address
- Clean, focused design
- "Press Enter to continue" hint

### 2. pmu_connection_setup.svg
**Purpose:** Connection configuration interface
**Key Features:**
- Connection type selection (TCP/UDP radio buttons)
- Host IP input field
- Remote Port input field
- Protocol dropdown
- Connect/Cancel action buttons
- Connection status indicator

### 3. pmu_dashboard.svg
**Purpose:** Main monitoring dashboard
**Key Features:**
- Left panel: PMU status and configuration
  - PMU info (Name, ID)
  - STAT fields (Data Valid, Sync, Error, Time Quality)
  - Configuration counts (Phasors, Analogs, Digitals)
  - Phasor selection dropdown
- Right panel: Real-time visualization
  - Frequency graph with waveform
  - Phasor angle graph with multiple traces
  - Legend for graph traces
  - Status bar with frame statistics
- Header bar with connection status

## Typography

- **Font Family:** Monospace (system default)
- **Sizes:**
  - Headers: 18-20px, bold
  - Subheaders: 14px, bold
  - Body: 12px
  - Small/Status: 10-11px

## Layout Principles

1. **Card-based design:** Each major section in a bordered card with rounded corners
2. **Header bars:** Blue gradient headers for each card with title
3. **Consistent spacing:** 20px margins, 40px padding within cards
4. **Visual separation:** Horizontal lines to separate sections
5. **Status indicators:** Colored circles/checkmarks for quick status recognition

## Interactive Elements

### Buttons
- Primary: Blue gradient (`#3b82f6` → `#2563eb`)
- Secondary: Dark background with border (`#0f172a` + `#475569` border)
- Hover: Slightly lighter shade

### Input Fields
- Background: `#0f172a`
- Border: `#475569` (2px)
- Focus: Blue border (`#3b82f6`)
- Placeholder: `#64748b`

### Dropdowns
- Same as input fields
- Arrow indicator on right side

### Radio Buttons
- Selected: Filled blue circle
- Unselected: Hollow circle with border

## Graph Styling

- **Background:** `#0f172a`
- **Grid lines:** `#1e293b`
- **Data lines:**
  - Frequency: `#3b82f6` (blue)
  - Phasor 1: `#22c55e` (green)
  - Phasor 2: `#ef4444` (red)
- **Line width:** 3px for visibility
- **Y-axis labels:** Monospace, `#64748b`

## Usage Notes

These designs emphasize:
- **Clarity:** High contrast for readability
- **Focus:** Minimal distractions, essential info only
- **Professional:** Terminal aesthetic for technical users
- **Status awareness:** Clear visual feedback on connection and data quality
- **Real-time monitoring:** Graphs update live with PMU data

## Responsive Considerations

While these are fixed-size SVGs, the design principles support:
- Scalable vector graphics (SVG)
- Flexible card layouts
- Modular components

## Next Steps

To implement these designs:
1. Convert SVG mockups to HTML/CSS/React components
2. Add interactivity (button clicks, input handling)
3. Integrate with PMU data backend
4. Implement real-time graph updates
5. Add responsive breakpoints for mobile/tablet

---

*Design inspired by KAPI CLI interface - Modern terminal aesthetic for technical applications*
