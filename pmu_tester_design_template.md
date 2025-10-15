# PMU Connection Tester - Design Template

## Application Overview
**Title:** PMU Connection Tester
**Version:** 4.7.1
**Primary Function:** Real-time PMU data monitoring and visualization

---

## Layout Structure

### 1. Connection Parameters Panel (Top Left)

#### Tabs
- **TCP** | **UDP** | **Serial** | **File**

#### TCP Configuration
- **Local Port:** `8800`
- **Network Interface** (link)
- **Receive From** (link)
- **Host IP:** `127.0.0.1`
- **Remote Port:** `5000`
- **Enable Multicast / Remote UDP** (checkbox)
- **Multicast Source** (button)

#### Protocol Configuration (Top Right)
- **Default System IP Stack:** IPv6
- **Protocol:** IEEE C37.118.2-2011 (dropdown)
- **Device ID Code:** `235`
- **Command:** Disable Real-time Data (dropdown)
- **Send** (button)
- **Disconnect** (button)
- **Configure Alternate Command Channel** (link)
- **Status:** Defined (green indicator)

---

### 2. PMU Configuration Panel (Left Side)

#### PMU Selection
- **PMU:** ID Code: `2`
- **Name:** SHELBY (dropdown)

#### Phasor Configuration
- **Phasor:** V: 500 kV Bus 1 (dropdown)
- **Phasors:** 5
- **Analogs:** 0
- **Digitals:** 1
- **Nominal Frequency:** 60 Hz

#### Real-time Measurements
- **Power:** -66.1256 MW
- **Vars:** -10.8699 MVars

---

### 3. Data Visualization Panel (Center/Right)

#### Graph Header
**Configured frame rate: 30 frames/second**

#### Top Graph - Frequency Plot
- **Y-axis Range:** 59.9520 - 59.9732 Hz
- **Time-series line chart** showing frequency variations
- **Real-time scrolling display**

#### Bottom Graph - Phasor Angle Plot
- **Y-axis Range:** -180° to 180°
- **Legend:**
  - 500 kV Bus 1 (green)
  - 500 kV Bus 2 (red)
  - Cordova (blue)
  - Dell (cyan)
  - Lagoon Creek (purple)

#### Tab Navigation
- **Graph** | **Settings** | **Messages** | **Protocol Specific**

---

### 4. Real-time Frame Detail Panel (Bottom)

#### Frame Information Display
- **Frame Type:** DataFrame
- **Time:** 2022-10-11 21:26:21.300
- **Frequency:** 59.9630 Hz
- **Angle:** -73.516747961621°
- **Magnitude:** 299.6178 (518.9533) kV
- **Display:** Hexadecimal (dropdown)

#### Hexadecimal Data Display
```
AA 01 00 44 00 BB 63 45 DF 7D 00 4C CC CD 80 00 48 92 4C 3B BF A4
3C ED 48 91 D0 B5 BF A4 2D C7 43 5F A9 64 3F D9 08 07 43 F5 F3 83
3C ED 88 88 DF C0 00 FF C0 00 00 42 6F DA 1D BB 19 99 9A 00 00
D9 34
```

#### Statistics Bar (Bottom)
- **Total frames:** 2298
- **Frames/sec:** 30.1986
- **Total bytes:** 156488
- **Bit rate (mbps):** 0.0157
- **Queued buffers:** 0

---

## Visual Design Elements

### Color Scheme
- **Primary Background:** Light gray (#F0F0F0)
- **Panel Background:** White
- **Active Elements:** Green (connected/defined states)
- **Graph Background:** White
- **Grid Lines:** Light gray
- **Data Lines:** Multi-color (blue, green, red, cyan, purple)

### Typography
- **Headers:** Bold, sans-serif
- **Labels:** Regular, sans-serif
- **Monospace:** Hexadecimal data display

### UI Components
- Dropdown menus with border styling
- Collapsible panels (expand/collapse icons)
- Tabbed navigation
- Real-time scrolling graphs
- Status indicators (colored backgrounds)
- Hyperlink-style navigation elements

---

## Functional Areas

### Input Controls
- Connection parameter configuration
- Protocol selection
- Device ID assignment
- Command transmission
- PMU and phasor selection

### Data Visualization
- Real-time frequency monitoring
- Multi-phasor angle comparison
- Configurable frame rate display
- Auto-scrolling time-series graphs

### Data Display
- Frame detail information
- Hexadecimal raw data view
- Performance statistics
- Connection status

---

## User Interaction Flow

1. **Configure Connection** → TCP/UDP/Serial/File tabs
2. **Set Protocol** → Select IEEE standard and device ID
3. **Connect** → Establish connection with PMU
4. **Monitor Data** → View real-time graphs and measurements
5. **Analyze Details** → Inspect frame-level data
6. **Send Commands** → Control PMU operation
7. **Disconnect** → Terminate connection

---

## Technical Specifications

- **Supported Protocols:** IEEE C37.118.2-2011
- **Connection Types:** TCP, UDP, Serial, File
- **Data Rate:** 30 frames/second (configurable)
- **Nominal Frequency:** 60 Hz
- **IP Stack:** IPv4/IPv6
- **Multicast Support:** Yes
- **Data Display Formats:** Hexadecimal, Decimal

---

*Template based on PMU Connection Tester interface design*
