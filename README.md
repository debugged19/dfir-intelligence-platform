AI‑Assisted DFIR Intelligence Platform
A collaborative Digital Forensics and Incident Response (DFIR) platform designed to automate forensic log analysis, reconstruct cyber‑attack timelines, evaluate incident severity, and generate explainable incident intelligence.

The platform integrates forensic infrastructure engineering with automated incident intelligence analytics, enabling structured investigation workflows from raw log ingestion to final forensic reporting and visualization.

This project demonstrates how DFIR processes can be partially automated through structured data pipelines and analytical reasoning modules.

Project Repository
This repository contains my implementation and documentation of the AI‑Assisted DFIR Intelligence Platform developed collaboratively with Aaryamaan Parlikar.

Original collaboration:
DFIR platform backend and intelligence modules developed jointly.

This repository documents:

The full project implementation

My contributions to the system

Architecture and methodology

End‑to‑end pipeline execution

Project Objectives
The goal of this project was to design a system capable of:

• Ingesting structured forensic logs
• Persistently storing evidence in a case‑based database
• Reconstructing chronological attack timelines
• Automatically assessing incident severity
• Generating explainable forensic reasoning
• Mapping events to cyber‑attack phases
• Producing structured forensic reports
• Visualizing incident intelligence through a dashboard

System Architecture
The platform follows a layered architecture separating forensic infrastructure from intelligence analytics.

JSON Logs
   │
   ▼
Log Ingestion Module
   │
   ▼
Case-Based SQLite Database
   │
   ▼
Timeline Reconstruction Engine
   │
   ▼
Incident Intelligence Engine
   ├── Severity Scoring
   ├── Explanation Engine
   └── Attack Phase Correlator
   │
   ▼
Forensic Report Generator
   │
   ▼
SOC‑Style Visualization Dashboard
This architecture ensures modular design and clear separation of system responsibilities.

Features
Automated Log Ingestion
Structured JSON forensic logs are automatically parsed and inserted into the case-based database.

Case-Based Evidence Storage
Evidence is organized by investigation case using a SQLite database schema.

Attack Timeline Reconstruction
The system reconstructs chronological attack progression from stored events.

Incident Severity Scoring
A weighted scoring model evaluates the severity of detected incidents.

Explainable Forensic Reasoning
Severity classifications are accompanied by human-readable explanations.

Attack Phase Correlation
Events are mapped to cyber attack lifecycle phases such as:

Initial Access

Execution

Command and Control

Automated Forensic Report Generation
Structured JSON forensic reports are generated automatically.

SOC-Style Dashboard
A visualization dashboard displays incident severity, explanations, and reconstructed timelines.

Example Output
Example pipeline output:

=== DFIR FULL PIPELINE TEST STARTED ===

[1] Creating case...
[2] Ingesting logs...
[3] Fetching timeline events...
Events loaded: 3

===== RESULTS =====

SEVERITY:
HIGH

EXPLANATION:
Severity is HIGH.
Reasons:
- Suspicious process executed
- External connection detected

TIMELINE:
{'timestamp': '2026-01-25 10:00', 'event_type': 'admin_login', 'phase': 'Initial Access'}
{'timestamp': '2026-01-25 10:05', 'event_type': 'suspicious_process', 'phase': 'Execution'}
{'timestamp': '2026-01-25 10:10', 'event_type': 'external_connection', 'phase': 'Command and Control'}

=== PIPELINE SUCCESSFULLY COMPLETED ===
This demonstrates full automation of forensic event processing and incident intelligence generation.

Technologies Used
Python
SQLite
Streamlit
Git
JSON

Running the Project
Clone the repository:

git clone https://github.com/ghateannanya/dfir-intelligence-platform.git
Navigate to the project folder:

cd dfir-intelligence-platform
Run the full pipeline test:

python -m tests.test_full_pipeline
Run the visualization dashboard:

streamlit run dashboard/app.py
My Contributions
My primary focus was on the Incident Intelligence and Analytics layer of the DFIR platform.

Intelligence Modules
• Implemented the Severity Scoring Engine to quantify incident risk
• Developed the Explanation Engine for human-readable forensic reasoning
• Built the Attack Phase Correlation Engine to reconstruct attack progression

Intelligence Integration
• Integrated analytics modules into the Incident Intelligence Engine
• Designed structured intelligence output combining severity, explanations, and timeline analysis

Reporting
• Implemented the Automated Forensic Report Generator producing structured JSON investigation reports

Visualization
• Developed a SOC-style Streamlit dashboard for displaying incident intelligence results

System Validation
• Performed end-to-end pipeline validation ensuring backend and intelligence modules operate correctly together

Collaboration
This project was developed collaboratively with Aaryamaan Parlikar.

Aaryamaan's Contributions
• Backend infrastructure architecture
• Case-based database schema design
• JSON log ingestion pipeline
• Timeline reconstruction engine
• Backend orchestration layer
• Centralized logging system

Annanya's Contributions (This Repository)
• Severity scoring algorithm
• Explainable forensic reasoning module
• Attack phase correlation engine
• Incident intelligence orchestration
• Automated forensic report generation
• Visualization dashboard development
• Full pipeline validation and documentation

Project Significance
This project demonstrates how digital forensic workflows can be partially automated using structured evidence pipelines and analytical intelligence modules.

The system transforms raw log data into actionable incident intelligence by:

reconstructing attack timelines

evaluating incident severity

explaining forensic conclusions

producing structured investigative outputs

This approach highlights the potential of combining forensic engineering with automated analytical reasoning.

Future Work
Planned improvements for future development phases include:

• Machine learning based anomaly detection
• Advanced visualization and attack graphs
• Real-time log streaming support
• Scalable distributed storage
• Automated threat intelligence integration

License
This project is developed for educational and research purposes.