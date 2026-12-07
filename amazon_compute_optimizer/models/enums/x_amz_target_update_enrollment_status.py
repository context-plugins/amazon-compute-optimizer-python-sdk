from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEnrollmentStatus(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_UPDATE_ENROLLMENT_STATUS = "ComputeOptimizerService.UpdateEnrollmentStatus"

    __str__ = str.__str__


XAmzTargetUpdateEnrollmentStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEnrollmentStatus | str, open_enum_validator(XAmzTargetUpdateEnrollmentStatus)
]
