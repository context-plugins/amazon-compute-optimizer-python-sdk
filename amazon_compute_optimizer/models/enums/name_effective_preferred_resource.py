from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEffectivePreferredResource(str, Enum):
    """The name of the preferred resource list."""

    EC2_INSTANCE_TYPES = "Ec2InstanceTypes"

    __str__ = str.__str__


NameEffectivePreferredResourceOrStr: TypeAlias = Annotated[
    NameEffectivePreferredResource | str, open_enum_validator(NameEffectivePreferredResource)
]
