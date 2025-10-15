# PMU Data Visualizer - Technical Specification

## 1. Overview

### 1.1 Purpose
A desktop application to visualize real-time and historical PMU (Phasor Measurement Unit) data for grid monitoring and post-event analysis.

### 1.2 Core Functionality
- Real-time monitoring of PMU data streams
- Post-event analysis through playback of `.pmucapture` files
- Visualization of voltage and current phasors (magnitude and angles)

---

## 2. Data Specifications

### 2.1 PMU Data Characteristics
- **Data Type**: Time-synchronized voltage and current measurements
- **Sampling Rate**: 50 samples per second
- **Data Format**: IEEE C37.118-2 (communication protocol)
- **Number of PMUs**: 2 PMUs simultaneously
- **Data Elements**:
  - Voltage phasors (magnitude and angle)
  - Current phasors (magnitude and angle)
  - Frequency
  - Rate of change of frequency (ROCOF)
  - Breaker status (digital information)
  - Data quality flags
  - Time quality indicators

### 2.2 Data Source
- Real-time: Direct connection to PMU or PDC (Phasor Data Concentrator) via TCP/UDP
- Historical: `.pmucapture` files in IEEE C37.118 format

---

## 3. Functional Requirements

### 3.1 Real-Time Monitoring Mode

#### 3.1.1 Data Acquisition
- Connect to PMU or PDC via network (TCP/UDP)
- Receive and parse IEEE C37.118-2 data frames
- Process data at 50 Hz rate (100 data points/second for 2 PMUs)

#### 3.1.2 Visualization
- Display time-series charts for voltage and current phasors
- Show last 30 seconds of data (1,500 data points per PMU)
- Real-time scrolling display
- Automatic data discard after 30-second window

#### 3.1.3 Data Quality Display
- Display data quality flags in top-right corner for each PMU
- Show error handling indicators
- Display time quality status

### 3.2 Historical Playback Mode

#### 3.2.1 File Loading
- Load `.pmucapture` files containing historical PMU data
- Parse IEEE C37.118 format data

#### 3.2.2 Playback Controls
- Variable speed playback (user-controlled via slider)
- Support for speeds other than real-time (1x, 2x, 10x, etc.)
- Pause functionality
- Time navigation slider
- Display 30-second windows during playback

### 3.3 Configuration Management

#### 3.3.1 PMU Configuration Frames
- Store initial configuration frame from each PMU in a configuration file
- Monitor for configuration frame changes during operation
- When configuration change detected:
  - Stop current visualization
  - Capture and save new configuration to file
  - Reload with new configuration
  - Resume visualization

#### 3.3.2 Application Configuration
- **Timezone Settings**:
  - Configurable timezone selection
  - Default: UTC
  - Persistent setting (saved across sessions)
  - Can be changed by user at any time

---

## 4. Technical Architecture

### 4.1 Technology Stack

#### 4.1.1 Recommended Primary Stack
- **Framework**: PyQt5 or PyQt6
- **Visualization Library**: pyqtgraph (high-performance real-time plotting)
- **Language**: Python 3.8+

#### 4.1.2 Alternative Stacks (if performance issues arise)
- **Option 1**: C++/Qt with QCustomPlot
- **Option 2**: Electron + React with Plotly or D3.js

### 4.2 Component Architecture

#### 4.2.1 Threading Model
- **Main UI Thread**: GUI rendering and user interactions
- **Network Thread**: Real-time data reception and parsing
- **Playback Thread**: File reading and data parsing for historical mode
- **Visualization Thread**: Chart updates and rendering

#### 4.2.2 Core Components
1. **IEEE C37.118 Parser Library**
   - Parse configuration frames (C37.118-1)
   - Parse data frames
   - Parse header frames
   - Parse command frames
   - Handle frame type detection and routing
   
2. **Network Communication Module**
   - TCP/UDP socket management
   - Connection handling to PMU/PDC
   - Data stream buffering

3. **Configuration Manager**
   - Load/save configuration files
   - Detect configuration changes
   - Manage application settings (timezone, etc.)

4. **Data Buffer Manager**
   - Maintain 30-second rolling buffer
   - Handle data point insertion and deletion
   - Thread-safe data access

5. **Visualization Engine**
   - Real-time chart updates
   - Time-series plotting
   - Quality indicator display

6. **Playback Controller**
   - File parsing
   - Speed control
   - Timeline management

---

## 5. User Interface Requirements

### 5.1 Main Window Layout
- **Center**: Time-series charts for phasor data
  - Separate charts for voltage magnitude, voltage angle, current magnitude, current angle
  - Or combined charts per PMU
- **Top-Right**: Data quality indicators for each PMU
- **Bottom**: Timeline/playback controls (in playback mode)
- **Menu Bar**: File, Settings, View options

### 5.2 Display Elements

#### 5.2.1 For Each PMU
- Voltage magnitude chart
- Voltage angle chart
- Current magnitude chart
- Current angle chart
- Data quality status indicator
- PMU identifier/name

#### 5.2.2 Playback Controls (Historical Mode)
- Time slider
- Speed selector
- Play/Pause button
- Current timestamp display

### 5.3 Settings/Configuration Dialog
- Timezone selection dropdown
- Network connection settings (IP, Port)
- Configuration file path selection

---

## 6. Data Flow

### 6.1 Real-Time Mode
```
PMU/PDC → Network Socket → Parser → Data Buffer → Visualization
                                   ↓
                           Configuration Manager
```

### 6.2 Playback Mode
```
.pmucapture File → File Parser → Playback Controller → Data Buffer → Visualization
                                                      ↓
                                              Configuration Manager
```

---

## 7. Error Handling and Data Quality

### 7.1 Data Quality Indicators
- Valid/Invalid data flags
- Time quality status
- PMU synchronization status
- Configuration error indicators

### 7.2 Error Scenarios
- Network disconnection (real-time mode)
- Configuration frame mismatch
- Corrupt data frames
- File read errors (playback mode)
- Time synchronization issues

### 7.3 User Notifications
- Visual indicators for data quality issues
- Status bar messages
- Alert dialogs for critical errors

---

## 8. Performance Requirements

### 8.1 Real-Time Performance
- Handle 100 data points per second (2 PMUs × 50 Hz)
- Maximum 100ms latency from data reception to visualization update
- Smooth scrolling visualization without frame drops

### 8.2 Playback Performance
- Support variable speed playback up to 10x real-time
- Responsive UI during playback operations

---

## 9. File Formats

### 9.1 Input Files
- **`.pmucapture`**: IEEE C37.118 format PMU data dumps

### 9.2 Configuration Files
- **PMU Configuration**: Store parsed C37.118 configuration frames
- Format: JSON or binary (to be determined during implementation)
- Contents:
  - PMU ID and metadata
  - Phasor configurations
  - Sampling rate
  - Data format specifications

### 9.3 Application Configuration
- **Format**: JSON or INI file
- **Contents**:
  - Timezone setting
  - Network connection parameters
  - UI preferences
  - Last used configuration file paths

---

## 10. Future Considerations (Not in Initial Scope)

### 10.1 Potential Enhancements
- Support for more than 2 PMUs
- Data export functionality
- Frequency and ROCOF visualization
- Breaker status visualization
- Event detection and annotation
- Data recording in real-time mode
- Hot-swap configuration updates without stopping visualization
- Advanced playback features (frame-by-frame stepping, bookmark specific timestamps)

### 10.2 Open Questions for Future Resolution
1. **Time synchronization**: How to handle timestamp mismatches between two PMUs?
2. **Clock drift**: What tolerance is acceptable for time quality degradation?
3. **Multi-PMU synchronization**: Should data be interpolated if timestamps don't align perfectly?
4. **Configuration conflicts**: What if two PMUs report different sampling rates after config change?

---

## 11. Development Phases

### Phase 1: Core Parser Development
- Implement IEEE C37.118-2 parser library
- Configuration frame parsing and storage
- Data frame parsing

### Phase 2: Real-Time Mode
- Network communication module
- Threading architecture
- Basic visualization with pyqtgraph
- Data quality indicators

### Phase 3: Playback Mode
- File reading and parsing
- Playback controls
- Speed control implementation

### Phase 4: Polish and Testing
- UI refinement
- Error handling
- Performance optimization
- User testing and feedback

---

## 12. Success Criteria
- Successfully visualize real-time data from 2 PMUs at 50 Hz
- Smooth, responsive UI with no dropped frames
- Accurate parsing of IEEE C37.118-2 data
- Reliable playback of historical data files
- Clear indication of data quality issues
- Stable operation over extended monitoring periods