from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy import AllocationStrategyOrStr
from .enums.type import TypeOrStr


class AutoScalingGroupConfiguration(SdkBaseModel):
    desired_capacity: Optional[int] = Field(default=UNSET, alias="desiredCapacity")
    """The desired capacity, or number of instances, for the EC2 Auto Scaling group."""

    min_size: Optional[int] = Field(default=UNSET, alias="minSize")
    """The minimum size, or minimum number of instances, for the EC2 Auto Scaling group."""

    max_size: Optional[int] = Field(default=UNSET, alias="maxSize")
    """The maximum size, or maximum number of instances, for the EC2 Auto Scaling group."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type for the EC2 Auto Scaling group."""

    allocation_strategy: Optional[AllocationStrategyOrStr] = Field(default=UNSET, alias="allocationStrategy")
    """Describes the allocation strategy that the EC2 Auto Scaling group uses. This field is only available for EC2 Auto
    Scaling groups with mixed instance types."""

    estimated_instance_hour_reduction_percentage: Optional[float] = Field(
        default=UNSET, alias="estimatedInstanceHourReductionPercentage"
    )
    """Describes the projected percentage reduction in instance hours after adopting the recommended configuration. This
    field is only available for EC2 Auto Scaling groups with scaling policies."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """Describes whether the EC2 Auto Scaling group has a single instance type or a mixed instance type
    configuration."""

    mixed_instance_types: Optional[list[str]] = Field(default=UNSET, alias="mixedInstanceTypes")
    """List the instance types within an EC2 Auto Scaling group that has mixed instance types."""


class AutoScalingGroupConfigurationDict(TypedDict):
    desired_capacity: NotRequired[int]
    min_size: NotRequired[int]
    max_size: NotRequired[int]
    instance_type: NotRequired[str]
    allocation_strategy: NotRequired[AllocationStrategyOrStr]
    estimated_instance_hour_reduction_percentage: NotRequired[float]
    type_: NotRequired[TypeOrStr]
    mixed_instance_types: NotRequired[list[str]]
