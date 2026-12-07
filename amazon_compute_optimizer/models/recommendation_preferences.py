from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cpu_vendor_architecture import CpuVendorArchitectureOrStr


class RecommendationPreferences(SdkBaseModel):
    cpu_vendor_architectures: Optional[list[CpuVendorArchitectureOrStr]] = Field(
        default=UNSET, alias="cpuVendorArchitectures"
    )
    """Specifies the CPU vendor and architecture for Amazon EC2 instance and Auto Scaling group recommendations. For
    example, when you specify AWS_ARM64 with: A GetEC2InstanceRecommendations or GetAutoScalingGroupRecommendations
    request, Compute Optimizer returns recommendations that consist of Graviton instance types only. A
    GetEC2RecommendationProjectedMetrics request, Compute Optimizer returns projected utilization metrics for Graviton
    instance type recommendations only. A ExportEC2InstanceRecommendations or ExportAutoScalingGroupRecommendations
    request, Compute Optimizer exports recommendations t"""


class RecommendationPreferencesDict(TypedDict):
    cpu_vendor_architectures: NotRequired[list[CpuVendorArchitectureOrStr]]
