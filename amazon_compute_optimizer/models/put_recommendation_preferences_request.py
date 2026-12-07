from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enhanced_infrastructure_metrics_put_recommendation_preferences_request import (
    EnhancedInfrastructureMetricsPutRecommendationPreferencesRequestOrStr,
)
from .enums.inferred_workload_types_put_recommendation_preferences_request import (
    InferredWorkloadTypesPutRecommendationPreferencesRequestOrStr,
)
from .enums.look_back_period_put_recommendation_preferences_request import (
    LookBackPeriodPutRecommendationPreferencesRequestOrStr,
)
from .enums.resource_type_variant_swisbd import ResourceTypeVariantSwisbdOrStr
from .enums.savings_estimation_mode_put_recommendation_preferences_request import (
    SavingsEstimationModePutRecommendationPreferencesRequestOrStr,
)
from .external_metrics_preference import ExternalMetricsPreference, ExternalMetricsPreferenceDict
from .preferred_resource import PreferredResource, PreferredResourceDict
from .scope import Scope, ScopeDict
from .utilization_preference import UtilizationPreference, UtilizationPreferenceDict


class PutRecommendationPreferencesRequest(SdkBaseModel):
    resource_type: ResourceTypeVariantSwisbdOrStr = Field(alias="resourceType")
    """The target resource type of the recommendation preference to create. The Ec2Instance option encompasses
    standalone instances and instances that are part of Auto Scaling groups. The AutoScalingGroup option encompasses
    only instances that are part of an Auto Scaling group."""

    scope: Optional[Scope] = UNSET
    enhanced_infrastructure_metrics: Optional[
        EnhancedInfrastructureMetricsPutRecommendationPreferencesRequestOrStr
    ] = Field(default=UNSET, alias="enhancedInfrastructureMetrics")
    """The status of the enhanced infrastructure metrics recommendation preference to create or update. Specify the
    Active status to activate the preference, or specify Inactive to deactivate the preference. For more information,
    see Enhanced infrastructure metrics in the Compute Optimizer User Guide."""

    inferred_workload_types: Optional[InferredWorkloadTypesPutRecommendationPreferencesRequestOrStr] = Field(
        default=UNSET, alias="inferredWorkloadTypes"
    )
    """The status of the inferred workload types recommendation preference to create or update. The inferred workload
    type feature is active by default. To deactivate it, create a recommendation preference. Specify the Inactive status
    to deactivate the feature, or specify Active to activate it. For more information, see Inferred workload types in
    the Compute Optimizer User Guide."""

    external_metrics_preference: Optional[ExternalMetricsPreference] = Field(
        default=UNSET, alias="externalMetricsPreference"
    )
    look_back_period: Optional[LookBackPeriodPutRecommendationPreferencesRequestOrStr] = Field(
        default=UNSET, alias="lookBackPeriod"
    )
    """The preference to control the number of days the utilization metrics of the Amazon Web Services resource are
    analyzed. When this preference isn't specified, we use the default value DAYS_14. You can only set this preference
    for the Amazon EC2 instance, Auto Scaling group, Amazon EBS volume, Amazon ECS service on Fargate, Amazon RDS DB
    instance, and Aurora DB cluster storage resource types. Lookback period preferences for Amazon EC2 instances, Amazon
    EBS volumes, Amazon ECS services, Amazon RDS DB instances, and Aurora DB cluster storage resource types can be set
    at the organization, account, a"""

    utilization_preferences: Optional[list[UtilizationPreference]] = Field(
        default=UNSET, alias="utilizationPreferences"
    )
    """The preference to control the resource’s CPU utilization threshold, CPU utilization headroom, and memory
    utilization headroom. When this preference isn't specified, we use the following default values. CPU utilization:
    P99_5 for threshold PERCENT_20 for headroom Memory utilization: PERCENT_20 for headroom You can only set CPU and
    memory utilization preferences for the Amazon EC2 instance resource type. The threshold setting isn’t available for
    memory utilization."""

    preferred_resources: Optional[list[PreferredResource]] = Field(default=UNSET, alias="preferredResources")
    """The preference to control which resource type values are considered when generating rightsizing recommendations.
    You can specify this preference as a combination of include and exclude lists. You must specify either an
    includeList or excludeList. If the preference is an empty set of resource type values, an error occurs. You can only
    set this preference for the Amazon EC2 instance, Auto Scaling group, Amazon EBS volume, Amazon ECS service, Amazon
    RDS DB instance, and Aurora DB cluster storage resource types."""

    savings_estimation_mode: Optional[SavingsEstimationModePutRecommendationPreferencesRequestOrStr] = Field(
        default=UNSET, alias="savingsEstimationMode"
    )
    """The status of the savings estimation mode preference to create or update. Specify the AfterDiscounts status to
    activate the preference, or specify BeforeDiscounts to deactivate the preference. Only the account manager or
    delegated administrator of your organization can activate this preference. For more information, see Savings
    estimation mode in the Compute Optimizer User Guide."""


class PutRecommendationPreferencesRequestDict(TypedDict):
    resource_type: ResourceTypeVariantSwisbdOrStr
    scope: NotRequired[ScopeDict]
    enhanced_infrastructure_metrics: NotRequired[EnhancedInfrastructureMetricsPutRecommendationPreferencesRequestOrStr]
    inferred_workload_types: NotRequired[InferredWorkloadTypesPutRecommendationPreferencesRequestOrStr]
    external_metrics_preference: NotRequired[ExternalMetricsPreferenceDict]
    look_back_period: NotRequired[LookBackPeriodPutRecommendationPreferencesRequestOrStr]
    utilization_preferences: NotRequired[list[UtilizationPreferenceDict]]
    preferred_resources: NotRequired[list[PreferredResourceDict]]
    savings_estimation_mode: NotRequired[SavingsEstimationModePutRecommendationPreferencesRequestOrStr]
