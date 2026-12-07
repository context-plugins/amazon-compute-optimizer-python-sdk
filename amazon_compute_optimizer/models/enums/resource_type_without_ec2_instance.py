from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeWithoutEc2Instance(str, Enum):
    """The type of resource being evaluated."""

    EBS_VOLUME = "EbsVolume"

    __str__ = str.__str__


ResourceTypeWithoutEc2InstanceOrStr: TypeAlias = Annotated[
    ResourceTypeWithoutEc2Instance | str, open_enum_validator(ResourceTypeWithoutEc2Instance)
]
