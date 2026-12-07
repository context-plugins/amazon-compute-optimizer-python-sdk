from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchType(str, Enum):
    """The launch type the Amazon ECS service is using. Compute Optimizer only supports the Fargate launch type."""

    EC2 = "EC2"
    FARGATE = "Fargate"

    __str__ = str.__str__


LaunchTypeOrStr: TypeAlias = Annotated[LaunchType | str, open_enum_validator(LaunchType)]
