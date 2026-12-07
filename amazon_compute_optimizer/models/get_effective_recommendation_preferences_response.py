from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_preferred_resource import EffectivePreferredResource, EffectivePreferredResourceDict
from .enums.enhanced_infrastructure_metrics_get_effective_recommendation_preferences_response import (
    EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponseOrStr,
)
from .enums.look_back_period_get_effective_recommendation_preferences_response import (
    LookBackPeriodGetEffectiveRecommendationPreferencesResponseOrStr,
)
from .external_metrics_preference import ExternalMetricsPreference, ExternalMetricsPreferenceDict
from .utilization_preference import UtilizationPreference, UtilizationPreferenceDict


class GetEffectiveRecommendationPreferencesResponse(SdkBaseModel):
    enhanced_infrastructure_metrics: Optional[
        EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponseOrStr
    ] = Field(default=UNSET, alias="enhancedInfrastructureMetrics")
    """The status of the enhanced infrastructure metrics recommendation preference. Considers all applicable preferences
    that you might have set at the resource, account, and organization level. A status of Active confirms that the
    preference is applied in the latest recommendation refresh, and a status of Inactive confirms that it's not yet
    applied to recommendations. To validate whether the preference is applied to your last generated set of
    recommendations, review the effectiveRecommendationPreferences value in the response of the
    GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendation"""

    external_metrics_preference: Optional[ExternalMetricsPreference] = Field(
        default=UNSET, alias="externalMetricsPreference"
    )
    look_back_period: Optional[LookBackPeriodGetEffectiveRecommendationPreferencesResponseOrStr] = Field(
        default=UNSET, alias="lookBackPeriod"
    )
    """The number of days the utilization metrics of the Amazon Web Services resource are analyzed. To validate that the
    preference is applied to your last generated set of recommendations, review the effectiveRecommendationPreferences
    value in the response of the GetAutoScalingGroupRecommendations, GetEC2InstanceRecommendations,
    GetEBSVolumeRecommendations, GetECSServiceRecommendations, or GetRDSDatabaseRecommendations actions."""

    utilization_preferences: Optional[list[UtilizationPreference]] = Field(
        default=UNSET, alias="utilizationPreferences"
    )
    """The resource’s CPU and memory utilization preferences, such as threshold and headroom, that were used to generate
    rightsizing recommendations. It considers all applicable preferences that you set at the resource, account, and
    organization level. To validate that the preference is applied to your last generated set of recommendations, review
    the effectiveRecommendationPreferences value in the response of the GetAutoScalingGroupRecommendations or
    GetEC2InstanceRecommendations actions."""

    preferred_resources: Optional[list[EffectivePreferredResource]] = Field(default=UNSET, alias="preferredResources")
    """The resource type values that are considered as candidates when generating rightsizing recommendations. This
    object resolves any wildcard expressions and returns the effective list of candidate resource type values. It also
    considers all applicable preferences that you set at the resource, account, and organization level. To validate that
    the preference is applied to your last generated set of recommendations, review the
    effectiveRecommendationPreferences value in the response of the GetAutoScalingGroupRecommendations or
    GetEC2InstanceRecommendations actions."""


class GetEffectiveRecommendationPreferencesResponseDict(TypedDict):
    enhanced_infrastructure_metrics: NotRequired[
        EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponseOrStr
    ]
    external_metrics_preference: NotRequired[ExternalMetricsPreferenceDict]
    look_back_period: NotRequired[LookBackPeriodGetEffectiveRecommendationPreferencesResponseOrStr]
    utilization_preferences: NotRequired[list[UtilizationPreferenceDict]]
    preferred_resources: NotRequired[list[EffectivePreferredResourceDict]]
