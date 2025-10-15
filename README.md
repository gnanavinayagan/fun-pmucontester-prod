# PMU Connection Tester & Data Visualizer

A comprehensive application for testing PMU (Phasor Measurement Unit) connections and visualizing phasor measurement data in power systems.

## Overview

The PMU Connection Tester & Data Visualizer is a dual-purpose tool designed to help engineers and technicians:
- **Test and validate** PMU connections, data streams, and troubleshoot communication issues
- **Visualize and analyze** real-time and historical PMU data for power system monitoring and analysis

This integrated solution provides both connection testing capabilities and advanced data visualization tools for comprehensive PMU data management.

## Features

### Connection Testing & Validation
- **Connection Testing**: Verify PMU connectivity and establish stable connections
- **Data Validation**: Validate PMU data streams for accuracy and completeness
- **Real-time Monitoring**: Monitor PMU data in real-time with configurable refresh rates
- **Error Detection**: Identify and report connection errors, data anomalies, and communication issues
- **Multiple Protocol Support**: Support for various PMU communication protocols
- **Logging & Reporting**: Generate detailed logs and reports for analysis

### Data Visualization & Analysis
- **Real-time Visualization**: Live phasor diagrams, frequency plots, and voltage/current waveforms
- **Historical Data Analysis**: Time-series analysis with customizable time ranges
- **Interactive Dashboards**: Multi-panel displays for comprehensive system monitoring
- **Phasor Diagrams**: Vector representation of voltage and current phasors
- **Frequency & Angle Plots**: Real-time frequency and phase angle monitoring
- **Power Flow Visualization**: Visual representation of power flow across the network
- **Data Export**: Export visualizations and data in multiple formats (PNG, PDF, CSV)
- **Customizable Views**: Configurable layouts, colors, and display options

## Requirements

### System Requirements
- Python 3.8+
- 4GB RAM minimum (8GB recommended for large datasets)
- Network connectivity to PMU devices
- Appropriate security credentials and permissions

### Python Dependencies
- **Visualization**: matplotlib, plotly, bokeh, dash
- **Data Processing**: pandas, numpy, scipy
- **Networking**: requests, socket, asyncio
- **GUI**: tkinter, PyQt5, or web-based interface
- **Protocols**: pyshark, scapy (for network protocol analysis)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd fun-pmucontester
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure the application:
   ```bash
   cp config.example.py config.py
   # Edit config.py with your PMU settings
   ```

## Usage

### Basic Usage

**Connection Testing Mode:**
```bash
python pmu_tester.py
```

**Data Visualization Mode:**
```bash
python pmu_visualizer.py
```

**Integrated Mode (Both Functions):**
```bash
python pmu_app.py
```

### Command Line Options

**Connection Tester:**
```bash
python pmu_tester.py --help
python pmu_tester.py --config config.yaml
python pmu_tester.py --pmu-ip 192.168.1.100 --port 4712
```

**Data Visualizer:**
```bash
python pmu_visualizer.py --data-source file.csv
python pmu_visualizer.py --real-time --pmu-id PMU001
python pmu_visualizer.py --export-format png --output-dir ./exports
```

### GUI Modes

**Connection Testing GUI:**
```bash
python gui_tester.py
```

**Data Visualization GUI:**
```bash
python gui_visualizer.py
```

**Integrated GUI (Recommended):**
```bash
python gui_main.py
```

## Configuration

The application can be configured through:

- **Configuration files** (YAML/JSON)
- **Command line arguments**
- **Environment variables**
- **GUI settings panel**

### Example Configuration

```yaml
pmu_connections:
  - name: "PMU-01"
    ip_address: "192.168.1.100"
    port: 4712
    protocol: "IEC61850"
    timeout: 30
  - name: "PMU-02"
    ip_address: "192.168.1.101"
    port: 4712
    protocol: "IEEE1344"
    timeout: 30

visualization:
  refresh_rate: 1000  # milliseconds
  chart_types: ["phasor", "frequency", "voltage", "current"]
  export_formats: ["png", "pdf", "svg"]
  dashboard_layout: "4_panel"  # 1_panel, 2_panel, 4_panel, custom
  
data_storage:
  enable_history: true
  history_duration: "24h"  # 1h, 6h, 24h, 7d, 30d
  data_format: "csv"  # csv, json, hdf5
  compression: true

logging:
  level: "INFO"
  file: "pmu_app.log"
  max_size: "10MB"
  backup_count: 5

testing:
  auto_retry: true
  max_retries: 3
  test_interval: 60
```

## Application Modes

### Connection Testing Modes

#### 1. Connection Test
- Verify network connectivity
- Check port accessibility
- Validate authentication

#### 2. Data Quality Test
- Monitor data stream continuity
- Validate data format and structure
- Check for missing or corrupted data

#### 3. Performance Test
- Measure latency and throughput
- Monitor resource utilization
- Performance benchmarking

#### 4. Stress Test
- High-frequency data requests
- Long-duration testing
- System stability verification

### Data Visualization Modes

#### 1. Real-time Visualization
- Live phasor diagrams
- Continuous frequency monitoring
- Real-time voltage/current plots
- Dynamic power flow visualization

#### 2. Historical Analysis
- Time-series data analysis
- Trend identification
- Comparative analysis across time periods
- Statistical analysis and reporting

#### 3. Interactive Dashboards
- Multi-panel monitoring displays
- Customizable layouts
- Alarm and alert visualization
- System status overview

#### 4. Export and Reporting
- Generate reports in multiple formats
- Export visualizations for documentation
- Data export for external analysis
- Automated report generation

## Supported Protocols

- **IEC 61850** - International standard for power utility communications
- **IEEE 1344** - IEEE standard for synchrophasors
- **IEEE C37.118** - IEEE standard for synchrophasor measurements
- **Custom protocols** - Extensible framework for proprietary protocols

## Output and Reporting

### Log Files
- Connection status logs
- Data quality reports
- Error and exception logs
- Performance metrics

### Reports
- HTML/PDF test reports
- CSV data exports
- Real-time dashboards
- Historical trend analysis

## Troubleshooting

### Common Issues

1. **Connection Timeouts**
   - Check network connectivity
   - Verify PMU IP address and port
   - Confirm firewall settings

2. **Authentication Failures**
   - Verify credentials
   - Check certificate validity
   - Confirm user permissions

3. **Data Quality Issues**
   - Validate PMU configuration
   - Check data format compatibility
   - Monitor system resources

### Debug Mode

Enable debug logging for detailed troubleshooting:
```bash
python pmu_tester.py --debug --log-level DEBUG
```

## Development

### Project Structure
```
fun-pmucontester/
├── src/                    # Source code
│   ├── core/              # Core functionality
│   │   ├── connection/    # Connection testing modules
│   │   └── visualization/ # Data visualization modules
│   ├── protocols/         # Protocol implementations
│   ├── gui/               # GUI components
│   │   ├── tester/        # Connection tester GUI
│   │   └── visualizer/    # Data visualizer GUI
│   ├── visualization/     # Visualization engines
│   │   ├── charts/        # Chart implementations
│   │   ├── dashboards/    # Dashboard components
│   │   └── exporters/     # Export functionality
│   └── utils/             # Utility functions
├── tests/                 # Test suites
│   ├── connection/        # Connection testing tests
│   └── visualization/     # Visualization tests
├── docs/                  # Documentation
├── config/                # Configuration files
├── data/                  # Sample data files
├── exports/               # Export output directory
└── logs/                  # Log files
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

### Testing

Run the test suite:
```bash
python -m pytest tests/
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For support and questions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation wiki

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes and version history.

## Acknowledgments

- IEEE standards for PMU protocols
- Power system monitoring community
- Open source contributors
