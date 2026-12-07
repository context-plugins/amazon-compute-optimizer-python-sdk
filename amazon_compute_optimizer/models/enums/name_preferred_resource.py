from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamePreferredResource(str, Enum):
    """The type of preferred resource to customize. Compute Optimizer only supports the customization of
    Ec2InstanceTypes."""

    EC2_INSTANCE_TYPES = "Ec2InstanceTypes"

    __str__ = str.__str__


NamePreferredResourceOrStr: TypeAlias = Annotated[
    NamePreferredResource | str, open_enum_validator(NamePreferredResource)
]
