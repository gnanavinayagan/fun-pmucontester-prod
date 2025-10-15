# PMU Dashboard - Main Monitoring Interface

```
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│  ⚡ PMU Connection Tester                                    Connected: SHELBY        ● 🟢   │
├──────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                              │
│  ┌────────────────────────┐  ┌────────────────────────────────────────────────────────────┐ │
│  │ 📊 PMU Status & Config │  │ 📈 Real-time Data Visualization                            │ │
│  ├────────────────────────┤  ├────────────────────────────────────────────────────────────┤ │
│  │                        │  │                                                            │ │
│  │ PMU Name:    SHELBY    │  │           Frame Rate: 30 frames/second                    │ │
│  │ PMU ID:      2         │  │                                                            │ │
│  │ ─────────────────────  │  │  ┌──────────────────────────────────────────────────────┐ │ │
│  │                        │  │  │ 59.9732 Hz ─                                         │ │ │
│  │ Data Valid:       ✓    │  │  │ 59.9679 Hz ─      ╱‾╲    ╱‾╲                        │ │ │
│  │ PMU Sync:         ✓    │  │  │ 59.9626 Hz ─  ╱‾‾╯   ╲╱╯   ╲╱‾╲   ╱‾╲              │ │ │
│  │ PMU Error:        ✗    │  │  │ 59.9573 Hz ─╯                   ╲╱   ╲             │ │ │
│  │ Time Quality:  Good    │  │  │ 59.9520 Hz ────────────────────────────╲─────────── │ │ │
│  │                        │  │  └──────────────────────────────────────────────────────┘ │ │
│  │ ─────────────────────  │  │                                                            │ │
│  │                        │  │  ┌──────────────────────────────────────────────────────┐ │ │
│  │ Phasors:          5    │  │  │  180° ───────────────────────────────────────────────│ │ │
│  │ Analogs:          2    │  │  │   90° ═══════════════════════════════════════════════│ │ │
│  │ Digitals:         1    │  │  │    0° ───────────────────────────────────────────────│ │ │
│  │                        │  │  │  -90° ─────────────────────────────────────────────── │ │ │
│  │ ─────────────────────  │  │  │ -180° ───────────────────────────────────────────────│ │ │
│  │                        │  │  │                                          ┌─────────┐  │ │ │
│  │ Nominal Freq: 60 Hz    │  │  │                                          │ ─ 500kV1│  │ │ │
│  │                        │  │  │                                          │ ─ 500kV2│  │ │ │
│  │                        │  │  │                                          └─────────┘  │ │ │
│  │ Select Phasor:         │  │  └──────────────────────────────────────────────────────┘ │ │
│  │ ┌────────────────────┐ │  │                                                            │ │
│  │ │ V: 500 kV Bus 1  ▼ │ │  │  ┌──────────────────────────────────────────────────────┐ │ │
│  │ └────────────────────┘ │  │  │ Total frames: 2298        Frames/sec: 30.19          │ │ │
│  │                        │  │  │ Total bytes:  156488      Bit rate: 0.0157 Mbps      │ │ │
│  └────────────────────────┘  │  └──────────────────────────────────────────────────────┘ │ │
│                              └────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Layout Overview

### Header Bar (Top)
- **App Title:** ⚡ PMU Connection Tester
- **Connection Status:** Connected: SHELBY
- **Status Indicator:** 🟢 Green dot (connected)

### Two-Panel Layout

#### Left Panel (30% width)
**Title:** 📊 PMU Status & Config

**Sections:**
1. PMU Information
2. STAT Fields
3. Configuration Counts
4. Frequency Info
5. Phasor Selection

#### Right Panel (70% width)
**Title:** 📈 Real-time Data Visualization

**Sections:**
1. Frame Rate Display
2. Frequency Graph
3. Phasor Angle Graph
4. Legend
5. Statistics Bar

---

## Left Panel Details

### PMU Information
```
PMU Name:    SHELBY
PMU ID:      2
```
- **Display:** Label-value pairs
- **Font:** Monospace, 12px
- **Update:** Static (from configuration frame)

### STAT Fields
```
────────────────────────
Data Valid:       ✓
PMU Sync:         ✓
PMU Error:        ✗
Time Quality:  Good
```
- **Data Valid:** ✓ (green) or ✗ (red)
- **PMU Sync:** Synchronization status
- **PMU Error:** Error flag (✗ = no error)
- **Time Quality:** Good/Fair/Poor (color-coded)
- **Update:** Real-time with each data frame

### Configuration Counts
```
────────────────────────
Phasors:          5
Analogs:          2
Digitals:         1
```
- **Phasors:** Number of voltage/current measurements
- **Analogs:** Number of analog channels
- **Digitals:** Number of digital status words
- **Update:** From configuration frame

### Frequency Info
```
────────────────────────
Nominal Freq: 60 Hz
```
- **Display:** System nominal frequency
- **Update:** Static configuration

### Phasor Selection
```
Select Phasor:
┌────────────────────────┐
│ V: 500 kV Bus 1      ▼ │
└────────────────────────┘
```
- **Type:** Dropdown menu
- **Options:** All phasors from selected PMU
  - V: 500 kV Bus 1 (Voltage)
  - V: 500 kV Bus 2 (Voltage)
  - V: 230 kV Bus 3 (Voltage)
  - I: Line 1 Current (Current)
  - I: Line 2 Current (Current)
  - I: Transformer T1 (Current)
- **Action:** Updates phasor graph on selection

---

## Right Panel Details

### Frame Rate Display
```
Frame Rate: 30 frames/second
```
- **Position:** Top center
- **Font:** 12px monospace
- **Color:** Muted gray (#94a3b8)

### Frequency Graph (Top Graph)

```
┌──────────────────────────────────────────────────────┐
│ 59.9732 Hz ─                                         │
│ 59.9679 Hz ─      ╱‾╲    ╱‾╲                        │
│ 59.9626 Hz ─  ╱‾‾╯   ╲╱╯   ╲╱‾╲   ╱‾╲              │
│ 59.9573 Hz ─╯                   ╲╱   ╲             │
│ 59.9520 Hz ────────────────────────────╲─────────── │
└──────────────────────────────────────────────────────┘
```

**Features:**
- **Y-axis:** Frequency range (59.9520 - 59.9732 Hz)
- **X-axis:** Time (scrolling right to left)
- **Waveform:** Blue line (#3b82f6)
- **Grid:** Horizontal lines at each tick
- **Update:** Real-time, 30 fps
- **Data:** System frequency from PMU

**Y-axis Labels:**
- 59.9732 Hz (top)
- 59.9679 Hz
- 59.9626 Hz (center)
- 59.9573 Hz
- 59.9520 Hz (bottom)

### Phasor Angle Graph (Bottom Graph)

```
┌──────────────────────────────────────────────────────┐
│  180° ───────────────────────────────────────────────│
│   90° ═══════════════════════════════════════════════│ ← Bus 1 (Green)
│    0° ───────────────────────────────────────────────│
│  -90° ═══════════════════════════════════════────════│ ← Bus 2 (Red)
│ -180° ───────────────────────────────────────────────│
│                                          ┌─────────┐  │
│                                          │ ─ 500kV1│  │
│                                          │ ─ 500kV2│  │
│                                          └─────────┘  │
└──────────────────────────────────────────────────────┘
```

**Features:**
- **Y-axis:** Angle range (-180° to +180°)
- **X-axis:** Time (scrolling right to left)
- **Lines:** Multiple phasors
  - 500 kV Bus 1: Green (#22c55e), thick
  - 500 kV Bus 2: Red (#ef4444), thick
  - Additional buses: Various colors
- **Legend:** Top-right corner
- **Update:** Real-time, 30 fps
- **Data:** Phasor angles from PMU

**Y-axis Labels:**
- 180° (top)
- 90°
- 0° (center)
- -90°
- -180° (bottom)

**Legend:**
- Line color + name
- Positioned in top-right
- Translucent background

### Statistics Bar (Bottom)

```
┌──────────────────────────────────────────────────────┐
│ Total frames: 2298        Frames/sec: 30.19          │
│ Total bytes:  156488      Bit rate: 0.0157 Mbps      │
└──────────────────────────────────────────────────────┘
```

**Metrics:**
- **Total frames:** Cumulative frame count
- **Frames/sec:** Current frame rate (real-time)
- **Total bytes:** Cumulative byte count
- **Bit rate:** Data rate in Mbps
- **Update:** Real-time accumulation
- **Color:** Blue accent (#60a5fa) for values

---

## Color Scheme

### Backgrounds
- Main: #0f172a → #1e293b gradient
- Cards: #1e293b → #0f172a gradient
- Headers: #1e40af
- Graphs: #0f172a
- Stat box: #e8f4f8

### Borders
- Primary: #3b82f6 (blue)
- Secondary: #475569 (gray)

### Text
- Headers: #60a5fa (light blue)
- Labels: #94a3b8 (gray)
- Values: #e2e8f0 (light)
- Muted: #64748b (dark gray)

### Status Colors
- Valid/Good: #22c55e (green)
- Invalid/Error: #ef4444 (red)
- Warning: #eab308 (yellow)
- Info: #3b82f6 (blue)

### Graph Colors
- Frequency line: #3b82f6 (blue)
- Phasor 1: #22c55e (green)
- Phasor 2: #ef4444 (red)
- Phasor 3: #5bc0de (cyan)
- Grid lines: #1e293b

---

## Data Flow

### Initialization
1. Connect to PMU (via setup screen)
2. Request configuration frame
3. Parse PMU info (name, ID, phasor count)
4. Populate left panel with config data
5. Initialize graphs

### Real-time Updates (30 fps)
1. Receive data frame from PMU
2. Parse STAT word
3. Update STAT fields (left panel)
4. Extract frequency value
5. Append to frequency graph
6. Extract phasor angles
7. Update phasor graph
8. Increment frame counters
9. Update statistics bar

### User Interactions
- **Phasor dropdown:** Change displayed phasor
- **Graph zoom:** Mouse wheel (future)
- **Pause/Resume:** Space bar (future)
- **Export data:** Ctrl+E (future)

---

## Performance Considerations

### Graph Rendering
- **Frame rate:** 30 fps (configurable)
- **Data points:** Limited to screen width
- **Optimization:** Circular buffer for graph data
- **Rendering:** Canvas or SVG with animation frame

### Memory Management
- **Frame buffer:** Keep last 1000 frames
- **Statistics:** Running totals, not stored frames
- **Graph data:** Sliding window of visible points

### Network
- **Protocol:** TCP/UDP streaming
- **Bandwidth:** ~0.02 Mbps typical
- **Latency:** < 50ms preferred
- **Buffer:** Handle network jitter

---

## Accessibility

### Keyboard Navigation
- **Tab:** Move between panels
- **Arrow keys:** Navigate within lists/dropdowns
- **Space:** Toggle selection
- **Enter:** Activate button
- **Esc:** Close modal/cancel

### Screen Readers
- ARIA labels on all interactive elements
- Status announcements for connection changes
- Graph descriptions (audio cues for trends)
- Value readouts for current measurements

### High Contrast Mode
- Support system high contrast settings
- Ensure 4.5:1 contrast ratio minimum
- Bold focus indicators

---

## Error States

### Connection Lost
```
┌────────────────────────────────────────┐
│ ⚠️  Connection Lost                     │
│                                        │
│ Lost connection to PMU at:             │
│ SHELBY (127.0.0.1:5000)                │
│                                        │
│ [ Reconnect ]  [ Change Settings ]     │
└────────────────────────────────────────┘
```

### Invalid Data
- STAT fields turn red
- Error icon appears
- Graphs pause/freeze
- Status bar shows "Data Invalid"

### Timeout
```
┌────────────────────────────────────────┐
│ ⏱️  Data Timeout                        │
│                                        │
│ No data received for 5 seconds         │
│                                        │
│ [ Wait ]  [ Reconnect ]  [ Cancel ]    │
└────────────────────────────────────────┘
```

---

## Responsive Behavior

### Window Resize
- Left panel: Fixed width (350px minimum)
- Right panel: Flexible width
- Graphs: Scale horizontally
- Minimum window: 1024x768

### Panel Collapse (Future)
- Left panel can collapse to icons
- More space for graphs
- Toggle button on panel edge

---

**File:** pmu_dashboard.svg
**Purpose:** Main monitoring and visualization interface
**Previous Screen:** Connection setup
**Next Screen:** N/A (main screen)
