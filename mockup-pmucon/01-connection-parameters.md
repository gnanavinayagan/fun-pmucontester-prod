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
