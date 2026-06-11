from enum import Enum

class SettlementType(Enum):
    T1 = "T1"
    CREDIT_LINKED_NOTE = "CLN"
    PYRAMID_LEGACY = "PYRAMID_LEGACY"
    MIGRATION_READY = "MIGRATION_READY"