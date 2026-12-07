from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StepType(str, Enum):
    """The type of step."""

    CREATE_EBS_SNAPSHOT = "CreateEbsSnapshot"
    DELETE_EBS_VOLUME = "DeleteEbsVolume"
    MODIFY_EBS_VOLUME = "ModifyEbsVolume"
    CREATE_EBS_VOLUME = "CreateEbsVolume"

    __str__ = str.__str__


StepTypeOrStr: TypeAlias = Annotated[StepType | str, open_enum_validator(StepType)]
