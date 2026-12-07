from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEnrollmentStatusesForOrganization(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_ENROLLMENT_STATUSES_FOR_ORGANIZATION = "ComputeOptimizerService.GetEnrollmentStatusesForOrganization"

    __str__ = str.__str__


XAmzTargetGetEnrollmentStatusesForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetGetEnrollmentStatusesForOrganization | str,
    open_enum_validator(XAmzTargetGetEnrollmentStatusesForOrganization),
]
