from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEnrollmentConfiguration(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_ENROLLMENT_CONFIGURATION = "ComputeOptimizerAutomationService.GetEnrollmentConfiguration"

    __str__ = str.__str__


XAmzTargetGetEnrollmentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetEnrollmentConfiguration | str, open_enum_validator(XAmzTargetGetEnrollmentConfiguration)
]
