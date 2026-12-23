                           QA Signals
                    (tests, CI logs, events)
                                 │
                                 │
                                 ▼
                       Event Ingestion Layer
                                 │
                                 ▼
                           Event Database
                          (TestEvent table)
                                 │
                                 ▼
                         Evidence Builder
                   (normalizes raw QA signals)
                                 │
                                 ▼
                          Evidence Layer
                                 │
                                 ▼
                 ┌─────────────────────────────────┐
                 │        Silent Whisper Core      │
                 │                                 │
                 │  1️⃣ Pattern Detector            │
                 │     Detect repeated failures     │
                 │                                 │
                 │             │                   │
                 │             ▼                   │
                 │  2️⃣ Failure Correlation Engine │
                 │     Detect related failures     │
                 │                                 │
                 │             │                   │
                 │             ▼                   │
                 │  3️⃣ Root Cause Engine          │
                 │     Infer likely root causes    │
                 │                                 │
                 │             │                   │
                 │             ▼                   │
                 │  4️⃣ Risk Engine                │
                 │     Compute system risk         │
                 │                                 │
                 │             │                   │
                 │             ▼                   │
                 │  5️⃣ Component Instability      │
                 │     Detect unstable components  │
                 │                                 │
                 │             │                   │
                 │             ▼                   │
                 │  6️⃣ Failure Frequency Engine   │
                 │     Detect failure trends       │
                 │                                 │
                 └─────────────────────────────────┘
                                 │
                                 ▼
                        Intelligence Layer
                         (API Aggregation)
                                 │
                                 ▼
                       Intelligence Endpoints