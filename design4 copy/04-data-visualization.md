```
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│  Data Visualization                                                                          │
├──────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                              │
│  Configured frame rate: 30 frames/second                                                     │
│                                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │  Frequency Monitor (Hz)                                                                │  │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                                        │  │
│  │  59.9732 ─                                                                             │  │
│  │  59.9679 ─                  ╱╲                                                         │  │
│  │  59.9626 ─               ╱╲╱  ╲  ╱╲                                                    │  │
│  │  59.9573 ─            ╱╲╱       ╲╱  ╲╱╲                                                │  │
│  │  59.9520 ─────────╱╲╱────────────────────╲╱╲─────────────────────────────────          │  │
│  │                                                                                        │  │
│  │  [Blue waveform scrolling right to left continuously]                                  │  │
│  │                                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │  Phasor Angles (Degrees)                                                               │  │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤  │
│  │                                           ┌──────────────────────┐                     │  │
│  │   180 ─  ──────────────────────────────── │ ─ 500 kV Bus 1       │                     │  │
│  │                                           │ ─ 500 kV Bus 2       │                     │  │
│  │    90 ─  ──────────────────────────────── │ ─ Cordova            │                     │  │
│  │                                           │ ─ Dell               │                     │  │
│  │     0 ─                                   │ ─ Lagoon Creek       │                     │  │
│  │                                           └──────────────────────┘                     │  │
│  │   -90 ─  ────────────────────────────────────────────────────────────────────────────  │  │
│  │                                                                                        │  │
│  │  -180 ─  ────────────────────────────────────────────────────────────────────────────  │  │
│  │                                                                                        │  │
│  │  [5 colored horizontal lines representing phasor angles over time]                     │  │
│  │  Green line at ~90° (500 kV Bus 1)                                                     │  │
│  │  Red, Blue, Cyan, Purple lines at ~-90° (other phasors)                                │  │
│  │                                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                              │
│  ┌────────┬────────────┬────────────┬─────────────────────┐                                  │
│  │  📊    │  ⚙️         │  📝        │  🔷                 │                                  │
│  │  Graph │  Settings  │  Messages  │  Protocol Specific  │                                  │
│  └────────┴────────────┴────────────┴─────────────────────┘                                  │
│  [Active: Graph (white background, blue border)]                                             │
│                                                                                              │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

# Panel 4: Data Visualization

## Overview
- **Type:** Graphing panel with tabs
- **Position:** Center/right side (75% width)
- **Height:** Spans middle-lower section
- **Background:** White (#FFFFFF)

## Header

### Title
- **Text:** "Configured frame rate: 30 frames/second"
- **Alignment:** Centered
- **Font:** Segoe UI, 14px, bold
- **Color:** Blue (#4A90E2)
- **Dynamic:** Updates based on actual frame rate received

## Graph 1: Frequency Monitor

### Layout
- **Height:** ~35% of panel
- **Type:** Real-time line chart
- **Background:** White
- **Border:** 1px solid #D0D0D0
- **Grid:** Light gray horizontal lines (#F0F0F0)

### Y-Axis

#### Scale
- **Range:** Dynamic (typically 59.95 - 60.05 Hz for 60Hz systems)
- **Example Range:** 59.9520 - 59.9732 Hz
- **Ticks:** 5 major tick marks
- **Position:** Left side

#### Tick Values (Example)
- 59.9732 Hz
- 59.9679 Hz
- 59.9626 Hz
- 59.9573 Hz
- 59.9520 Hz

#### Styling
- **Font:** Segoe UI, 10-11px
- **Color:** Dark gray (#666)
- **Alignment:** Right-aligned to axis

### X-Axis (Time)
- **Labels:** Typically hidden or minimal
- **Direction:** Right to left scrolling
- **Duration:** Last N seconds visible (e.g., 30-60 seconds)

### Plot Line

#### Frequency Waveform
- **Color:** Blue (#2C7BE5)
- **Line Width:** 2-3px
- **Style:** Solid, continuous
- **Anti-aliasing:** Enabled for smooth curves
- **Pattern:** Oscillating around nominal 60 Hz

#### Animation
- **Scroll Direction:** Right to left
- **Update Rate:** 30 Hz (30 times per second)
- **Data Points:** One per frame
- **Buffer:** Circular buffer for historical data

### Visual Features
- **Grid Lines:** Horizontal only, aligned with Y-axis ticks
- **Border:** 1px frame around graph area
- **Padding:** 10px inside container

## Graph 2: Phasor Angles

### Layout
- **Height:** ~45% of panel (larger than frequency graph)
- **Type:** Multi-line time series chart
- **Background:** White
- **Border:** 1px solid #D0D0D0
- **Grid:** Light gray horizontal lines (#F0F0F0)

### Y-Axis

#### Scale
- **Range:** -180° to +180°
- **Ticks:** 5 major tick marks
- **Position:** Left side

#### Tick Values
- +180°
- +90°
- 0°
- -90°
- -180°

#### Styling
- **Font:** Segoe UI, 10-11px
- **Color:** Dark gray (#666)
- **Alignment:** Right-aligned to axis

### X-Axis (Time)
- **Labels:** Typically hidden or minimal
- **Direction:** Scrolling right to left
- **Duration:** Last N seconds visible

### Plot Lines (Multiple Phasors)

#### Phasor Line 1: 500 kV Bus 1
- **Color:** Green (#5CB85C)
- **Line Width:** 3px (thick)
- **Typical Position:** ~90° (near-horizontal at top)
- **Pattern:** Relatively stable with small oscillations

#### Phasor Line 2: 500 kV Bus 2
- **Color:** Red (#D9534F)
- **Line Width:** 3px (thick)
- **Typical Position:** ~-90° (near-horizontal at bottom)
- **Pattern:** Relatively stable with small oscillations

#### Phasor Line 3: Cordova
- **Color:** Blue (#5BC0DE)
- **Line Width:** 2px (thin)
- **Typical Position:** ~-90° (near-horizontal at bottom)
- **Pattern:** Stable, tracking with other lines

#### Phasor Line 4: Dell
- **Color:** Cyan (#00BCD4)
- **Line Width:** 2px (thin)
- **Typical Position:** ~-90° (near-horizontal at bottom)
- **Pattern:** Stable, tracking with other lines

#### Phasor Line 5: Lagoon Creek
- **Color:** Purple (#9C27B0)
- **Line Width:** 2px (thin)
- **Typical Position:** ~-90° (near-horizontal at bottom)
- **Pattern:** Stable, tracking with other lines

### Legend Box

#### Position
- **Location:** Top-right corner of graph
- **Background:** White with transparency
- **Border:** 1px solid #CCC
- **Border Radius:** 4px

#### Content
- **List:** All 5 phasor names with color-coded line samples
- **Format:** `─ Phasor Name`
- **Font:** Segoe UI, 10px
- **Spacing:** 4-6px between entries

**Legend Items:**
```
─ 500 kV Bus 1       (green line)
─ 500 kV Bus 2       (red line)
─ Cordova            (blue line)
─ Dell               (cyan line)
─ Lagoon Creek       (purple line)
```

### Animation
- **Scroll Direction:** Right to left
- **Update Rate:** 30 Hz (30 times per second)
- **Simultaneous:** All lines update together
- **Smoothing:** Anti-aliased rendering

## Tab Navigation Bar

### Position
- **Location:** Below both graphs
- **Height:** 35-40px
- **Full Width:** Spans entire panel

### Tab Configuration

#### Tab 1: Graph (Active)
- **Icon:** 📊 Chart icon
- **Text:** Graph
- **Background:** White
- **Border:** 2px blue (#4A90E2) on top
- **Font:** Segoe UI, 11-12px, bold

#### Tab 2: Settings
- **Icon:** ⚙️ Gear icon
- **Text:** Settings
- **Background:** Light gray (#F9F9F9)
- **Border:** 1px gray (#CCC)
- **Font:** Segoe UI, 11-12px, regular

#### Tab 3: Messages
- **Icon:** 📝 Document icon
- **Text:** Messages
- **Background:** Light gray (#F9F9F9)
- **Border:** 1px gray (#CCC)
- **Font:** Segoe UI, 11-12px, regular

#### Tab 4: Protocol Specific
- **Icon:** 🔷 Diamond icon
- **Text:** Protocol Specific
- **Background:** Light gray (#F9F9F9)
- **Border:** 1px gray (#CCC)
- **Font:** Segoe UI, 11-12px, regular

### Tab Behavior
- **Hover:** Slight background color change (#F5F5F5)
- **Active:** White background, blue top border, elevated appearance
- **Click:** Switch panel content to selected tab view

## Visual Styling

### Graphs
- **Background:** Pure white (#FFFFFF)
- **Grid Lines:** Very light gray (#F0F0F0)
- **Axis Lines:** Medium gray (#999)
- **Border:** 1px solid #D0D0D0
- **Shadow:** Subtle drop shadow (0 1px 3px rgba(0,0,0,0.1))

### Colors
- **Frequency Line:** Blue (#2C7BE5)
- **Phasor Lines:** Green, Red, Light Blue, Cyan, Purple
- **Background:** White
- **Grid:** Light gray (#F0F0F0)
- **Text:** Dark gray (#666)

### Typography
- **Graph Title:** Segoe UI, 14px, bold
- **Axis Labels:** Segoe UI, 10-11px, regular
- **Legend:** Segoe UI, 10px, regular
- **Tab Text:** Segoe UI, 11-12px, regular/bold

### Spacing
- **Graph Spacing:** 10-15px between frequency and phasor graphs
- **Padding:** 10px inside graph containers
- **Tab Spacing:** No gap between tabs
- **Panel Padding:** 10-15px around entire panel

## Performance Considerations

### Rendering
- **Technology:** GDI+, WPF, or HTML5 Canvas
- **Hardware Acceleration:** Recommended for smooth 30 Hz updates
- **Buffer Management:** Circular buffer for historical data
- **Optimization:** Limited data points based on screen width

### Update Strategy
- **Rate:** 30 Hz (synchronized with frame rate)
- **Smoothing:** Optional interpolation for smoother appearance
- **Throttling:** May reduce rate if CPU/GPU overloaded

## Data Display Modes

### Graph Tab (Current)
- Displays real-time frequency and phasor angle plots
- Continuously scrolling visualization

### Settings Tab
- Configuration options for graphs
- Color selection, line thickness
- Time window duration
- Y-axis scale adjustments

### Messages Tab
- Log of protocol messages
- Configuration frames
- Command frames
- Error messages

### Protocol Specific Tab
- Detailed protocol information
- Frame statistics
- Protocol-specific flags and data
