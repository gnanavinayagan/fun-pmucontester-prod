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
