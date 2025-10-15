# PMU Connection Tester - Design Mockup

## Application Overview
**Application Name:** PMU Connection Tester
**Version:** 4.7.1
**Window Title:** `C:\Program Files\PMU Connection Tester\openPDCTestStream.PmuConnection`
**Primary Function:** Real-time PMU (Phasor Measurement Unit) data monitoring and visualization
**Protocol Support:** IEEE C37.118.2-2011

---

## Window Layout

### Window Chrome
- **Menu Bar:** File | Help
- **Title Bar:** Standard Windows title bar with application icon and minimize/maximize/close buttons
- **Window Background:** Light gray (#F0F0F0)

---

## Main Panel Layout (4-Panel Design)

### Panel 1: Connection Parameters (Top Left)
**Type:** Collapsible panel with globe icon
**Title:** 🌐 Connection Parameters
**Size:** ~40% width, upper section

#### Tab Navigation
Two tabs for connection types:
- **Tcp** (Active/Selected)
- **Udp**

#### TCP Tab Configuration Fields
- **Local Port:** `8800` (text input)

**Left Column:**
- **Host IP (PMU):** `127.0.0.1` (text input)
- **Remote Port (PMU):** `5000` (text input)

#### Protocol Selection
- **Protocol Dropdown:** (full width across both columns)
  - **Default:** `IEEE C37.118.2-2011`
  - **Options:**
    - IEEE C37.118.2-2011 (Synchrophasor)
    - IEEE C37.118-2005 (Legacy Synchrophasor)
    - IEC 61850-90-5 (GOOSE/Sampled Values)
    - DNP3 (Distributed Network Protocol)
    - Modbus TCP
    - BPA PDCstream
    - SEL Fast Message

#### Connection Control
- **Connect Button** (green background #5CB85C, white text)
- **Disconnect Button** (red background #D9534F, white text)
- **State:** Toggle between Connect (when disconnected) and Disconnect (when connected)

**Visual Notes:**
- Links displayed in blue (#4A90E2)
- Input fields with white background and gray border
- Standard button styling with gray gradient
- Connect button: Green gradient (#6EC96E → #4CAE4C), visible when disconnected
- Disconnect button: Red gradient (#E66E6E → #D9534F), visible when connected

---

### Panel 2: Protocol Configuration (Top Right)
**Type:** Standard panel
**Title:** Protocol
**Size:** ~60% width, upper section

#### Configuration Fields

**Header Info:**
- **Default System IP Stack:** IPv6 (label/indicator)

**Main Fields:**
- **Device ID Code:** `235` (text input, width: ~200px, centered or left-aligned)

#### PMU Control Buttons
**Layout:** Grid layout with configuration button on top, data control buttons side-by-side below

**Row 1: Configuration Request**
- **Request Configuration Frame** (blue background #4A90E2, white text)
  - **Position:** Top row, full width
  - **Action:** Request configuration frame from PMU
  - **Result:** Populate PMU Name dropdown in Panel 3
  - **Command:** CFG-2 frame request per protocol
  - **Width:** 100% of available space
  - **Height:** 45px
  - **Icon:** 📋
  - **Text:** "Request Configuration Frame"

**Row 2: Data Transmission Controls**
Two buttons side-by-side with equal width

- **Turn ON Data** (green background #5CB85C, white text)
  - **Position:** Bottom left
  - **Action:** Send command to PMU to start transmitting data frames
  - **Command:** Data ON command per protocol
  - **State:** Disabled when data is already ON
  - **Width:** 48% (with 4% gap between)
  - **Height:** 45px
  - **Icon:** ▶️
  - **Text:** "Turn ON Data"

- **Turn OFF Data** (red background #D9534F, white text)
  - **Position:** Bottom right
  - **Action:** Send command to PMU to stop transmitting data frames
  - **Command:** Data OFF command per protocol
  - **State:** Disabled when data is already OFF
  - **Width:** 48% (with 4% gap between)
  - **Height:** 45px
  - **Icon:** ⏹️
  - **Text:** "Turn OFF Data"

**Visual Layout:**
```
┌──────────────────────────────────────────────────┐
│ Device ID Code:  [   235   ]                     │
└──────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────┐
│     📋  Request Configuration Frame              │
└──────────────────────────────────────────────────┘

┌────────────────────────┐  ┌────────────────────┐
│   ▶️  Turn ON Data     │  │  ⏹️  Turn OFF Data │
└────────────────────────┘  └────────────────────┘
```

**Button Styling:**
- Spacing between buttons: 8-10px
- Font: 11-12px, bold
- Border radius: 4px
- Padding: 8-12px vertical, 12-16px horizontal

**Visual Notes:**
- Green status box (#5CB85C) indicates active/defined state
- Dropdown arrows on right side of select fields
- Gray text for secondary information
- STAT data box appears below main fields after "Show" is clicked
- Show button: Blue background (#4A90E2), white text

---

### Panel 3: PMU Configuration (Left Side)
**Type:** Standard panel (narrow vertical)
**Size:** ~25% width, middle-lower section

#### PMU Name Dropdown (Appears after receiving configuration frame)
- **Label:** PMU Name
- **Dropdown:** Lists all available PMUs from configuration frame
  - **Example Options:**
    - SHELBY (ID: 2)
    - FRANKLIN (ID: 3)
    - MADISON (ID: 5)
    - LINCOLN (ID: 7)
- **Action:** Selecting a PMU updates the STAT and configuration data below
- **Display:** Full width of panel
- **State:** Disabled until configuration frame is received

#### Phasor Selection
- **Phasor Label:** Select Phasor to Display
- **Phasor Dropdown:** Lists all available phasors from selected PMU
  - **Example Options:**
    - V: 500 kV Bus 1 (Voltage)
    - V: 500 kV Bus 2 (Voltage)
    - V: 230 kV Bus 3 (Voltage)
    - I: Line 1 Current (Current)
    - I: Line 2 Current (Current)
    - I: Transformer T1 (Current)
  - **Action:** Selected phasor is displayed on Panel 4 graphs
  - **Display Format:** Type: Name (Category)

#### PMU STAT Data Display (Updates based on selected PMU from dropdown above)
**Background:** Light blue info box (#E8F4F8)
**Title:** PMU Status & Configuration

**Selected PMU Info:**
- **PMU Name:** `SHELBY`
- **PMU ID:** `2`

**STAT Fields:**
- **Data Valid:** ✓ (green checkmark) / ✗ (red X)
- **PMU Sync:** ✓ / ✗
- **PMU Error:** ✗ / ✓
- **Time Quality:** Good/Fair/Poor (color-coded: Green/Yellow/Red)
- **Data Sorting:** Type indicator
- **Trigger Detected:** Yes/No
- **Config Change:** Yes/No

**Configuration Count:**
- **Phasors:** `5` (number of voltage/current phasors)
- **Analogs:** `2` (number of analog channels)
- **Digitals:** `1` (number of digital status words)

**Frequency Info:**
- **Nominal Frequency:** `60 Hz`

#### Vertical Text
- **Configuration/Frame** (rotated 90° on right edge)

**Visual Notes:**
- STAT box with light blue background
- Color-coded status indicators: Green (good), Yellow (warning), Red (error)
- Real-time updates at configured frame rate
- Collapsible panel indicators (▼/▶)
- Configuration counts displayed as bold numbers

---

### Panel 4: Data Visualization (Center/Right)
**Type:** Graphing panel
**Size:** ~75% width, middle-lower section

#### Header
**Title (centered, bold, blue):** `Configured frame rate: 30 frames/second`

#### Graph 1: Frequency Monitor
**Type:** Real-time line chart
**Height:** ~35% of panel

**Y-Axis:**
- Range: 59.9520 - 59.9732 Hz
- Labels positioned on left
- 5 tick marks with values:
  - 59.9732
  - 59.9679
  - 59.9626
  - 59.9573
  - 59.9520

**Plot:**
- Blue line graph (#2C7BE5)
- Shows frequency variations over time
- Smooth curve with oscillations
- Real-time scrolling from right to left

**Visual Style:**
- White background
- Light gray grid lines
- Blue waveform
- Border around graph area

#### Graph 2: Phasor Angles
**Type:** Multi-line chart
**Height:** ~45% of panel

**Y-Axis:**
- Range: -180° to +180°
- Labels positioned on left
- Tick marks at:
  - 180
  - 90
  - 0
  - -90
  - -180

**Plot Lines (5 phasors):**
1. **500 kV Bus 1** - Green (#5CB85C) - thick line at ~90°
2. **500 kV Bus 2** - Red (#D9534F) - thick line at ~-90°
3. **Cordova** - Blue (#5BC0DE) - thin line at ~-90°
4. **Dell** - Cyan (#00BCD4) - thin line at ~-90°
5. **Lagoon Creek** - Purple (#9C27B0) - thin line at ~-90°

**Legend Box:**
- White background box (top-right of graph)
- Lists all 5 phasor names with color-coded lines
- Border around legend

**Visual Style:**
- White background
- Light gray horizontal grid lines
- Colored horizontal/near-horizontal lines for each phasor
- Border around graph area

#### Tab Navigation Bar
**Position:** Below graphs
**Tabs:**
- **Graph** (active - white background with blue border)
- **Settings** (gray)
- **Messages** (gray)
- **Protocol Specific** (gray)

**Tab Icons:**
- Graph: 📊
- Settings: ⚙️
- Messages: 📝
- Protocol Specific: 🔷

---

### Panel 5: Real-time Frame Detail (Bottom)
**Type:** Collapsible panel with gear icon
**Title:** ⚙️ Real-time Frame Detail
**Size:** Full width, bottom section

#### Left Column - Frame Information

**Field List (Label: Value format):**
- **Frame Type:** `DataFrame`
- **Time:** `2022-10-11 21:26:21.300`
- **Frequency:** `59.9630 Hz`
- **Angle:** `-73.516747961621°`
- **Magnitude:** `299.6178 (518.9533) kV`
- **Display:** `Hexadecimal` (dropdown)

**Visual Notes:**
- Labels in regular font, left-aligned
- Values in technical/data font
- Consistent spacing between rows

#### Right Column - Hexadecimal Data Display

**Background:** Light gray box
**Font:** Monospace (Courier/Consolas)
**Text Color:** Black on light gray

**Data Format:**
```
AA 01 00 44 00 BB 63 45 DF 7D 00 4C CC CD 80 00 48 92 4C 3B BF A4
3C ED 48 91 D0 B5 BF A4 2D C7 43 5F A9 64 3F D9 08 07 43 F5 F3 83
3C ED 88 88 DF C0 00 FF C0 00 00 42 6F DA 1D BB 19 99 9A 00 00
D9 34
```

**Visual Style:**
- Fixed-width monospace font
- Space-separated byte values
- 4 rows of hex data
- Gray background panel
- Border around hex display area

---

## Status Bar (Bottom of Window)

**Background:** Light blue (#E8F4F8)
**Height:** Single line
**Text:** Dark gray, medium-small font

**Statistics Display (Left to Right):**
- **Total frames:** `2298`
- **Frames/sec:** `30.1986`
- **Total bytes:** `156488`
- **Bit rate (mbps):** `0.0157`
- **Queued buffers:** `0`

**Visual Notes:**
- Separated by spacing or vertical separators
- Labels and values in same color
- Compact, information-dense display

---

## Color Palette

### Primary Colors
| Element | Color | Hex Code |
|---------|-------|----------|
| Background | Light Gray | #F0F0F0 |
| Panel Background | White | #FFFFFF |
| Panel Headers | Light Blue | #E8F4F8 |
| Status Bar | Light Blue | #E8F4F8 |
| Border/Dividers | Gray | #CCCCCC |

### Accent Colors
| Element | Color | Hex Code |
|---------|-------|----------|
| Active/Defined Status | Green | #5CB85C |
| Hyperlinks | Blue | #4A90E2 |
| Graph Line (Frequency) | Blue | #2C7BE5 |
| Phasor 1 | Green | #5CB85C |
| Phasor 2 | Red | #D9534F |
| Phasor 3 | Light Blue | #5BC0DE |
| Phasor 4 | Cyan | #00BCD4 |
| Phasor 5 | Purple | #9C27B0 |
| Negative Values | Blue | #2C7BE5 |

### UI Element Colors
| Element | Color | Hex Code |
|---------|-------|----------|
| Button Background | Light Gray Gradient | #F8F8F8 → #E0E0E0 |
| Input Fields | White | #FFFFFF |
| Input Borders | Gray | #999999 |
| Disabled Text | Medium Gray | #888888 |
| Active Tab Border | Blue | #4A90E2 |

---

## Typography

### Font Families
- **Primary UI:** Segoe UI, Arial, sans-serif
- **Monospace/Data:** Consolas, Courier New, monospace
- **Technical Values:** Consolas, monospace

### Font Sizes
- **Window Title:** 14-15px
- **Menu Items:** 12-13px
- **Panel Headers:** 13-14px, bold
- **Field Labels:** 11-12px
- **Input Values:** 11-12px
- **Status Bar:** 10-11px
- **Hex Data:** 11px monospace
- **Graph Labels:** 10-11px
- **Graph Title:** 14px, bold

### Font Weights
- **Headers/Titles:** 600 (Semi-bold)
- **Active Elements:** 500 (Medium)
- **Labels:** 400 (Regular)
- **Values:** 400-600 depending on context

---

## UI Components Specifications

### Buttons
**Style:** Subtle gradient, rounded corners
**Border:** 1px solid #999
**Padding:** 6-10px vertical, 12-20px horizontal
**Hover State:** Slightly darker gradient
**Active State:** Inset shadow effect

**Types:**
1. **Primary Button (Send):** Gray gradient
2. **Large Button (Disconnect):** Gray gradient, larger size
3. **Status Button (Defined):** Green gradient, bold white text
4. **Panel Button (Multicast Source):** Gray, multi-line text allowed

### Input Fields
**Style:** White background, 1px border
**Border Color:** #999 (normal), #4A90E2 (focus)
**Border Radius:** 3-4px
**Padding:** 4-6px
**Font:** System font, 11-12px

**Types:**
1. **Text Input:** Single line
2. **Dropdown/Select:** Arrow indicator on right
3. **Checkbox:** Standard checkbox with label

### Panels
**Background:** White with subtle gradient
**Border:** 1px solid #B0B0B0
**Border Radius:** 4px
**Shadow:** Subtle drop shadow (0 2px 4px rgba(0,0,0,0.1))
**Header:** Light blue background (#E8F4F8)
**Collapse Icon:** ▼ (expanded) / ▶ (collapsed)

### Tabs
**Active Tab:**
- White background
- Blue border (2px, #4A90E2)
- Bold text
- Slightly elevated appearance

**Inactive Tab:**
- Light gray background (#F9F9F9)
- Gray border (1px, #CCC)
- Normal text
- Flat appearance

### Graphs
**Background:** White
**Border:** 1px solid #D0D0D0
**Grid Lines:** Light gray (#F0F0F0)
**Axis Labels:** Dark gray (#666)
**Plot Lines:** Various colors (see color palette)
**Line Width:** 2-3px for primary data
**Anti-aliasing:** Enabled for smooth curves

### Links
**Color:** #4A90E2
**Decoration:** Underline
**Hover:** Slightly darker blue
**Cursor:** Pointer

---

## Interaction Specifications

### Connection Workflow
1. **Select Connection Type** → Click TCP/UDP/Serial/File tab
2. **Configure Parameters** → Enter IP, ports, settings
3. **Select Protocol** → Choose from dropdown
4. **Set Device ID** → Enter numeric code
5. **Connect** → Implicit connection (button not shown but "Disconnect" implies connected state)
6. **Monitor** → Real-time data streams to graphs
7. **Send Commands** → Select command and click Send
8. **Disconnect** → Click Disconnect button

### Data Flow Indicators
- **Green "Defined" status** → Protocol configured correctly
- **Streaming graphs** → Active data reception
- **Updating statistics** → Real-time frame processing
- **Hex data updates** → Current frame data display

### User Feedback
- **Status indicators:** Green = good, Red = error, Gray = inactive
- **Real-time graphs:** Visual confirmation of data flow
- **Statistics bar:** Numerical confirmation of activity
- **Frame details:** Low-level data inspection

---

## Layout Grid & Spacing

### Main Layout (Approximate)
```
┌─────────────────────────────────────────────────┐
│ Title Bar                                       │
├─────────────────────────────────────────────────┤
│ Menu Bar                                        │
├──────────────────────┬──────────────────────────┤
│ Connection Params    │ Protocol                 │
│ (40% width)          │ (60% width)              │
├──────┬───────────────┴──────────────────────────┤
│ PMU  │ Data Visualization / Graphs             │
│ Cfg  │ (75% width)                              │
│ 25%  │                                          │
│      │  - Frequency Graph                       │
│      │  - Phasor Angle Graph                    │
│      │  - Tab Navigation                        │
├──────┴──────────────────────────────────────────┤
│ Real-time Frame Detail                          │
│ (Full Width)                                    │
├─────────────────────────────────────────────────┤
│ Status Bar                                      │
└─────────────────────────────────────────────────┘
```

### Spacing Guidelines
- **Panel Padding:** 10-15px
- **Panel Margin:** 5-10px between panels
- **Field Spacing:** 8-12px vertical between fields
- **Label-Input Gap:** 8-10px horizontal
- **Button Spacing:** 8-10px between buttons
- **Graph Padding:** 10px inside graph container
- **Status Bar Padding:** 8px vertical, 12px horizontal

---

## Responsive Behavior

### Window Resize
- **Minimum Width:** ~1100px
- **Minimum Height:** ~750px
- **Graphs:** Stretch horizontally, maintain aspect ratio
- **Panels:** Maintain relative proportions
- **Text:** No wrapping in data fields, ellipsis if needed

### Panel Collapse
- **Connection Parameters:** Collapsible
- **Real-time Frame Detail:** Collapsible
- **Collapsed State:** Shows header only with ▶ icon
- **Expanded State:** Shows full content with ▼ icon

---

## Data Update Behavior

### Real-time Updates (30 fps)
- **Frequency Graph:** Scrolls left continuously, new data on right
- **Phasor Graph:** Updates all lines simultaneously
- **Frame Details:** Updates all fields atomically
- **Hex Display:** Refreshes with new frame data
- **Statistics:** Incremental updates (frame count, bytes, etc.)

### Update Frequency
- **Graphs:** 30 times per second (per configured frame rate)
- **Statistics:** Real-time accumulation
- **Frame Details:** Per frame (30 Hz)

---

## Technical Implementation Notes

### Graph Rendering
- **Technology:** Likely GDI+, WPF, or similar Windows graphics
- **Performance:** Hardware acceleration recommended
- **Data Points:** Limited by screen width (1-2 pixels per sample)
- **Scrolling:** Circular buffer or sliding window approach

### Data Processing
- **Frame Rate:** 30 fps nominal (configurable)
- **Protocol:** IEEE C37.118.2-2011 (synchrophasor standard)
- **Byte Order:** Big-endian (network byte order)
- **Data Format:** Binary frames with hex display option

### Connection Types
1. **TCP:** Client/server socket connection
2. **UDP:** Unicast or multicast packets
3. **Serial:** RS-232/RS-485 serial connection
4. **File:** Playback from recorded file

---

## Accessibility Considerations

### Visual
- **High Contrast:** Consider high-contrast mode support
- **Color Blind:** Don't rely solely on color (use labels + colors)
- **Font Size:** Configurable text size
- **Graph Lines:** Sufficient thickness and distinct patterns

### Keyboard Navigation
- **Tab Order:** Logical left-to-right, top-to-bottom
- **Shortcuts:** File menu, Help menu accessible via Alt
- **Focus Indicators:** Visible focus rectangles on inputs
- **Enter Key:** Activates default button (Send)

---

## File References
- **Template Source:** `pmu_tester_design_template.md`
- **Screenshot Reference:** PMU Connection Tester screenshot
- **SVG Mockup:** `pmu_tester_mockup.svg`
- **Basic SVG:** `pmu_tester_design.svg`

---

## Version History
- **Version 4.7.1** - Current version shown in screenshot
- **Document Created:** Based on operational PMU Connection Tester application
- **Last Updated:** 2024

---

*This design mockup document provides comprehensive specifications for recreating the PMU Connection Tester interface, including layout, styling, components, colors, typography, and interaction patterns.*
