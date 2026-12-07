from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_storage_configuration import DbStorageConfiguration, DbStorageConfigurationDict
from .enums.estimated_monthly_volume_io_ps_cost_variation import EstimatedMonthlyVolumeIoPsCostVariationOrStr
from .rds_storage_savings_opportunity_after_discounts import (
    RdsStorageSavingsOpportunityAfterDiscounts,
    RdsStorageSavingsOpportunityAfterDiscountsDict,
)
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict


class RdsdbStorageRecommendationOption(SdkBaseModel):
    storage_configuration: Optional[DbStorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")
    rank: Optional[int] = UNSET
    """The rank identifier of the DB storage recommendation option."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[RdsStorageSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )
    estimated_monthly_volume_iops_cost_variation: Optional[EstimatedMonthlyVolumeIoPsCostVariationOrStr] = Field(
        default=UNSET, alias="estimatedMonthlyVolumeIOPsCostVariation"
    )
    """The projected level of variation in monthly I/O costs for the DB storage recommendation option."""


class RdsdbStorageRecommendationOptionDict(TypedDict):
    storage_configuration: NotRequired[DbStorageConfigurationDict]
    rank: NotRequired[int]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[RdsStorageSavingsOpportunityAfterDiscountsDict]
    estimated_monthly_volume_iops_cost_variation: NotRequired[EstimatedMonthlyVolumeIoPsCostVariationOrStr]
