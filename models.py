"""
FIFA World Cup 2026 - Smart Stadium Operational Intelligence Platform
Data Schemas & System State Models
"""

import time
from enum import Enum
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field, asdict

class RiskLevel(str, Enum):
    NORMAL = "NORMAL"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class ZoneType(str, Enum):
    GATE = "GATE"
    CONCOURSE = "CONCOURSE"
    TRANSIT_PLAZA = "TRANSIT_PLAZA"
    PARKING = "PARKING"
    ESCALATOR_HUB = "ESCALATOR_HUB"

class SubAgentType(str, Enum):
    ORCHESTRATOR = "ORCHESTRATOR"
    CROWD_FLOW = "CROWD_FLOW"
    FAN_EXPERIENCE = "FAN_EXPERIENCE"
    TRANSPORT_COORDINATION = "TRANSPORT_COORDINATION"

@dataclass
class ZoneTelemetry:
    zone_id: str
    zone_name: str
    zone_type: ZoneType
    capacity: int
    current_occupancy: int
    turnstile_rate_ppm: float  # persons per minute
    optical_density: float    # 0.0 to 1.0 (density ratio)
    flow_velocity_mps: float   # meters per second
    queue_length_m: float      # meters
    active_turnstiles: int
    total_turnstiles: int
    is_chokepoint: bool = False
    timestamp: float = field(default_factory=time.time)

@dataclass
class TransitAPIFeed:
    station_id: str
    station_name: str
    metro_line: str
    trains_per_hour: int
    next_train_arrival_sec: int
    platform_occupancy_pct: float
    shuttle_buses_waiting: int
    shuttle_bus_capacity_ppm: float
    rideshare_queue_count: int
    traffic_egress_speed_kmh: float
    timestamp: float = field(default_factory=time.time)

@dataclass
class PredictiveAlert:
    alert_id: str
    sub_agent: SubAgentType
    target_zone_id: str
    risk_level: RiskLevel
    lead_time_minutes: float  # Target: 15-minute predictive window
    predicted_chokepoint_time: float
    cause: str
    recommended_action: str
    action_status: str        # "PENDING", "APPROVED", "EXECUTED", "REJECTED"
    confidence: float
    timestamp: float = field(default_factory=time.time)

@dataclass
class MultilingualAnnouncement:
    announcement_id: str
    zone_ids: List[str]
    languages: Dict[str, str] # e.g. {"en": "...", "es": "...", "fr": "...", "ar": "..."}
    priority: str
    active: bool = True
    created_at: float = field(default_factory=time.time)

@dataclass
class AgentMessage:
    message_id: str
    sender: SubAgentType
    recipient: SubAgentType
    message_type: str
    summary: str
    payload: Dict[str, Any]
    latency_ms: float
    timestamp: float = field(default_factory=time.time)

@dataclass
class SimulationMetrics:
    simulation_step: int      # Minute 0 to 45
    total_spectators: int = 60000
    inside_stadium: int = 60000
    in_transit_zones: int = 0
    exited_safely: int = 0
    flow_throughput_ppm: float = 0.0
    active_bottlenecks: int = 0
    prevented_bottlenecks: int = 0
    system_latency_ms: float = 12.4
    security_risk_index: float = 0.02 # 0.0 to 1.0
    fan_satisfaction_score: float = 94.5 # 0 to 100%
