from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cpu_vendor_architecture import CpuVendorArchitectureOrStr
from .enums.enhanced_infrastructure_metrics import EnhancedInfrastructureMetricsOrStr
from .enums.look_back_period_aws_compute_optimizer_operations_api import (
    LookBackPeriodAwsComputeOptimizerOperationsApiOrStr,
)
from .rds_savings_estimation_mode import RdsSavingsEstimationMode, RdsSavingsEstimationModeDict


class RdsEffectiveRecommendationPreferences(SdkBaseModel):
    cpu_vendor_architectures: Optional[list[CpuVendorArchitectureOrStr]] = Field(
        default=UNSET, alias="cpuVendorArchitectures"
    )
    """Describes the CPU vendor and architecture for DB instance recommendations."""

    enhanced_infrastructure_metrics: Optional[EnhancedInfrastructureMetricsOrStr] = Field(
        default=UNSET, alias="enhancedInfrastructureMetrics"
    )
    """Describes the activation status of the enhanced infrastructure metrics preference. A status of Active confirms
    that the preference is applied in the latest recommendation refresh, and a status of Inactive confirms that it's not
    yet applied to recommendations. For more information, see Enhanced infrastructure metrics in the Compute Optimizer
    User Guide."""

    look_back_period: Optional[LookBackPeriodAwsComputeOptimizerOperationsApiOrStr] = Field(
        default=UNSET, alias="lookBackPeriod"
    )
    """The number of days the utilization metrics of the DB instance are analyzed."""

    savings_estimation_mode: Optional[RdsSavingsEstimationMode] = Field(default=UNSET, alias="savingsEstimationMode")


class RdsEffectiveRecommendationPreferencesDict(TypedDict):
    cpu_vendor_architectures: NotRequired[list[CpuVendorArchitectureOrStr]]
    enhanced_infrastructure_metrics: NotRequired[EnhancedInfrastructureMetricsOrStr]
    look_back_period: NotRequired[LookBackPeriodAwsComputeOptimizerOperationsApiOrStr]
    savings_estimation_mode: NotRequired[RdsSavingsEstimationModeDict]
