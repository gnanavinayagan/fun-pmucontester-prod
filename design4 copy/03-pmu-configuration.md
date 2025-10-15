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
