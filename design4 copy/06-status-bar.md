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
