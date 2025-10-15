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
