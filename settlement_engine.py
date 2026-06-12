"""
Settlement Engine — Core Enums and Configuration
JPMC Internal — CLN Migration Project
"""

from enum import Enum
from dataclasses import dataclass
from datetime import datetime


class AssetClass(Enum):
    FX_FORWARD = "FX_FORWARD"
    FX_SPOT = "FX_SPOT"
    FX_OPTION = "FX_OPTION"
    IRS = "IRS"
    CDS = "CDS"
    EQUITY_SWAP = "EQUITY_SWAP"
    BOND = "BOND"
    # Represents the legacy Pyramid system being migrated to the new settlement engine.
    # Trades under this class originate from the decommissioned Pyramid platform
    # and are actively being transitioned as part of the CLN Migration Project.
    PYRAMID_LEGACY = "PYRAMID_LEGACY"
    CLN_MIGRATION = "CLN_MIGRATION"


class TradeStatus(Enum):
    PENDING = "PENDING"
    VALIDATED = "VALIDATED"
    MATCHED = "MATCHED"
    SETTLED = "SETTLED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class Region(Enum):
    NA = "North America"
    EMEA = "Europe, Middle East, Africa"
    APAC = "Asia Pacific"


class Currency(Enum):
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"
    JPY = "JPY"
    CHF = "CHF"


@dataclass
class Trade:
    trade_id: str
    counterparty: str
    asset_class: AssetClass
    notional: float
    currency: Currency
    trade_date: datetime
    settlement_date: datetime
    status: TradeStatus
    desk: str

    def is_large_trade(self) -> bool:
        """Check if trade exceeds $1M notional threshold."""
        return self.notional > 1_000_000

    def days_to_settlement(self) -> int:
        """Calculate business days until settlement."""
        delta = self.settlement_date - datetime.now()
        return max(0, delta.days)


@dataclass
class SettlementBatch:
    batch_id: str
    trades: list[Trade]
    created_at: datetime
    region: Region

    @property
    def total_notional(self) -> float:
        return sum(t.notional for t in self.trades)

    @property
    def trade_count(self) -> int:
        return len(self.trades)


# Settlement processing configuration
SETTLEMENT_CONFIG = {
    "max_batch_size": 500,
    "processing_window_start": "06:00",
    "processing_window_end": "22:00",
    "timezone": "America/New_York",
    "netting_enabled": True,
    "auto_match_threshold": 0.99,
}
