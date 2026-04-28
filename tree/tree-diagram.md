```mermaid
graph TD
    START --> A1_OPEN
    A1_OPEN --> A1_D1
    A1_D1 --> A1_Q_AGENCY_HIGH
    A1_D1 --> A1_Q_AGENCY_LOW
    A1_Q_AGENCY_HIGH --> A1_R_INT
    A1_Q_AGENCY_LOW --> A1_R_EXT
    A1_R_INT --> BRIDGE_1_2
    A1_R_EXT --> BRIDGE_1_2B
    BRIDGE_1_2 --> A2_OPEN
    BRIDGE_1_2B --> A2_OPEN