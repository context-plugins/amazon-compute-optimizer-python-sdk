from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEnrollmentConfiguration(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UPDATE_ENROLLMENT_CONFIGURATION = "ComputeOptimizerAutomationService.UpdateEnrollmentConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateEnrollmentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEnrollmentConfiguration | str, open_enum_validator(XAmzTargetUpdateEnrollmentConfiguration)
]
