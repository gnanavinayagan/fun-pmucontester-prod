# Gap Analysis Prompt for PMU Data Visualizer

## Interview Context
- **Project**: PMU Data Visualizer
- **Date**: October 6, 2025
- **Interview Duration**: ~15 minutes
- **Purpose**: Identify gaps in thinking, assumptions, and missing considerations

---

## Gap Analysis Framework

Based on our interview, create a structured gap analysis showing:

1. **Assumptions I was making that need validation**
2. **Constraints I hadn't considered**
3. **Edge cases that could cause problems**
4. **Missing stakeholders or processes**
5. **Questions I need to research further**

---

## Gap Analysis Output

```yaml
gap_analysis:
  date: "2025-10-06"
  interview_duration: "15 minutes"
  project: "PMU Data Visualizer"
  
  discovered_assumptions:
    - assumption: "PMUs will always send data at exactly 50 Hz"
      risk: "high"
      validation_needed: "What happens if PMU sends data at variable rates or misses samples?"
      impact: "Visualization timing and buffer management could break"
      
    - assumption: "Network connection will be stable enough for continuous streaming"
      risk: "high"
      validation_needed: "Network reliability requirements, packet loss handling"
      impact: "Data gaps in visualization, potential data corruption"
      
    - assumption: "Both PMUs will use the same configuration format and version"
      risk: "medium"
      validation_needed: "Can PMUs have different IEEE C37.118 versions or configurations?"
      impact: "Parser may need to handle multiple configuration formats simultaneously"
      
    - assumption: "30 seconds is sufficient window for all use cases"
      risk: "medium"
      validation_needed: "User research on actual monitoring needs"
      impact: "May need configurable window size"
      
    - assumption: "Configuration changes are rare events"
      risk: "medium"
      validation_needed: "How often do configuration changes actually occur in practice?"
      impact: "Stop-and-reload approach may be too disruptive if changes are frequent"
      
    - assumption: "2 PMUs are sufficient for all monitoring scenarios"
      risk: "low"
      validation_needed: "Future scalability requirements"
      impact: "Architecture may need redesign for >2 PMUs"
      
    - assumption: "Desktop application is the preferred deployment model"
      risk: "low"
      validation_needed: "Would users prefer web-based or mobile access?"
      impact: "Major technology stack change"
      
    - assumption: "Users have sufficient hardware resources"
      risk: "low"
      validation_needed: "Target hardware specifications in actual deployment environments"
      impact: "Performance optimization priorities"

  missing_constraints:
    - constraint: "IEEE C37.118 version compatibility"
      impact: "Parser must handle C37.118-2005 vs C37.118-2011 vs C37.118-2014"
      urgency: "high"
      details: "Different versions have format differences"
      
    - constraint: "Network security and firewall requirements"
      impact: "May require VPN, specific ports, authentication"
      urgency: "high"
      details: "Power grid systems often have strict security requirements"
      
    - constraint: "Cybersecurity compliance (NERC CIP standards)"
      impact: "May require audit logs, access controls, secure communication"
      urgency: "high"
      details: "Critical infrastructure protection requirements"
      
    - constraint: "Real-time operating system requirements"
      impact: "May need deterministic timing guarantees"
      urgency: "medium"
      details: "Standard OS scheduling may not be sufficient"
      
    - constraint: "Data retention and audit requirements"
      impact: "May need to store data despite 'discard' strategy"
      urgency: "medium"
      details: "Regulatory or operational requirements for event reconstruction"
      
    - constraint: "Multi-monitor support for control room environments"
      impact: "UI design for large display walls or multiple screens"
      urgency: "low"
      details: "Control rooms often use multi-monitor setups"
      
    - constraint: "License management for commercial deployment"
      impact: "Need licensing strategy if deployed commercially"
      urgency: "low"
      details: "PyQt has GPL/commercial licensing considerations"
      
    - constraint: "Internationalization requirements"
      impact: "May need support for multiple languages and units"
      urgency: "low"
      details: "Global deployment considerations"

  unidentified_edge_cases:
    - scenario: "PMU clock drift or GPS signal loss"
      consequence: "Timestamps become unreliable, sync between PMUs lost"
      mitigation_needed: "Time quality monitoring, out-of-sync detection and alerts"
      severity: "critical"
      
    - scenario: "Network packet reordering or delayed packets"
      consequence: "Data points arrive out of sequence, visualization shows wrong temporal relationships"
      mitigation_needed: "Sequence number tracking, reordering buffer, timestamp validation"
      severity: "high"
      
    - scenario: "Partial frame reception (incomplete TCP packets)"
      consequence: "Parser fails or crashes on malformed data"
      mitigation_needed: "Robust frame boundary detection, buffer management for partial frames"
      severity: "high"
      
    - scenario: "Configuration frame arrives mid-stream during active visualization"
      consequence: "Current approach stops visualization, but what if during critical event?"
      mitigation_needed: "Graceful degradation or queued configuration changes"
      severity: "high"
      
    - scenario: "PMU sends data faster than visualization can render"
      consequence: "Buffer overflow, dropped frames, memory issues"
      mitigation_needed: "Backpressure mechanism, frame dropping strategy"
      severity: "high"
      
    - scenario: "Playback file is extremely large (days of data at 50 Hz)"
      consequence: "Memory exhaustion, slow file loading, slider unresponsive"
      mitigation_needed: "Streaming file reader, index-based random access"
      severity: "medium"
      
    - scenario: "User changes timezone while data is actively streaming"
      consequence: "Timestamp display inconsistency, potential visualization glitches"
      mitigation_needed: "Hot-reload timezone with retroactive conversion"
      severity: "medium"
      
    - scenario: "Both PMUs fail/disconnect simultaneously"
      consequence: "Empty visualization, unclear status"
      mitigation_needed: "Clear 'no data' state, connection recovery procedures"
      severity: "medium"
      
    - scenario: "Daylight saving time transitions during data collection"
      consequence: "Timestamp confusion, potential 1-hour gaps or overlaps in display"
      mitigation_needed: "UTC-based internal storage, proper DST handling in display"
      severity: "medium"
      
    - scenario: "User scrubs playback slider rapidly"
      consequence: "Parser overwhelmed with seek requests, UI freezes"
      mitigation_needed: "Debouncing, seek request throttling"
      severity: "low"
      
    - scenario: "PMU sends analog/digital channels that aren't in configuration"
      consequence: "Parser fails or ignores unexpected data"
      mitigation_needed: "Defensive parsing, unknown channel handling"
      severity: "low"
      
    - scenario: "Playback of data from different hemisphere (different frequency baseline)"
      consequence: "50 Hz vs 60 Hz data, different normal operating ranges"
      mitigation_needed: "Auto-detect or configurable frequency baseline"
      severity: "low"

  missing_stakeholders:
    - stakeholder: "System operators / end users"
      impact: "Actual workflow and usability requirements unknown"
      required_action: "User interviews, workflow analysis, usability testing"
      priority: "critical"
      
    - stakeholder: "IT/Network security team"
      impact: "Network access, firewall rules, security policies"
      required_action: "Security review, network architecture approval"
      priority: "high"
      
    - stakeholder: "Compliance/regulatory team"
      impact: "NERC CIP, regional grid reliability standards"
      required_action: "Compliance review before deployment"
      priority: "high"
      
    - stakeholder: "PMU vendors"
      impact: "Device-specific quirks, implementation variations"
      required_action: "Vendor documentation review, compatibility testing"
      priority: "high"
      
    - stakeholder: "Maintenance/support team"
      impact: "Troubleshooting, logging, diagnostics requirements"
      required_action: "Define support tools, logging strategy, diagnostics features"
      priority: "medium"
      
    - stakeholder: "Training/documentation team"
      impact: "User training materials, documentation needs"
      required_action: "Coordinate training requirements early"
      priority: "medium"
      
    - stakeholder: "Data analysts/engineers"
      impact: "Data export formats, analysis tool integration"
      required_action: "Define data export requirements"
      priority: "low"
      
    - stakeholder: "Executive stakeholders"
      impact: "ROI justification, budget approval, timeline expectations"
      required_action: "Present business case, project plan"
      priority: "low"

  research_questions:
    - category: "Technical"
      questions:
        - "What are the actual performance characteristics of IEEE C37.118 parsers?"
        - "What existing IEEE C37.118 parser libraries are available (even commercial)?"
        - "What's the typical network latency between PMU/PDC and monitoring systems?"
        - "How do commercial PMU visualization tools handle configuration changes?"
        - "What's the typical size of .pmucapture files for different time durations?"
        - "What frame rates can pyqtgraph reliably sustain on target hardware?"
        - "How do we handle byte order (endianness) in IEEE C37.118?"
        
    - category: "User Experience"
      questions:
        - "What is the maximum acceptable latency for real-time visualization?"
        - "How do users want to interact with data quality issues?"
        - "What's the typical duration of post-mortem analysis sessions?"
        - "Do users need to compare current data with historical baselines?"
        - "How do users currently perform PMU data analysis (existing workflows)?"
        - "What alarms or notifications do users need?"
        - "Should the tool support annotation or event marking?"
        
    - category: "Operational"
      questions:
        - "What's the typical uptime requirement for monitoring systems?"
        - "How often do PMU configurations actually change?"
        - "What are the failure modes of PMUs and PDCs?"
        - "What's the incident response process when PMU data is lost?"
        - "How is the tool deployed (per workstation, shared server, etc.)?"
        - "What backup/redundancy exists for PMU data streams?"
        - "Who performs system maintenance and updates?"
        
    - category: "Standards and Compliance"
      questions:
        - "Which specific IEEE C37.118 version is most commonly deployed?"
        - "Are there regional variations in PMU data formats?"
        - "What NERC CIP requirements apply to monitoring tools?"
        - "What audit logging is required?"
        - "Are there data privacy concerns with synchrophasor data?"
        - "What testing/certification is required before deployment?"
        
    - category: "Performance and Scalability"
      questions:
        - "What happens if we need to scale beyond 2 PMUs?"
        - "Can the architecture support distributed deployments?"
        - "What's the data rate during fault conditions (may be higher)?"
        - "How much network bandwidth is required per PMU?"
        - "What's the impact of network jitter on visualization quality?"
        
    - category: "Integration"
      questions:
        - "What other systems need to integrate with this tool?"
        - "Do we need to export data to SCADA or EMS systems?"
        - "Should the tool integrate with alarm management systems?"
        - "Are there existing databases that need to be queried?"
        - "How does this fit into the overall control room architecture?"

  prioritized_next_steps:
    immediate_actions:
      - action: "Validate IEEE C37.118 version requirements with stakeholders"
        reason: "Critical for parser development"
        estimated_effort: "1 day"
        
      - action: "Test pyqtgraph performance with 100 points/second"
        reason: "Validate technology choice"
        estimated_effort: "2 days"
        
      - action: "Research existing IEEE C37.118 parser libraries"
        reason: "May save weeks of development"
        estimated_effort: "3 days"
        
      - action: "Interview 3-5 potential users about workflows"
        reason: "Validate use cases and requirements"
        estimated_effort: "1 week"
        
    short_term_actions:
      - action: "Prototype network data reception and buffering"
        reason: "De-risk critical path"
        estimated_effort: "1 week"
        
      - action: "Design comprehensive error handling strategy"
        reason: "Missing from current spec"
        estimated_effort: "3 days"
        
      - action: "Review NERC CIP compliance requirements"
        reason: "May impact architecture"
        estimated_effort: "1 week"
        
      - action: "Create test data sets with edge cases"
        reason: "Enable robust testing"
        estimated_effort: "1 week"
        
    long_term_actions:
      - action: "Plan scalability beyond 2 PMUs"
        reason: "Future-proofing"
        estimated_effort: "2 weeks"
        
      - action: "Design data export and integration APIs"
        reason: "Ecosystem integration"
        estimated_effort: "2 weeks"
        
      - action: "Evaluate commercial alternatives and competitive analysis"
        reason: "Ensure we're building the right thing"
        estimated_effort: "1 week"

  critical_risks:
    - risk: "IEEE C37.118 parser complexity underestimated"
      probability: "high"
      impact: "critical"
      mitigation: "Research existing libraries, prototype early, allocate contingency time"
      
    - risk: "Real-time performance requirements not achievable with Python"
      probability: "medium"
      impact: "critical"
      mitigation: "Early performance testing, have C++ fallback plan"
      
    - risk: "Network reliability assumptions invalid in production"
      probability: "medium"
      impact: "high"
      mitigation: "Design robust error handling and recovery mechanisms"
      
    - risk: "User requirements not fully understood"
      probability: "medium"
      impact: "high"
      mitigation: "User research before finalizing design"
      
    - risk: "Security/compliance requirements force major redesign"
      probability: "low"
      impact: "critical"
      mitigation: "Early stakeholder engagement with security/compliance teams"

  opportunities:
    - opportunity: "Reusable IEEE C37.118 parser library"
      benefit: "Could be used in other projects or open-sourced"
      effort: "medium"
      
    - opportunity: "Platform for additional analysis features"
      benefit: "Foundation for future enhancements"
      effort: "low"
      
    - opportunity: "Integration with existing grid management systems"
      benefit: "Increased value proposition"
      effort: "high"
      
    - opportunity: "Cloud-based deployment option"
      benefit: "Easier deployment and maintenance"
      effort: "high"
```

---

## Usage Instructions

1. Review each section of the gap analysis
2. Prioritize gaps based on risk and impact
3. Create action items for high-priority gaps
4. Update the specification document to address identified gaps
5. Schedule stakeholder meetings to validate assumptions
6. Add research questions to project backlog
7. Revisit gap analysis periodically as project evolves

---

## Notes

This gap analysis was generated based on a brief interview and should be treated as a starting point. Additional gaps will likely emerge during:
- Detailed design phase
- Prototyping and proof-of-concept work
- User research and requirements gathering
- Security and compliance reviews
- Integration planning
- Field testing

Schedule regular gap analysis reviews throughout the project lifecycle.
