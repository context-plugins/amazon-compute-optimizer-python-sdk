from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Describes whether the EC2 Auto Scaling group has a single instance type or a mixed instance type
    configuration."""

    SINGLE_INSTANCE_TYPE = "SingleInstanceType"
    MIXED_INSTANCE_TYPES = "MixedInstanceTypes"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
