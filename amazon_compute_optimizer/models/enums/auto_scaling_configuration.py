from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoScalingConfiguration(str, Enum):
    """Describes the Auto Scaling configuration methods for an Amazon ECS service. This affects the generated
    recommendations. For example, if Auto Scaling is configured on a service’s CPU, then Compute Optimizer doesn’t
    generate CPU size recommendations. The Auto Scaling configuration methods include: TARGET_TRACKING_SCALING_CPU — If
    the Amazon ECS service is configured to use target scaling on CPU, Compute Optimizer doesn't generate CPU
    recommendations. TARGET_TRACKING_SCALING_MEMORY — If the Amazon ECS service is configured to use target scaling on
    memory, Compute Optimizer doesn't generate memory"""

    TARGET_TRACKING_SCALING_CPU = "TargetTrackingScalingCpu"
    TARGET_TRACKING_SCALING_MEMORY = "TargetTrackingScalingMemory"

    __str__ = str.__str__


AutoScalingConfigurationOrStr: TypeAlias = Annotated[
    AutoScalingConfiguration | str, open_enum_validator(AutoScalingConfiguration)
]
