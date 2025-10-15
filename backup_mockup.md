# Backup - Real-time Measurements Panel

## Real-time Measurements Panel (Populated after "Show" button click)
**Background:** Light gray box
**Title:** Instantaneous Measurements

### Voltage Phasors:
- **V1 (Bus 1):** `299.62 kV ∠ -73.52°` (magnitude and angle)
- **V2 (Bus 2):** `298.45 kV ∠ -72.18°`
- **V3 (Bus 3):** `300.12 kV ∠ -74.05°`

### Current Phasors:
- **I1 (Line 1):** `1250.5 A ∠ 45.23°`
- **I2 (Line 2):** `1180.2 A ∠ 46.15°`
- **I3 (Line 3):** `1305.8 A ∠ 44.92°`

### Frequency:
- **Freq:** `59.9630 Hz` (real-time, color-coded: green if within tolerance)
- **ROCOF:** `+0.012 Hz/s` (Rate of Change of Frequency)

### Power Measurements:
- **Power:** `-66.1256 MW` (blue text)
- **Vars:** `-10.8699 MVars` (blue text)
- **Power Factor:** `0.987 lagging`

### Visual Notes:
- Negative values in blue color
- Measurements in monospace/technical font
- Magnitude and angle displayed together for phasors
- Color-coded frequency: Green (59.95-60.05 Hz), Yellow (59.90-59.95 or 60.05-60.10), Red (outside range)
- Auto-scrolling list if more than 3 voltage/current phasors
- Updates in real-time at configured frame rate
- Collapsible panel indicators (▼/▶)
