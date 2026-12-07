from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_savings_opportunity_after_discounts import (
    EbsSavingsOpportunityAfterDiscounts,
    EbsSavingsOpportunityAfterDiscountsDict,
)
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict
from .volume_configuration import VolumeConfiguration, VolumeConfigurationDict


class VolumeRecommendationOption(SdkBaseModel):
    configuration: Optional[VolumeConfiguration] = UNSET
    performance_risk: Optional[float] = Field(default=UNSET, alias="performanceRisk")
    """The performance risk of the volume recommendation option. Performance risk is the likelihood of the recommended
    volume type meeting the performance requirement of your workload. The value ranges from 0 - 4, with 0 meaning that
    the recommended resource is predicted to always provide enough hardware capability. The higher the performance risk
    is, the more likely you should validate whether the recommendation will meet the performance requirements of your
    workload before migrating your resource."""

    rank: Optional[int] = UNSET
    """The rank of the volume recommendation option. The top recommendation option is ranked as 1."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[EbsSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )


class VolumeRecommendationOptionDict(TypedDict):
    configuration: NotRequired[VolumeConfigurationDict]
    performance_risk: NotRequired[float]
    rank: NotRequired[int]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[EbsSavingsOpportunityAfterDiscountsDict]
