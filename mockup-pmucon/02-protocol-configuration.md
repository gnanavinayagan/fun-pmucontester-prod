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
