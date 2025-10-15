# PMU Connection Setup

```
┌────────────────────────────────────────────────────────────────────────┐
│  ⚡ PMU Connection Configuration                                       │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  📡 Connection Type:                                                   │
│                                                                        │
│  ┌──────────────────────────┐  ┌──────────────────────────┐           │
│  │  ⦿ TCP                   │  │  ○ UDP                   │           │
│  └──────────────────────────┘  └──────────────────────────┘           │
│                                                                        │
│  🌐 Host IP (PMU):                                                     │
│  ┌──────────────────────────────────────────────────────────────────┐ │
│  │ 127.0.0.1                                                        │ │
│  └──────────────────────────────────────────────────────────────────┘ │
│                                                                        │
│  🔌 Remote Port (PMU):                                                 │
│  ┌───────────────────────┐                                            │
│  │ 5000                  │                                            │
│  └───────────────────────┘                                            │
│                                                                        │
│  📋 Protocol:                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐ │
│  │ IEEE C37.118.2-2011 (Synchrophasor)                          ▼  │ │
│  └──────────────────────────────────────────────────────────────────┘ │
│                                                                        │
│                                                                        │
│  ● Disconnected                           ┌─────────┐  ┌─────────┐   │
│                                           │ Connect │  │ Cancel  │   │
│                                           └─────────┘  └─────────┘   │
└────────────────────────────────────────────────────────────────────────┘
```

## Design Elements

### Layout
- **Container:** Wide card with blue border
- **Sections:** Vertically stacked configuration fields
- **Controls:** Bottom-aligned action buttons
- **Status:** Bottom-left connection indicator

### Form Fields

#### Connection Type (Radio Buttons)
- **TCP** (Selected - filled circle ⦿)
- **UDP** (Unselected - hollow circle ○)
- Side-by-side layout
- Highlighted border when selected

#### Host IP (Text Input)
- Full width input field
- Placeholder: IP address format
- Default: 127.0.0.1 (localhost)
- Validation: IPv4/IPv6 format

#### Remote Port (Number Input)
- Medium width input field
- Default: 5000
- Range: 1-65535
- Validation: Numeric only

#### Protocol (Dropdown)
- Full width select field
- Options:
  - IEEE C37.118.2-2011 (Synchrophasor)
  - IEEE C37.118-2005 (Legacy Synchrophasor)
  - IEC 61850-90-5 (GOOSE/Sampled Values)
  - DNP3 (Distributed Network Protocol)
  - Modbus TCP
  - BPA PDCstream
  - SEL Fast Message

### Action Buttons

#### Connect Button
- **Style:** Primary blue background
- **State:** Enabled when form valid
- **Action:** Initiates connection to PMU
- **Keyboard:** Enter key

#### Cancel Button
- **Style:** Secondary gray background
- **Action:** Returns to previous screen
- **Keyboard:** ESC key

### Status Indicator
- **Red circle (●):** Disconnected
- **Green circle (●):** Connected
- **Yellow circle (●):** Connecting...
- **Text label:** Shows current state

## Color Scheme

### Elements
- Card background: #1e293b → #0f172a gradient
- Card border: #3b82f6 (blue)
- Header: #1e40af (dark blue)
- Input fields: #0f172a (dark)
- Input borders: #475569 (gray)
- Selected radio: #3b82f6 (blue fill)
- Connect button: #3b82f6 (blue)
- Cancel button: #0f172a (dark) with gray border

### Text
- Headers: #60a5fa (light blue)
- Labels: #94a3b8 (gray)
- Input text: #e2e8f0 (light gray)
- Status text: #94a3b8 (gray)

## Validation Rules

### Host IP
- Required field
- Must be valid IPv4 or IPv6 format
- Examples: 192.168.1.100, 127.0.0.1, 10.0.0.50

### Remote Port
- Required field
- Must be numeric
- Range: 1-65535
- Common PMU ports: 4712, 5000, 8800

### Protocol
- Required selection
- Default: IEEE C37.118.2-2011

## User Flow

1. **Select connection type** (TCP/UDP)
2. **Enter Host IP** of PMU device
3. **Enter Remote Port** (default: 5000)
4. **Select Protocol** from dropdown
5. **Click Connect** to establish connection
6. System validates inputs
7. Connection attempt begins
8. On success: Navigate to dashboard
9. On failure: Show error message, stay on screen

## Error Handling

### Invalid IP Address
```
┌────────────────────────────────────┐
│ ⚠️  Invalid IP Address Format      │
│                                    │
│ Please enter a valid IPv4 or IPv6  │
│ address (e.g., 192.168.1.100)      │
│                                    │
│           [ OK ]                   │
└────────────────────────────────────┘
```

### Connection Failed
```
┌────────────────────────────────────┐
│ ❌ Connection Failed                │
│                                    │
│ Unable to connect to PMU at        │
│ 127.0.0.1:5000                     │
│                                    │
│ Check network settings and try     │
│ again.                             │
│                                    │
│      [ Retry ]    [ Cancel ]       │
└────────────────────────────────────┘
```

## Keyboard Shortcuts

- **Tab:** Navigate between fields
- **Shift+Tab:** Navigate backwards
- **Space:** Toggle radio buttons
- **Enter:** Submit form (Connect)
- **ESC:** Cancel and go back
- **Alt+C:** Focus Connect button
- **Alt+X:** Cancel

## Accessibility

- All form fields have labels
- Tab order is logical (top to bottom)
- Focus indicators visible
- Error messages announced to screen readers
- ARIA labels for interactive elements
- High contrast mode support

---

**File:** pmu_connection_setup.svg
**Purpose:** Configure PMU connection parameters
**Previous Screen:** Welcome screen
**Next Screen:** PMU dashboard (on successful connection)
