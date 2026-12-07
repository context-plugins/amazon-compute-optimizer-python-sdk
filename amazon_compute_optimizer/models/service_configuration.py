from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_configuration import ContainerConfiguration, ContainerConfigurationDict
from .enums.auto_scaling_configuration import AutoScalingConfigurationOrStr


class ServiceConfiguration(SdkBaseModel):
    memory: Optional[int] = UNSET
    """The amount of memory used by the tasks in the Amazon ECS service."""

    cpu: Optional[int] = UNSET
    """The number of CPU units used by the tasks in the Amazon ECS service."""

    container_configurations: Optional[list[ContainerConfiguration]] = Field(
        default=UNSET, alias="containerConfigurations"
    )
    """The container configurations within a task of an Amazon ECS service."""

    auto_scaling_configuration: Optional[AutoScalingConfigurationOrStr] = Field(
        default=UNSET, alias="autoScalingConfiguration"
    )
    """Describes the Auto Scaling configuration methods for an Amazon ECS service. This affects the generated
    recommendations. For example, if Auto Scaling is configured on a service’s CPU, then Compute Optimizer doesn’t
    generate CPU size recommendations. The Auto Scaling configuration methods include: TARGET_TRACKING_SCALING_CPU — If
    the Amazon ECS service is configured to use target scaling on CPU, Compute Optimizer doesn't generate CPU
    recommendations. TARGET_TRACKING_SCALING_MEMORY — If the Amazon ECS service is configured to use target scaling on
    memory, Compute Optimizer doesn't generate memory"""

    task_definition_arn: Optional[str] = Field(default=UNSET, alias="taskDefinitionArn")
    """The task definition ARN used by the tasks in the Amazon ECS service."""


class ServiceConfigurationDict(TypedDict):
    memory: NotRequired[int]
    cpu: NotRequired[int]
    container_configurations: NotRequired[list[ContainerConfigurationDict]]
    auto_scaling_configuration: NotRequired[AutoScalingConfigurationOrStr]
    task_definition_arn: NotRequired[str]
