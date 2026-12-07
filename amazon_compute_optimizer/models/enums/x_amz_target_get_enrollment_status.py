from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEnrollmentStatus(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_ENROLLMENT_STATUS = "ComputeOptimizerService.GetEnrollmentStatus"

    __str__ = str.__str__


XAmzTargetGetEnrollmentStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetEnrollmentStatus | str, open_enum_validator(XAmzTargetGetEnrollmentStatus)
]
