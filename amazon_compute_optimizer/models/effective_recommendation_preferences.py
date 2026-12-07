from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_preferred_resource import EffectivePreferredResource, EffectivePreferredResourceDict
from .enums.cpu_vendor_architecture import CpuVendorArchitectureOrStr
from .enums.enhanced_infrastructure_metrics import EnhancedInfrastructureMetricsOrStr
from .enums.inferred_workload_types import InferredWorkloadTypesOrStr
from .enums.look_back_period import LookBackPeriodOrStr
from .external_metrics_preference import ExternalMetricsPreference, ExternalMetricsPreferenceDict
from .instance_savings_estimation_mode import InstanceSavingsEstimationMode, InstanceSavingsEstimationModeDict
from .utilization_preference import UtilizationPreference, UtilizationPreferenceDict


class EffectiveRecommendationPreferences(SdkBaseModel):
    cpu_vendor_architectures: Optional[list[CpuVendorArchitectureOrStr]] = Field(
        default=UNSET, alias="cpuVendorArchitectures"
    )
    """Describes the CPU vendor and architecture for an instance or Auto Scaling group recommendations. For example,
    when you specify AWS_ARM64 with: A GetEC2InstanceRecommendations or GetAutoScalingGroupRecommendations request,
    Compute Optimizer returns recommendations that consist of Graviton instance types only. A
    GetEC2RecommendationProjectedMetrics request, Compute Optimizer returns projected utilization metrics for Graviton
    instance type recommendations only. A ExportEC2InstanceRecommendations or ExportAutoScalingGroupRecommendations
    request, Compute Optimizer exports recommendations that consi"""

    enhanced_infrastructure_metrics: Optional[EnhancedInfrastructureMetricsOrStr] = Field(
        default=UNSET, alias="enhancedInfrastructureMetrics"
    )
    """Describes the activation status of the enhanced infrastructure metrics preference. A status of Active confirms
    that the preference is applied in the latest recommendation refresh, and a status of Inactive confirms that it's not
    yet applied to recommendations. For more information, see Enhanced infrastructure metrics in the Compute Optimizer
    User Guide."""

    inferred_workload_types: Optional[InferredWorkloadTypesOrStr] = Field(default=UNSET, alias="inferredWorkloadTypes")
    """Describes the activation status of the inferred workload types preference. A status of Active confirms that the
    preference is applied in the latest recommendation refresh. A status of Inactive confirms that it's not yet applied
    to recommendations."""

    external_metrics_preference: Optional[ExternalMetricsPreference] = Field(
        default=UNSET, alias="externalMetricsPreference"
    )
    look_back_period: Optional[LookBackPeriodOrStr] = Field(default=UNSET, alias="lookBackPeriod")
    """The number of days the utilization metrics of the Amazon Web Services resource are analyzed."""

    utilization_preferences: Optional[list[UtilizationPreference]] = Field(
        default=UNSET, alias="utilizationPreferences"
    )
    """The resource’s CPU and memory utilization preferences, such as threshold and headroom, that are used to generate
    rightsizing recommendations. This preference is only available for the Amazon EC2 instance resource type."""

    preferred_resources: Optional[list[EffectivePreferredResource]] = Field(default=UNSET, alias="preferredResources")
    """The resource type values that are considered as candidates when generating rightsizing recommendations."""

    savings_estimation_mode: Optional[InstanceSavingsEstimationMode] = Field(
        default=UNSET, alias="savingsEstimationMode"
    )


class EffectiveRecommendationPreferencesDict(TypedDict):
    cpu_vendor_architectures: NotRequired[list[CpuVendorArchitectureOrStr]]
    enhanced_infrastructure_metrics: NotRequired[EnhancedInfrastructureMetricsOrStr]
    inferred_workload_types: NotRequired[InferredWorkloadTypesOrStr]
    external_metrics_preference: NotRequired[ExternalMetricsPreferenceDict]
    look_back_period: NotRequired[LookBackPeriodOrStr]
    utilization_preferences: NotRequired[list[UtilizationPreferenceDict]]
    preferred_resources: NotRequired[list[EffectivePreferredResourceDict]]
    savings_estimation_mode: NotRequired[InstanceSavingsEstimationModeDict]
