from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_recommendation import ContainerRecommendation, ContainerRecommendationDict
from .ecs_savings_opportunity_after_discounts import (
    EcsSavingsOpportunityAfterDiscounts,
    EcsSavingsOpportunityAfterDiscountsDict,
)
from .ecs_service_projected_utilization_metric import (
    EcsServiceProjectedUtilizationMetric,
    EcsServiceProjectedUtilizationMetricDict,
)
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict


class EcsServiceRecommendationOption(SdkBaseModel):
    memory: Optional[int] = UNSET
    """The memory size of the Amazon ECS service recommendation option."""

    cpu: Optional[int] = UNSET
    """The CPU size of the Amazon ECS service recommendation option."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[EcsSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )
    projected_utilization_metrics: Optional[list[EcsServiceProjectedUtilizationMetric]] = Field(
        default=UNSET, alias="projectedUtilizationMetrics"
    )
    """An array of objects that describe the projected utilization metrics of the Amazon ECS service recommendation
    option."""

    container_recommendations: Optional[list[ContainerRecommendation]] = Field(
        default=UNSET, alias="containerRecommendations"
    )
    """The CPU and memory size recommendations for the containers within the task of your Amazon ECS service."""


class EcsServiceRecommendationOptionDict(TypedDict):
    memory: NotRequired[int]
    cpu: NotRequired[int]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[EcsSavingsOpportunityAfterDiscountsDict]
    projected_utilization_metrics: NotRequired[list[EcsServiceProjectedUtilizationMetricDict]]
    container_recommendations: NotRequired[list[ContainerRecommendationDict]]
