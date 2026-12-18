# Hardware Installation & Rack & Stack Procedures (DRAFT)

**📍 Project Flowchart Phases:**
- **Phase 1 (Govern & Design)** — Weeks 1-4: Rack power and space planning, layout diagrams
- **Phase 3 (Implement & Validate)** — Weeks 9-11: Physical installation, cabling, verification
- **Phase 4 (Transition & Improve)** — Week 16-17: Documentation, operations handover

👉 **[See Phase Mapping Guide](phase-mapping-guide.md)** for complete project flowchart cross-reference

## Overview
- Rack layout diagrams (front/back views)
- Cable management standards
- Power distribution and load balancing
- Network cable labeling and organization
- Fiber optic termination procedures
- Safety procedures (ESD, electrical)
- Installation sequencing (minimize SPOF)
- Sign-off checklist per rack

## Rack Power & Space Planning

### Power Calculations

**Step 1: Equipment Power Requirements**

```
Equipment          | Quantity | Watts/Unit | Total Watts
-------------------|----------|-----------|-------------
Spine Switch       | 2        | 7,200     | 14,400
Leaf Switch        | 4        | 3,500     | 14,000
Firewall (HA pair) | 2        | 4,000     | 8,000
Load Balancer      | 2        | 3,500     | 7,000
Router             | 1        | 2,500     | 2,500
Management Console | 1        | 500       | 500
                   |          |           | --------
TOTAL POWER        |          |           | 46,400 W
```

**Step 2: PDU Sizing**

```
Total Power: 46,400 W
Add 20% overhead (redundancy, growth): 55,680 W
Add 15% cooling inefficiency: 64,032 W (≈ 64 kW)

PDU Options:
- 48A @ 208V = 16.8 kW (too small)
- 2× 48A @ 208V = 33.6 kW (too small)
- 3× 48A @ 208V = 50.4 kW (minimum acceptable)
- 4× 48A @ 208V = 67.2 kW (recommended)

RECOMMENDATION: 2 PDUs × 48A @ 208V
  - Each PDU: 33.6 kW
  - Total capacity: 67.2 kW
  - Headroom for future growth: 3.2 kW (5%)
  - Redundancy: Either PDU can handle load
```

**Step 3: Power Distribution per Rack**

```
Rack A (Switches & Spines):
  - Spine-01: 7,200 W
  - Spine-02: 7,200 W
  - Leaf-01-04: 14,000 W
  Total: 28,400 W
  PDU Port Assignment: PDU-A Ports 1-16 (uses ~14 of 24 ports)

Rack B (Security & Load Balancing):
  - Firewall-01: 4,000 W
  - Firewall-02: 4,000 W
  - Load Balancer-01: 3,500 W
  - Load Balancer-02: 3,500 W
  - Router: 2,500 W
  Total: 17,500 W
  PDU Port Assignment: PDU-B Ports 1-12 (uses ~10 of 24 ports)
```

**Step 4: Power Cable Planning**

```
Power Cable Specifications:
- C13/C14 cables (standard 110V equipment): 20A max
- PDU Port Capacity: 20A per port (default)
- Cable Gauge: 12 AWG (recommended for 20A/208V)
- Quantity Needed: One per equipment power supply

Color Coding:
- Rack A PDU: RED cables
- Rack B PDU: BLUE cables
- Facilitates troubleshooting and maintenance
```

---

### Rack Space Planning

**Step 1: Equipment Height Calculations**

```
Equipment               | Height (RU) | Quantity | Total RU | Placement
------------------------|-------------|----------|----------|----------
Spine Switch (2U)       | 2           | 2        | 4 RU     | Top
Leaf Switches (1U)      | 1           | 4        | 4 RU     | 
PDU (1U)                | 1           | 2        | 2 RU     | Sides
Load Balancer (2U HA)   | 2           | 1 pair   | 2 RU     | Middle
Firewall (2U HA)        | 2           | 1 pair   | 2 RU     | Middle
Router (2U)             | 2           | 1        | 2 RU     | Lower
Management Console (1U) | 1           | 1        | 1 RU     | Lower
Console Switch (1U)     | 1           | 1        | 1 RU     | Lower
                        |             |          | -----    |
TOTAL:                  |             |          | 18 RU    |
```

**Step 2: Rack Sizing**

```
Total Equipment: 18 RU
Add 20% for cable management, airflow, future growth: +4 RU
Recommended Rack Size: 42U standard rack

Provides:
- Installed capacity: 18 RU (43%)
- Overhead space: 24 RU (57%)
- Adequate airflow
- Room for growth
- Cable management space (top/bottom)
```

**Step 3: Rack Layout Diagram**

```
FRONT VIEW - 42U Rack

RU 1-2:   ┌─────────────────────────────┐
          │ Spine-01 (2U, 7.2 kW)       │
RU 3-4:   ├─────────────────────────────┤
          │ Spine-02 (2U, 7.2 kW)       │
RU 5-8:   ├─────────────────────────────┤
          │ Leaf-01 (1U)                │
          │ Leaf-02 (1U)                │
          │ Leaf-03 (1U)                │
          │ Leaf-04 (1U)                │
RU 9-10:  ├─────────────────────────────┤
          │ Load Balancer (2U HA)       │
RU 11-12: ├─────────────────────────────┤
          │ Firewall (2U HA)            │
RU 13-14: ├─────────────────────────────┤
          │ Router (2U)                 │
RU 15:    ├─────────────────────────────┤
          │ Management Console (1U)     │
RU 16:    ├─────────────────────────────┤
          │ Console Switch (1U)         │
RU 17-42: │ Blank space (airflow, cable │
          │ management, future growth)  │
          └─────────────────────────────┘

BACK VIEW:
RU 1-2:   ┌─────────────────────────────┐
          │ PDU-A (1U, left side)       │
RU 1-2:   │ PDU-B (1U, right side)      │
          └─────────────────────────────┘
```

**Step 4: Thermal Considerations**

```
Hot Aisle / Cold Aisle Setup:
- Front of rack: COLD AISLE (intake side)
  - Equipment front face toward cold aisle
  - Cold air drawn in by equipment fans
  
- Back of rack: HOT AISLE (exhaust side)
  - Equipment back face toward hot aisle
  - Hot air exhausted to hot aisle
  - PDUs mounted on sides to avoid blocking airflow

Temperature Monitoring:
- Sensor at intake (cold aisle): Target < 75°F (24°C)
- Sensor at exhaust (hot aisle): Target < 85°F (29°C)
- Sensor at equipment inlet: Target < 80°F (27°C)
- Alert if any temp > 95°F (35°C)
```

---

## Pre-Installation

### Planning Phase
- Create detailed rack layout diagrams
- **Calculate power requirements (see Rack Power & Space Planning)**
- **Plan rack space allocation (see Rack Power & Space Planning)**
- Plan cable routing (minimize congestion)
- Plan fiber termination locations
- Prepare labeling templates
- Safety briefing for team

### Physical Preparation
- Rack inspection (structural integrity)
- PDU installation and testing
- Cable tray/routing installation
- Environmental controls (cooling, airflow)
- Security measures (locked racks)

## Installation Sequence

### Phase 1: Structural Assembly
- Install rack rail systems
- Install power distribution units (PDUs)
- Install cable management (trays, panels)
- Install environmental monitoring

### Phase 2: Equipment Installation
- Bottom to top installation (heavy to light)
- Secure equipment to rack
- Install front/back panels
- Cable connections (staged by layer)

### Phase 3: Cabling
- Power cables (color coded)
- Network cables (labeled, organized)
- Fiber optic cables (routed, protected)
- Out-of-band management cables

### Phase 4: Verification
- Power-on test (staged, not all at once)
- Interface verification (all ports UP)
- Link light verification
- Configuration verification

## Deliverables
- Rack layout diagrams (front, back, side)
- Cable management standards
- Power distribution plan
- Installation procedures
- Safety procedures
- Sign-off checklists

## Success Criteria
- All equipment installed per design
- Power balanced across PDUs
- All cables properly labeled and organized
- Safety procedures followed
- Zero equipment damage during installation
- All systems powered on and stable
