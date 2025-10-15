# PMU Welcome Screen

```
┌────────────────────────────────────────────────────────────────┐
│  👋 Welcome to PMU Tester! Let's get you set up               │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  🤖 Hey there! I'm PMU Tester Setup Assistant.                │
│                                                                │
│     Before we connect to your PMU, let me configure           │
│     your connection settings so everything works              │
│     smoothly.                                                 │
│                                                                │
│     What's the IP address of your PMU device?                 │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ 💭 [Type IP address, e.g., 192.168.1.100]               │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
│     Press Enter to continue →                                 │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

## Design Elements

### Layout
- **Container:** Full-width card with rounded borders
- **Header:** Blue gradient background with welcome message
- **Content:** Centered text with emoji icons
- **Input:** Single text field for IP address entry
- **Footer:** Navigation hint

### Color Scheme
- Background: Dark gradient (#0f172a → #1e293b)
- Border: Blue (#3b82f6)
- Header: Dark blue (#1e40af)
- Text: Light gray (#94a3b8)
- Accent: Light blue (#60a5fa)

### Typography
- Font: Monospace
- Header: 18px bold
- Body: 14px regular
- Input placeholder: 14px muted

### Interactions
- Input field accepts IP address format
- Enter key submits and proceeds to next screen
- Tab navigation supported
- ESC to cancel/go back

### Accessibility
- High contrast text
- Clear focus indicators
- Keyboard navigation
- Screen reader friendly labels

---

**File:** pmu_welcome.svg
**Purpose:** Initial setup screen
**Next Screen:** Connection configuration
