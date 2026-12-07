from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recommendation_preference_name import RecommendationPreferenceNameOrStr
from .enums.resource_type_aws_compute_optimizer_aws_compute_optimizer_api import (
    ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from .scope import Scope, ScopeDict


class DeleteRecommendationPreferencesRequest(SdkBaseModel):
    resource_type: ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApiOrStr = Field(alias="resourceType")
    """The target resource type of the recommendation preference to delete. The Ec2Instance option encompasses
    standalone instances and instances that are part of Auto Scaling groups. The AutoScalingGroup option encompasses
    only instances that are part of an Auto Scaling group."""

    scope: Optional[Scope] = UNSET
    recommendation_preference_names: list[RecommendationPreferenceNameOrStr] = Field(
        alias="recommendationPreferenceNames"
    )
    """The name of the recommendation preference to delete."""


class DeleteRecommendationPreferencesRequestDict(TypedDict):
    resource_type: ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApiOrStr
    scope: NotRequired[ScopeDict]
    recommendation_preference_names: list[RecommendationPreferenceNameOrStr]
