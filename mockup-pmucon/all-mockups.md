```
┌───────────────────────────────────────────────────────────────┐
│  PMU Connection Tester                                        │
│  File  Help                                                   │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────┬────────────────────────────────────┐ │
│  │  🌐 Connection    ▼ │  Protocol                          │ │
│  │     Parameters      │  Default IP Stack: IPv6            │ │
│  │                     │                                    │ │
│  │  ┌───┬───┬────┬───┐ │  Device ID: [  235  ]              │ │
│  │  │Tcp│Udp│Ser │Fil│ │                                    │ │
│  │  └───┴───┴────┴───┘ │  ┌──────────────────────────────┐  │ │
│  │                     │  │ 📋 Request Config Frame      │  │ │
│  │  Local: [ 8800 ]    │  └──────────────────────────────┘  │ │
│  │  Host:  [127.0.0.1] │                                    │ │
│  │  Remote:[ 5000 ]    │  ┌─────────────┬────────────────┐  │ │
│  │                     │  │ ▶️ Turn ON  │ ⏹️ Turn OFF    │   │ │
│  │  Protocol:          │  │    Data     │    Data        │  │ │
│  │  [IEEE C37.118  ▼]  │  └─────────────┴────────────────┘  │ │
│  │                     │                                    │ │
│  │  [Connect][Disconn] │                                    │ │
│  └─────────────────────┴────────────────────────────────────┘ │
│                                                               │
│  ┌───────────────┬──────────────────────────────────────────┐ │
│  │  PMU Config   │  Frame rate: 30 frames/sec               │ │
│  │               │                                          │ │
│  │  PMU Name:    │  ┌────────────────────────────────────┐  │ │
│  │  [SHELBY   ▼] │  │ Frequency Monitor (Hz)             │  │ │
│  │               │  │ 59.9732 ─                          │  │ │
│  │  Phasor:      │  │ 59.9679 ─      ╱╲                  │  │ │
│  │  [500kV B1 ▼] │  │ 59.9626 ─   ╱╲╱  ╲  ╱╲             │  │ │
│  │               │  │ 59.9573 ─╱╲╱      ╲╱  ╲╱╲          │  │ │
│  │  ┌──────────┐ │  │ 59.9520 ─────────────────          │  │ │
│  │  │PMU STAT  │ │  └────────────────────────────────────┘  │ │
│  │  │          │ │                                          │ │
│  │  │PMU:SHELBY│ │  ┌────────────────────────────────────┐  │ │
│  │  │ID: 2     │ │  │ Phasor Angles (Degrees)            │  │ │
│  │  │          │ │  │  180 ─ ──────────────────────────  │  │ │
│  │  │Valid:  ✓ │ │  │   90 ─ ──────────────────────────  │  │ │
│  │  │Sync:   ✓ │ │  │    0 ─      ┌──────────────────┐   │  │ │
│  │  │Error:  ✗ │ │  │  -90 ─ ─────│ ─ 500 kV Bus 1   │   │  │ │
│  │  │Qual: Good│ │  │ -180 ─ ─────│ ─ 500 kV Bus 2   │   │  │ │
│  │  │Sort: Time│ │  │             │ ─ Cordova        │   │  │ │
│  │  │Trig:  No │ │  │             │ ─ Dell           │   │  │ │
│  │  │Cfg:   No │ │  │             │ ─ Lagoon Creek   │   │  │ │
│  │  │          │ │  │             └──────────────────┘   │  │ │
│  │  │Phas:   5 │ │  └────────────────────────────────────┘  │ │
│  │  │Analog: 2 │ │                                          │ │
│  │  │Digit:  1 │ │  ┌────┬──────┬────────┬────────────┐     │ │
│  │  │          │ │  │📊  │⚙️    │📝      │🔷           │     │ │
│  │  │Freq:60Hz │ │  │Grph│Set   │Msg     │Protocol    │     │ │
│  │  └──────────┘ │  └────┴──────┴────────┴────────────┘     │ │
│  └───────────────┴──────────────────────────────────────────┘ │
│                                                               │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  ⚙️ Real-time Frame Detail                             ▼ │ │
│  │  ┌─────────────────────┬──────────────────────────────┐  │ │
│  │  │  Frame Information  │  Raw Frame Data              │  │ │
│  │  │                     │                              │  │ │
│  │  │  Type:  DataFrame   │  ┌────────────────────────┐  │  │ │
│  │  │  Time:  2022-10-11  │  │ AA 01 00 44 00 BB 63   │  │  │ │
│  │  │         21:26:21.30 │  │ 45 DF 7D 00 4C CC CD   │  │  │ │
│  │  │  Freq:  59.9630 Hz  │  │ 80 00 48 92 4C 3B BF   │  │  │ │
│  │  │  Angle: -73.5167°   │  │ A4 3C ED 48 91 D0 B5   │  │  │ │
│  │  │  Mag:   299.6178 kV │  │ BF A4 2D C7 43 5F A9   │  │  │ │
│  │  │         (518.9533)  │  │ 64 3F D9 08 07 43 F5   │  │  │ │
│  │  │  Display:           │  │ F3 83 3C ED 88 88 DF   │  │  │ │
│  │  │  [Hexadecimal   ▼]  │  │ C0 00 FF C0 00 00 42   │  │  │ │
│  │  │                     │  │ 6F DA 1D BB 19 99 9A   │  │  │ │
│  │  │                     │  │ 00 00 D9 34            │  │  │ │
│  │  │                     │  └────────────────────────┘  │  │ │
│  │  └─────────────────────┴──────────────────────────────┘  │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                               │
│  Total frames: 2298  │  FPS: 30.1986  │  Bytes: 156488  │ …   │
└───────────────────────────────────────────────────────────────┘
```

# PMU Connection Tester - Overall Layout

## Window Structure
- **Total Panels:** 5 main panels plus status bar
- **Layout:** Responsive grid layout with collapsible panels
- **Dimensions:** Minimum 1100px × 750px

## Panel Arrangement

### Top Row (40/60 Split)
- **Left (40%):** Connection Parameters (Panel 1) - Collapsible
- **Right (60%):** Protocol Configuration (Panel 2)

### Middle Row (25/75 Split)
- **Left (25%):** PMU Configuration (Panel 3)
- **Right (75%):** Data Visualization with graphs (Panel 4)

### Bottom Row (Full Width)
- **Full Width:** Real-time Frame Detail (Panel 5) - Collapsible

### Status Bar
- **Position:** Bottom of window
- **Display:** Statistics and performance metrics
```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  PMU Connection Tester                                                          │
│  File  Help                                                                     │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌────────────────────────────────────┬──────────────────────────────────────┐  │
│  │                                    │                                      │  │
│  │  Panel 1:                          │  Panel 2:                            │  │
│  │  Connection Parameters             │  Protocol Configuration              │  │
│  │  (40% width)                       │  (60% width)                         │  │
│  │                                    │                                      │  │
│  └────────────────────────────────────┴──────────────────────────────────────┘  │
│                                                                                 │
│  ┌────────────────────┬──────────────────────────────────────────────────────┐  │
│  │                    │                                                      │  │
│  │  Panel 3:          │  Panel 4:                                            │  │
│  │  PMU               │  Data Visualization                                  │  │
│  │  Configuration     │  (Frequency & Phasor Graphs)                         │  │
│  │  (25% width)       │  (75% width)                                         │  │
│  │                    │                                                      │  │
│  │                    │                                                      │  │
│  │                    │                                                      │  │
│  └────────────────────┴──────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                           │  │
│  │  Panel 5: Real-time Frame Detail                                          │  │
│  │  (Full width - Collapsible)                                               │  │
│  │                                                                           │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  Status Bar: Performance Metrics (Total frames | Frames/sec | Bytes | etc.)     │
└─────────────────────────────────────────────────────────────────────────────────┘
```

# PMU Connection Tester - Panel Names Layout

## Panel Overview

### Top Row (40/60 Split)
- **Panel 1:** Connection Parameters (40% width)
- **Panel 2:** Protocol Configuration (60% width)

### Middle Row (25/75 Split)
- **Panel 3:** PMU Configuration (25% width)
- **Panel 4:** Data Visualization (75% width)

### Bottom Row (Full Width)
- **Panel 5:** Real-time Frame Detail (Full width, collapsible)

### Status Bar
- **Performance Metrics** (Full width, bottom)
```
┌────────────────────────────────────────────────────────────┐
│  🌐 Connection Parameters                                ▼ │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  ┌─────┬─────┬────────┬──────┐                             │
│  │ Tcp │ Udp │ Serial │ File │                             │
│  └─────┴─────┴────────┴──────┘                             │
│  [Active Tab: Tcp - highlighted with blue underline]       │
│                                                            │
│  Local Port:                                               │
│  ┌──────────────────────────────────────────────────┐      │
│  │ 8800                                             │      │
│  └──────────────────────────────────────────────────┘      │
│                                                            │
│  Host IP (PMU):                                            │
│  ┌──────────────────────────────────────────────────┐      │
│  │ 127.0.0.1                                        │      │
│  └──────────────────────────────────────────────────┘      │
│                                                            │
│  Remote Port (PMU):                                        │
│  ┌──────────────────────────────────────────────────┐      │
│  │ 5000                                             │      │
│  └──────────────────────────────────────────────────┘      │
│                                                            │
│  Protocol:                                                 │
│  ┌──────────────────────────────────────────────────┐      │
│  │ IEEE C37.118.2-2011                            ▼ │      │
│  └──────────────────────────────────────────────────┘      │
│                                                            │
│  Protocol Options:                                         │
│    • IEEE C37.118.2-2011 (Synchrophasor)                   │
│    • IEEE C37.118-2005 (Legacy Synchrophasor)              │
│    • IEC 61850-90-5 (GOOSE/Sampled Values)                 │
│    • DNP3 (Distributed Network Protocol)                   │
│    • Modbus TCP                                            │
│    • BPA PDCstream                                         │
│    • SEL Fast Message                                      │
│                                                            │
│  ┌────────────────────┐  ┌──────────────────────────┐      │
│  │     Connect        │  │      Disconnect          │      │
│  │  (Green #5CB85C)   │  │     (Red #D9534F)        │      │
│  └────────────────────┘  └──────────────────────────┘      │
│  [Connect shown when disconnected, Disconnect when active] │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

# Panel 1: Connection Parameters

## Overview
- **Type:** Collapsible panel
- **Icon:** 🌐 Globe icon
- **Position:** Top left (40% width)
- **State:** Expandable/collapsible with ▼/▶ indicator

## Tab Navigation
- **Tcp** - Selected/Active (white background, blue border)
- **Udp** - Inactive (gray background)
- **Serial** - Inactive (gray background)
- **File** - Inactive (gray background)

## TCP Configuration Fields

### Local Port
- **Label:** Local Port
- **Input Type:** Text field
- **Default Value:** 8800
- **Width:** Full panel width
- **Background:** White (#FFFFFF)
- **Border:** 1px #999999

### Host IP (PMU)
- **Label:** Host IP (PMU)
- **Input Type:** Text field
- **Default Value:** 127.0.0.1
- **Width:** Full panel width
- **Validation:** IPv4/IPv6 address format

### Remote Port (PMU)
- **Label:** Remote Port (PMU)
- **Input Type:** Text field
- **Default Value:** 5000
- **Width:** Full panel width
- **Validation:** Port number (1-65535)

## Protocol Selection

### Protocol Dropdown
- **Width:** Full panel width
- **Default:** IEEE C37.118.2-2011
- **Options:**
  1. IEEE C37.118.2-2011 (Synchrophasor)
  2. IEEE C37.118-2005 (Legacy Synchrophasor)
  3. IEC 61850-90-5 (GOOSE/Sampled Values)
  4. DNP3 (Distributed Network Protocol)
  5. Modbus TCP
  6. BPA PDCstream
  7. SEL Fast Message

## Connection Controls

### Connect Button
- **Text:** Connect
- **Color:** Green (#5CB85C)
- **Gradient:** #6EC96E → #4CAE4C
- **Text Color:** White
- **State:** Visible when disconnected
- **Action:** Initiate connection to PMU

### Disconnect Button
- **Text:** Disconnect
- **Color:** Red (#D9534F)
- **Gradient:** #E66E6E → #D9534F
- **Text Color:** White
- **State:** Visible when connected
- **Action:** Terminate connection to PMU

## Visual Styling

### Input Fields
- **Background:** White
- **Border:** 1px solid #999
- **Border Radius:** 3-4px
- **Padding:** 4-6px
- **Font:** Segoe UI, 11-12px
- **Focus State:** Blue border (#4A90E2)

### Buttons
- **Height:** 35-40px
- **Border Radius:** 4px
- **Padding:** 8-12px vertical, 12-16px horizontal
- **Font:** Segoe UI, 11-12px, bold
- **Hover:** Slightly darker gradient
- **Active:** Inset shadow effect

### Spacing
- **Panel Padding:** 10-15px
- **Field Spacing:** 8-12px vertical
- **Label-Input Gap:** 6-8px
- **Button Gap:** 8-10px horizontal
```
┌────────────────────────────────────────────────────────────┐
│  Protocol                                                  │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  Default System IP Stack: IPv6                             │
│                                                            │
│  Device ID Code:                                           │
│  ┌─────────────────┐                                       │
│  │      235        │                                       │
│  └─────────────────┘                                       │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │          📋  Request Configuration Frame             │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                            │
│  ┌────────────────────────┐  ┌─────────────────────────┐   │
│  │   ▶️  Turn ON Data     │  │   ⏹️  Turn OFF Data     │   │
│  └────────────────────────┘  └─────────────────────────┘   │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

# Panel 2: Protocol Configuration

## Overview
- **Type:** Standard panel (non-collapsible)
- **Position:** Top right (60% width)
- **Background:** White (#FFFFFF)
- **Border:** 1px solid #B0B0B0

## Header Information

### System IP Stack
- **Label:** Default System IP Stack
- **Value:** IPv6 (or IPv4 based on system)
- **Display:** Read-only informational text
- **Color:** Dark gray (#666)
- **Font:** Segoe UI, 11px

## Configuration Fields

### Device ID Code
- **Label:** Device ID Code
- **Input Type:** Text field (numeric)
- **Default Value:** 235
- **Width:** ~200px (centered or left-aligned)
- **Background:** White
- **Border:** 1px solid #999
- **Validation:** Numeric only, typically 0-65535
- **Purpose:** Identifies the device/PMU on the network

## Control Buttons

### Row 1: Configuration Request Button

#### Request Configuration Frame
- **Position:** Top row, full width
- **Text:** 📋 Request Configuration Frame
- **Icon:** 📋 (clipboard/document icon)
- **Background:** Blue (#4A90E2)
- **Text Color:** White
- **Width:** 100% of panel width
- **Height:** 45px
- **Border Radius:** 4px
- **Font:** Segoe UI, 11-12px, bold

**Function:**
- Sends CFG-2 frame request to PMU
- Retrieves PMU configuration data
- Populates PMU Name dropdown in Panel 3
- Returns phasor, analog, and digital channel info

**Command:**
- Protocol: IEEE C37.118.2-2011
- Frame Type: Command Frame
- Command: REQUEST_CONFIGURATION (CMD-2)

### Row 2: Data Transmission Controls

Two buttons arranged side-by-side with equal width

#### Turn ON Data Button
- **Position:** Bottom left (48% width)
- **Text:** ▶️ Turn ON Data
- **Icon:** ▶️ (play icon)
- **Background:** Green (#5CB85C)
- **Gradient:** #6EC96E → #4CAE4C
- **Text Color:** White
- **Height:** 45px
- **Border Radius:** 4px
- **Font:** Segoe UI, 11-12px, bold

**Function:**
- Sends command to PMU to start transmitting data frames
- Enables real-time data streaming to graphs
- Disabled when data is already ON

**Command:**
- Protocol: IEEE C37.118.2-2011
- Frame Type: Command Frame
- Command: DATA_ON (CMD-1 with ON flag)

#### Turn OFF Data Button
- **Position:** Bottom right (48% width)
- **Text:** ⏹️ Turn OFF Data
- **Icon:** ⏹️ (stop icon)
- **Background:** Red (#D9534F)
- **Gradient:** #E66E6E → #D9534F
- **Text Color:** White
- **Height:** 45px
- **Border Radius:** 4px
- **Font:** Segoe UI, 11-12px, bold

**Function:**
- Sends command to PMU to stop transmitting data frames
- Halts data streaming
- Disabled when data is already OFF

**Command:**
- Protocol: IEEE C37.118.2-2011
- Frame Type: Command Frame
- Command: DATA_OFF (CMD-1 with OFF flag)

## Button Layout Diagram

```
┌──────────────────────────────────────────────────┐
│ Device ID Code:  [   235   ]                     │
└──────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────┐
│     📋  Request Configuration Frame              │
└──────────────────────────────────────────────────┘
      ↓ (8-10px spacing) ↓
┌────────────────────────┐  ┌────────────────────┐
│   ▶️  Turn ON Data     │  │  ⏹️  Turn OFF Data │
└────────────────────────┘  └────────────────────┘
        (48% width)      4%gap    (48% width)
```

## Visual Styling

### Buttons
- **Hover State:** Slightly darker gradient
- **Active State:** Inset shadow effect
- **Disabled State:**
  - Gray gradient (#CCC → #AAA)
  - Gray text (#999)
  - Reduced opacity (0.6)
  - No hover effect

### Spacing
- **Panel Padding:** 10-15px
- **Between buttons:** 8-10px (4% gap)
- **Vertical spacing:** 8-10px between rows
- **Top margin:** 10px from Device ID field

### Typography
- **Label Text:** Segoe UI, 11-12px, regular
- **Button Text:** Segoe UI, 11-12px, bold
- **Info Text:** Segoe UI, 10-11px, regular

## Interaction Flow

1. **Initial State:** All buttons enabled when connected
2. **Request Config:** Click to retrieve PMU configuration
3. **Receive Config:** Populates Panel 3 with PMU names
4. **Turn ON Data:** Enables data streaming to Panel 4 graphs
5. **Turn OFF Data:** Stops data streaming

## Status Indicators

When Protocol is properly configured:
- Green "Defined" status indicator may appear (context-dependent)
- Buttons become fully interactive
- Configuration data received and parsed
```
┌───────────────────────────────────────┐
│  PMU Configuration                    │
├───────────────────────────────────────┤
│                                       │
│  PMU Name:                            │
│  ┌─────────────────────────────────┐  │
│  │ SHELBY                        ▼ │  │
│  └─────────────────────────────────┘  │
│                                       │
│  Available PMUs:                      │
│    • SHELBY (ID: 2)                   │
│    • FRANKLIN (ID: 3)                 │
│    • MADISON (ID: 5)                  │
│    • LINCOLN (ID: 7)                  │
│                                       │
│  Select Phasor to Display:            │
│  ┌─────────────────────────────────┐  │
│  │ V: 500 kV Bus 1 (Voltage)     ▼ │  │
│  └─────────────────────────────────┘  │
│                                       │
│  Available Phasors:                   │
│    • V: 500 kV Bus 1 (Voltage)        │
│    • V: 500 kV Bus 2 (Voltage)        │
│    • V: 230 kV Bus 3 (Voltage)        │
│    • I: Line 1 Current (Current)      │
│    • I: Line 2 Current (Current)      │
│    • I: Transformer T1 (Current)      │
│                                       │
│  ┌─────────────────────────────────┐  │
│  │ PMU Status & Configuration      │  │
│  ├─────────────────────────────────┤  │
│  │                                 │  │
│  │ Selected PMU Information:       │  │
│  │ • PMU Name:    SHELBY           │  │
│  │ • PMU ID:      2                │  │
│  │                                 │  │
│  │ Status Flags (STAT):            │  │
│  │ • Data Valid:      ✓            │  │
│  │ • PMU Sync:        ✓            │  │
│  │ • PMU Error:       ✗            │  │
│  │ • Time Quality:    Good         │  │
│  │ • Data Sorting:    By timestamp │  │
│  │ • Trigger Detect:  No           │  │
│  │ • Config Change:   No           │  │
│  │                                 │  │
│  │ Configuration Counts:           │  │
│  │ • Phasors:         5            │  │
│  │ • Analogs:         2            │  │
│  │ • Digitals:        1            │  │
│  │                                 │  │
│  │ Frequency Information:          │  │
│  │ • Nominal Freq:    60 Hz        │  │
│  │                                 │  │
│  └─────────────────────────────────┘  │
│                                       │
│  [Configuration/Frame - vertical]     │
│                                       │
└───────────────────────────────────────┘
```

# Panel 3: PMU Configuration

## Overview
- **Type:** Standard panel (narrow vertical)
- **Position:** Left side, middle-lower section (25% width)
- **Background:** White (#FFFFFF)
- **Border:** 1px solid #B0B0B0

## PMU Name Dropdown

### Configuration
- **Label:** PMU Name
- **State:** Disabled until configuration frame received
- **Width:** Full panel width
- **Background:** White (enabled), Light gray #F0F0F0 (disabled)

### Dropdown Options
Populated after receiving configuration frame from Panel 2

**Format:** `PMU_NAME (ID: ID_NUMBER)`

**Example Options:**
- SHELBY (ID: 2)
- FRANKLIN (ID: 3)
- MADISON (ID: 5)
- LINCOLN (ID: 7)

### Functionality
- **Action:** Selecting a PMU updates STAT data and configuration below
- **Updates:** Real-time status information for selected PMU
- **Dependency:** Requires "Request Configuration Frame" to be executed first

## Phasor Selection

### Phasor Dropdown
- **Label:** Select Phasor to Display
- **Width:** Full panel width
- **State:** Enabled after PMU selection

### Phasor Options
Populated from selected PMU's configuration

**Format:** `Type: Name (Category)`

**Example Options:**
- V: 500 kV Bus 1 (Voltage)
- V: 500 kV Bus 2 (Voltage)
- V: 230 kV Bus 3 (Voltage)
- I: Line 1 Current (Current)
- I: Line 2 Current (Current)
- I: Transformer T1 (Current)

**Type Indicators:**
- **V:** Voltage phasor
- **I:** Current phasor

### Functionality
- **Action:** Selected phasor is displayed in Panel 4 graphs
- **Display:** Angle and magnitude in real-time
- **Multiple:** Can display multiple phasors simultaneously in graphs

## PMU STAT Data Display

### Header
- **Title:** PMU Status & Configuration
- **Background:** Light blue (#E8F4F8)
- **Border:** 1px solid #B0B0B0
- **Font:** Segoe UI, 12px, semi-bold

### Selected PMU Information

#### PMU Identity
- **PMU Name:** SHELBY (example)
- **PMU ID:** 2 (example)
- **Font:** Bold for values

### Status Flags (STAT Word)

Real-time status indicators updated at frame rate (30 Hz)

#### Data Valid
- **Label:** Data Valid
- **Values:** ✓ (green) / ✗ (red)
- **Meaning:** Phasor data is valid and within tolerances

#### PMU Sync
- **Label:** PMU Sync
- **Values:** ✓ (green) / ✗ (red)
- **Meaning:** PMU is synchronized to time source (GPS)

#### PMU Error
- **Label:** PMU Error
- **Values:** ✗ (green) / ✓ (red)
- **Meaning:** Error condition present in PMU

#### Time Quality
- **Label:** Time Quality
- **Values:**
  - Good (green #5CB85C)
  - Fair (yellow #F0AD4E)
  - Poor (red #D9534F)
- **Meaning:** GPS time synchronization quality

#### Data Sorting
- **Label:** Data Sorting
- **Values:** By timestamp, By arrival, etc.
- **Meaning:** How PMU organizes data frames

#### Trigger Detected
- **Label:** Trigger Detected
- **Values:** Yes / No
- **Meaning:** External trigger event detected

#### Config Change
- **Label:** Config Change
- **Values:** Yes / No
- **Meaning:** Configuration has changed since last frame

### Configuration Counts

#### Phasors
- **Label:** Phasors
- **Value:** Numeric count (e.g., 5)
- **Meaning:** Number of voltage/current phasor measurements

#### Analogs
- **Label:** Analogs
- **Value:** Numeric count (e.g., 2)
- **Meaning:** Number of analog channels

#### Digitals
- **Label:** Digitals
- **Value:** Numeric count (e.g., 1)
- **Meaning:** Number of digital status words

### Frequency Information

#### Nominal Frequency
- **Label:** Nominal Frequency
- **Value:** 60 Hz or 50 Hz
- **Meaning:** Rated power system frequency

## Visual Styling

### STAT Data Box
- **Background:** Light blue (#E8F4F8)
- **Padding:** 10-12px
- **Border Radius:** 4px
- **Border:** 1px solid #D0E4EA

### Status Indicators
- **Green (Good):** #5CB85C
- **Yellow (Warning):** #F0AD4E
- **Red (Error):** #D9534F
- **Checkmark ✓:** Green
- **X ✗:** Red or green depending on context

### Typography
- **Label Text:** Segoe UI, 10-11px, regular
- **Value Text:** Segoe UI, 10-11px, bold
- **PMU Name:** Segoe UI, 12px, bold
- **Section Headers:** Segoe UI, 11px, semi-bold

### Spacing
- **Panel Padding:** 10-15px
- **Field Spacing:** 6-8px vertical
- **Section Spacing:** 12-15px between sections
- **Dropdown Height:** 30px

## Vertical Text
- **Text:** "Configuration/Frame"
- **Rotation:** 90° clockwise
- **Position:** Right edge of panel
- **Color:** Gray (#999)
- **Font:** Segoe UI, 10px

## Update Behavior

### Real-time Updates
- **Frequency:** 30 times per second (matches frame rate)
- **Fields Updated:**
  - All STAT flags
  - Time quality
  - Configuration change indicator
  - Trigger detection

### Static Information
- **PMU Name:** Updates only when dropdown changed
- **PMU ID:** Updates only when dropdown changed
- **Configuration Counts:** Updates only on config change
- **Nominal Frequency:** Static from configuration

## Interaction Flow

1. **Connect to PMU** (Panel 1)
2. **Request Configuration** (Panel 2)
3. **PMU Name Dropdown Populates** with available PMUs
4. **Select PMU** from dropdown
5. **STAT Data Displays** for selected PMU
6. **Phasor Dropdown Populates** with available phasors
7. **Select Phasor** to display in graphs
8. **Real-time Updates** begin streaming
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
```
┌───────────────────────────────────────────────────────────────────────────────────────────────┐
│  ⚙️ Real-time Frame Detail                                                                  ▼ │
├───────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                               │
│  ┌──────────────────────────────────────────────┬──────────────────────────────────────────┐  │
│  │  Frame Information                           │  Raw Frame Data                          │  │
│  │                                              │                                          │  │
│  │  Frame Type:    DataFrame                    │  ┌────────────────────────────────────┐  │  │
│  │                                              │  │                                    │  │  │
│  │  Time:          2022-10-11 21:26:21.300      │  │  AA 01 00 44 00 BB 63 45 DF 7D     │  │  │
│  │                                              │  │  00 4C CC CD 80 00 48 92 4C 3B     │  │  │
│  │  Frequency:     59.9630 Hz                   │  │  BF A4 3C ED 48 91 D0 B5 BF A4     │  │  │
│  │                                              │  │  2D C7 43 5F A9 64 3F D9 08 07     │  │  │
│  │  Angle:         -73.516747961621°            │  │  43 F5 F3 83 3C ED 88 88 DF C0     │  │  │
│  │                                              │  │  00 FF C0 00 00 42 6F DA 1D BB     │  │  │
│  │  Magnitude:     299.6178 (518.9533) kV       │  │  19 99 9A 00 00 D9 34              │  │  │
│  │                                              │  │                                    │  │  │
│  │  Display:       [ Hexadecimal          ▼]    │  └────────────────────────────────────┘  │  │
│  │                                              │                                          │  │
│  │                                              │  [Monospace font on light gray]          │  │
│  │                                              │  [Updates 30 times per second]           │  │
│  └──────────────────────────────────────────────┴──────────────────────────────────────────┘  │
│                                                                                               │
└───────────────────────────────────────────────────────────────────────────────────────────────┘
```

# Panel 5: Real-time Frame Detail

## Overview
- **Type:** Collapsible panel
- **Icon:** ⚙️ Gear icon
- **Position:** Bottom of window (full width)
- **State:** Expandable/collapsible with ▼/▶ indicator
- **Background:** White (#FFFFFF)

## Layout Structure

Two-column layout:
- **Left Column (50%):** Frame Information
- **Right Column (50%):** Hexadecimal Data Display

## Left Column: Frame Information

### Frame Type
- **Label:** Frame Type
- **Value:** DataFrame, ConfigFrame, CommandFrame, HeaderFrame
- **Font:** Segoe UI, 11px
- **Updates:** Per frame reception

### Timestamp
- **Label:** Time
- **Format:** YYYY-MM-DD HH:MM:SS.fff
- **Example:** 2022-10-11 21:26:21.300
- **Precision:** Milliseconds (0.001 second)
- **Font:** Consolas, 11px (monospace for alignment)
- **Updates:** 30 Hz (every frame)

### Frequency
- **Label:** Frequency
- **Format:** XX.XXXX Hz
- **Example:** 59.9630 Hz
- **Precision:** 4 decimal places (0.0001 Hz)
- **Font:** Consolas, 11px
- **Color:** Black (normal), Red if out of range
- **Updates:** 30 Hz

### Angle
- **Label:** Angle
- **Format:** ±XXX.XXXXXXXXXXXX°
- **Example:** -73.516747961621°
- **Range:** -180° to +180°
- **Precision:** 12 decimal places
- **Font:** Consolas, 11px
- **Updates:** 30 Hz
- **Context:** Angle of selected phasor from Panel 3

### Magnitude
- **Label:** Magnitude
- **Format:** XXX.XXXX (XXX.XXXX) kV or A
- **Example:** 299.6178 (518.9533) kV
- **Components:**
  - First value: RMS magnitude
  - Second value (parentheses): Peak magnitude or alternate unit
- **Units:** kV (voltage) or A (amperes)
- **Precision:** 4 decimal places
- **Font:** Consolas, 11px
- **Updates:** 30 Hz

### Display Mode Dropdown
- **Label:** Display
- **Options:**
  - Hexadecimal (default)
  - Decimal
  - Binary
  - ASCII
- **Width:** ~200px
- **Font:** Segoe UI, 11px
- **Action:** Changes format of right column data display

## Right Column: Hexadecimal Data Display

### Container
- **Background:** Light gray (#F5F5F5)
- **Border:** 1px solid #CCC
- **Border Radius:** 4px
- **Padding:** 10-12px
- **Height:** Matches left column height

### Hexadecimal Format

#### Layout
- **Font:** Consolas, Courier New (monospace)
- **Font Size:** 11px
- **Color:** Black (#000)
- **Line Height:** 1.4-1.5
- **Letter Spacing:** 2px for readability

#### Data Format
- **Byte Separator:** Single space
- **Bytes Per Line:** Variable (typically 18-20 bytes per line)
- **Format:** Two-digit uppercase hexadecimal per byte
- **Example:**
```
AA 01 00 44 00 BB 63 45 DF 7D 00 4C CC CD 80 00 48 92
4C 3B BF A4 3C ED 48 91 D0 B5 BF A4 2D C7 43 5F A9 64
3F D9 08 07 43 F5 F3 83 3C ED 88 88 DF C0 00 FF C0 00
00 42 6F DA 1D BB 19 99 9A 00 00 D9 34
```

### Frame Structure Mapping

#### Typical PMU Data Frame (IEEE C37.118.2-2011)

**Sync Word (2 bytes):**
- `AA 01` - Frame synchronization header

**Frame Size (2 bytes):**
- `00 44` - Total frame size in bytes (68 bytes)

**ID Code (2 bytes):**
- `00 BB` - Device ID code (187 decimal, matches Panel 2)

**SOC (4 bytes):**
- `63 45 DF 7D` - Second-of-century timestamp

**FRACSEC (4 bytes):**
- `00 4C CC CD` - Fraction of second

**Phasor Data (variable):**
- Real and imaginary components or magnitude and angle
- Format depends on configuration (floating point or integer)

**Frequency (4 bytes):**
- `42 6F DA 1D` - IEEE 754 floating point (59.9630 Hz)

**ROCOF (4 bytes):**
- Rate of change of frequency

**Analog Data (variable):**
- Analog channel measurements

**Digital Data (variable):**
- Digital status words

**CHK (2 bytes):**
- `D9 34` - CRC checksum

### Update Behavior
- **Frequency:** 30 Hz (30 times per second)
- **Content:** Complete frame data
- **Scrolling:** No scrolling, full replacement
- **Highlighting:** Optional highlight of changed bytes

## Display Mode Options

### Hexadecimal (Default)
- Two-digit hex per byte
- Space-separated
- Example: `AA 01 00 44`

### Decimal
- Decimal representation per byte
- Space-separated
- Example: `170 1 0 68`

### Binary
- 8-bit binary per byte
- Space-separated
- Example: `10101010 00000001 00000000 01000100`

### ASCII
- ASCII characters for printable bytes
- Dot (.) for non-printable
- Example: `ª...D.¿cEßs.Lì..H.'L;¿¤<í`

## Visual Styling

### Labels
- **Font:** Segoe UI, 11px, regular
- **Color:** Dark gray (#666)
- **Alignment:** Left-aligned
- **Width:** ~150px (consistent)

### Values
- **Font:** Consolas, 11px (monospace for numeric data)
- **Color:** Black (#000)
- **Alignment:** Left-aligned after label
- **Bold:** Optional for emphasis

### Field Spacing
- **Vertical:** 8-10px between fields
- **Horizontal:** 15-20px between label and value
- **Padding:** 10-15px inside panel

### Column Divider
- **Type:** Vertical line or spacing
- **Color:** Light gray (#DDD)
- **Width:** 1px or 20px gap
- **Style:** Subtle separation

## Collapse Behavior

### Expanded State
- **Icon:** ▼ (down arrow)
- **Content:** All frame information visible
- **Height:** ~200-250px

### Collapsed State
- **Icon:** ▶ (right arrow)
- **Content:** Header only visible
- **Height:** ~30-35px (header height)
- **Action:** Click to expand

## Performance Considerations

### Update Rate
- **Frequency:** 30 Hz (synchronized with data frames)
- **Optimization:** Direct memory copy to display buffer
- **Throttling:** May reduce if not visible or collapsed

### Data Processing
- **Parsing:** Real-time frame parsing
- **Validation:** CRC checksum verification
- **Formatting:** Byte-to-hex conversion for display

## Interaction Features

### Copy Support
- **Right-click:** Context menu with "Copy" option
- **Selection:** Allow text selection of hex data
- **Format:** Copy as formatted hex string

### Frame Navigation
- **Pause:** Optional pause button to freeze display
- **Single Step:** Advance one frame at a time
- **Save:** Save current frame to file

## Error Indication

### Invalid Frames
- **Color:** Red background on hex display
- **Message:** "Invalid frame" or "Checksum error"
- **Details:** Show error type in frame info

### Missing Data
- **Display:** Dashes or "N/A" for unavailable fields
- **Reason:** No valid phasor selected or data not available
```
┌───────────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                               │
│  Total frames: 2298  │  Frames/sec: 30.1986  │  Total bytes: 156488  │  Bit rate: 0.0157 …    │
│                                                                                               │
└───────────────────────────────────────────────────────────────────────────────────────────────┘
```

# Status Bar

## Overview
- **Position:** Bottom of window (below all panels)
- **Type:** Information display bar (non-interactive)
- **Background:** Light blue (#E8F4F8)
- **Height:** Single line (~25-30px)
- **Width:** Full window width

## Display Components

Statistics displayed left to right with separators

### Total Frames
- **Label:** Total frames
- **Value Format:** Integer (no decimals)
- **Example:** 2298
- **Meaning:** Cumulative count of all frames received since connection
- **Reset:** Resets to 0 on new connection
- **Color:** Dark gray (#666)

### Frames Per Second
- **Label:** Frames/sec
- **Value Format:** Decimal with 4 places
- **Example:** 30.1986
- **Meaning:** Real-time frame rate (instantaneous or averaged)
- **Expected:** ~30 fps for typical PMU
- **Color:** Dark gray (#666), Green if good, Yellow if low, Red if very low

### Total Bytes
- **Label:** Total bytes
- **Value Format:** Integer (no decimals)
- **Example:** 156488
- **Meaning:** Cumulative byte count of all data received
- **Reset:** Resets to 0 on new connection
- **Color:** Dark gray (#666)

### Bit Rate (Mbps)
- **Label:** Bit rate (mbps)
- **Value Format:** Decimal with 4 places
- **Example:** 0.0157
- **Units:** Megabits per second (Mbps)
- **Calculation:** (Total bytes × 8) / (elapsed time × 1,000,000)
- **Meaning:** Real-time data throughput
- **Color:** Dark gray (#666)

### Queued Buffers
- **Label:** Queued buffers
- **Value Format:** Integer (no decimals)
- **Example:** 0
- **Meaning:** Number of frames waiting in processing queue
- **Normal:** 0 (processing keeps up with incoming data)
- **Warning:** >0 indicates processing lag
- **Color:**
  - Green (#5CB85C) if 0
  - Yellow (#F0AD4E) if 1-10
  - Red (#D9534F) if >10

## Visual Styling

### Typography
- **Font:** Segoe UI, 10-11px
- **Label Style:** Regular weight
- **Value Style:** Bold or regular
- **Color:** Dark gray (#666)

### Layout
- **Padding:** 6-8px vertical, 12-15px horizontal
- **Alignment:** Left-aligned with slight left margin
- **Spacing:** Consistent spacing between items (20-30px)

### Separators
- **Type:** Vertical bar │ or spacing
- **Color:** Medium gray (#AAA)
- **Height:** 60-70% of bar height
- **Position:** Between each statistic

## Format Examples

### With Vertical Separators
```
Total frames: 2298  │  Frames/sec: 30.1986  │  Total bytes: 156488  │  Bit rate (mbps): 0.0157  │  Queued buffers: 0
```

### With Spacing Only
```
Total frames: 2298     Frames/sec: 30.1986     Total bytes: 156488     Bit rate (mbps): 0.0157     Queued buffers: 0
```

## Update Behavior

### Refresh Rate
- **Frequency:** 1-2 Hz (1-2 times per second)
- **Strategy:** Accumulate data, update display periodically
- **Smoothing:** Frame rate may use moving average

### Calculations

#### Total Frames
- Simple increment counter
- Updates every frame received

#### Frames Per Second
- **Method 1:** Count frames in last 1 second
- **Method 2:** Moving average over N samples
- **Update:** Every 0.5-1.0 seconds

#### Total Bytes
- Simple increment counter
- Adds frame size to total each frame

#### Bit Rate
- **Formula:** `(bytes received in period × 8) / (time period in seconds) / 1,000,000`
- **Period:** Last 1 second or averaged
- **Update:** Every 0.5-1.0 seconds

#### Queued Buffers
- **Source:** Processing queue depth
- **Ideal:** 0 (no backlog)
- **Warning:** Growing queue indicates processing bottleneck

## Status Indicators

### Performance States

#### Good Performance
- **Frames/sec:** Close to configured rate (e.g., 30.0)
- **Queued buffers:** 0
- **Color:** Default dark gray or subtle green tint

#### Degraded Performance
- **Frames/sec:** Below configured rate
- **Queued buffers:** 1-10
- **Color:** Yellow (#F0AD4E) for affected metrics

#### Poor Performance
- **Frames/sec:** Significantly below configured rate
- **Queued buffers:** >10
- **Color:** Red (#D9534F) for affected metrics

## Interaction

### Non-Interactive
- No click handlers
- No hover effects
- Read-only information display

### Optional Features
- **Tooltips:** Hover for detailed explanation
- **Right-click:** Copy statistics to clipboard
- **Double-click:** Reset counters (with confirmation)

## Responsive Behavior

### Window Resize

#### Wide Window
- All statistics visible
- Full labels and separators
- Optimal spacing

#### Narrow Window
- Truncate labels to abbreviations
  - "Total frames" → "Frames"
  - "Frames/sec" → "FPS"
  - "Total bytes" → "Bytes"
  - "Bit rate (mbps)" → "Mbps"
  - "Queued buffers" → "Queue"
- Reduce spacing between items
- Maintain readability

#### Very Narrow Window
- May show only critical statistics
- Hide less critical items (e.g., Total bytes)
- Ellipsis (…) to indicate truncation

## Example Scenarios

### Just Connected
```
Total frames: 0  │  Frames/sec: 0.0000  │  Total bytes: 0  │  Bit rate (mbps): 0.0000  │  Queued buffers: 0
```

### Normal Operation (30 Hz)
```
Total frames: 2298  │  Frames/sec: 30.1986  │  Total bytes: 156488  │  Bit rate (mbps): 0.0157  │  Queued buffers: 0
```

### High Frame Rate (60 Hz)
```
Total frames: 4502  │  Frames/sec: 59.9856  │  Total bytes: 306489  │  Bit rate (mbps): 0.0307  │  Queued buffers: 0
```

### Processing Lag
```
Total frames: 2298  │  Frames/sec: 30.1986  │  Total bytes: 156488  │  Bit rate (mbps): 0.0157  │  Queued buffers: 15
                                                                                                    [Red Warning]
```

### Connection Interrupted
```
Total frames: 2298  │  Frames/sec: 0.0000  │  Total bytes: 156488  │  Bit rate (mbps): 0.0000  │  Queued buffers: 0
                         [Red Warning]
```

## Technical Details

### Data Sources
- **Frame Counter:** Increment on each valid frame reception
- **Byte Counter:** Sum of all frame sizes
- **Frame Rate:** Calculated from timestamps or timer
- **Bit Rate:** Derived from byte rate
- **Queue Depth:** From internal processing queue

### Performance Impact
- **Low:** Status bar updates are infrequent (1-2 Hz)
- **Minimal CPU:** Simple calculations
- **No Graphics:** Text-only rendering
