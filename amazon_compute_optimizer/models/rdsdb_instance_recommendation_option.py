from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_instance_savings_opportunity_after_discounts import (
    RdsInstanceSavingsOpportunityAfterDiscounts,
    RdsInstanceSavingsOpportunityAfterDiscountsDict,
)
from .rdsdb_utilization_metric import RdsdbUtilizationMetric, RdsdbUtilizationMetricDict
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict


class RdsdbInstanceRecommendationOption(SdkBaseModel):
    db_instance_class: Optional[str] = Field(default=UNSET, alias="dbInstanceClass")
    """Describes the DB instance class recommendation option for your Amazon Aurora or RDS database."""

    projected_utilization_metrics: Optional[list[RdsdbUtilizationMetric]] = Field(
        default=UNSET, alias="projectedUtilizationMetrics"
    )
    """An array of objects that describe the projected utilization metrics of the DB instance recommendation option."""

    performance_risk: Optional[float] = Field(default=UNSET, alias="performanceRisk")
    """The performance risk of the DB instance recommendation option."""

    rank: Optional[int] = UNSET
    """The rank identifier of the DB instance recommendation option."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[RdsInstanceSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )


class RdsdbInstanceRecommendationOptionDict(TypedDict):
    db_instance_class: NotRequired[str]
    projected_utilization_metrics: NotRequired[list[RdsdbUtilizationMetricDict]]
    performance_risk: NotRequired[float]
    rank: NotRequired[int]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[RdsInstanceSavingsOpportunityAfterDiscountsDict]
