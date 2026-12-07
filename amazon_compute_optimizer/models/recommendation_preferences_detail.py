from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_preferred_resource import EffectivePreferredResource, EffectivePreferredResourceDict
from .enums.enhanced_infrastructure_metrics_recommendation_preferences_detail import (
    EnhancedInfrastructureMetricsRecommendationPreferencesDetailOrStr,
)
from .enums.inferred_workload_types_recommendation_preferences_detail import (
    InferredWorkloadTypesRecommendationPreferencesDetailOrStr,
)
from .enums.look_back_period_recommendation_preferences_detail import LookBackPeriodRecommendationPreferencesDetailOrStr
from .enums.resource_type_variant_swisbd import ResourceTypeVariantSwisbdOrStr
from .enums.savings_estimation_mode_aws_compute_optimizer_aws_compute_optimizer_api import (
    SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from .external_metrics_preference import ExternalMetricsPreference, ExternalMetricsPreferenceDict
from .scope import Scope, ScopeDict
from .utilization_preference import UtilizationPreference, UtilizationPreferenceDict


class RecommendationPreferencesDetail(SdkBaseModel):
    scope: Optional[Scope] = UNSET
    resource_type: Optional[ResourceTypeVariantSwisbdOrStr] = Field(default=UNSET, alias="resourceType")
    """The target resource type of the recommendation preference to create. The Ec2Instance option encompasses
    standalone instances and instances that are part of Auto Scaling groups. The AutoScalingGroup option encompasses
    only instances that are part of an Auto Scaling group."""

    enhanced_infrastructure_metrics: Optional[
        EnhancedInfrastructureMetricsRecommendationPreferencesDetailOrStr
    ] = Field(default=UNSET, alias="enhancedInfrastructureMetrics")
    """The status of the enhanced infrastructure metrics recommendation preference. When the recommendations page is
    refreshed, a status of Active confirms that the preference is applied to the recommendations, and a status of
    Inactive confirms that the preference isn't yet applied to recommendations. For more information, see Enhanced
    infrastructure metrics in the Compute Optimizer User Guide."""

    inferred_workload_types: Optional[InferredWorkloadTypesRecommendationPreferencesDetailOrStr] = Field(
        default=UNSET, alias="inferredWorkloadTypes"
    )
    """The status of the inferred workload types recommendation preference. When the recommendations page is refreshed,
    a status of Active confirms that the preference is applied to the recommendations, and a status of Inactive confirms
    that the preference isn't yet applied to recommendations."""

    external_metrics_preference: Optional[ExternalMetricsPreference] = Field(
        default=UNSET, alias="externalMetricsPreference"
    )
    look_back_period: Optional[LookBackPeriodRecommendationPreferencesDetailOrStr] = Field(
        default=UNSET, alias="lookBackPeriod"
    )
    """The preference to control the number of days the utilization metrics of the Amazon Web Services resource are
    analyzed. If the preference isn’t set, this object is null."""

    utilization_preferences: Optional[list[UtilizationPreference]] = Field(
        default=UNSET, alias="utilizationPreferences"
    )
    """The preference to control the resource’s CPU utilization threshold, CPU utilization headroom, and memory
    utilization headroom. If the preference isn’t set, this object is null. This preference is only available for the
    Amazon EC2 instance resource type."""

    preferred_resources: Optional[list[EffectivePreferredResource]] = Field(default=UNSET, alias="preferredResources")
    """The preference to control which resource type values are considered when generating rightsizing recommendations.
    This object resolves any wildcard expressions and returns the effective list of candidate resource type values. If
    the preference isn’t set, this object is null."""

    savings_estimation_mode: Optional[SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApiOrStr] = Field(
        default=UNSET, alias="savingsEstimationMode"
    )
    """Describes the savings estimation mode used for calculating savings opportunity. Only the account manager or
    delegated administrator of your organization can activate this preference."""


class RecommendationPreferencesDetailDict(TypedDict):
    scope: NotRequired[ScopeDict]
    resource_type: NotRequired[ResourceTypeVariantSwisbdOrStr]
    enhanced_infrastructure_metrics: NotRequired[EnhancedInfrastructureMetricsRecommendationPreferencesDetailOrStr]
    inferred_workload_types: NotRequired[InferredWorkloadTypesRecommendationPreferencesDetailOrStr]
    external_metrics_preference: NotRequired[ExternalMetricsPreferenceDict]
    look_back_period: NotRequired[LookBackPeriodRecommendationPreferencesDetailOrStr]
    utilization_preferences: NotRequired[list[UtilizationPreferenceDict]]
    preferred_resources: NotRequired[list[EffectivePreferredResourceDict]]
    savings_estimation_mode: NotRequired[SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApiOrStr]
