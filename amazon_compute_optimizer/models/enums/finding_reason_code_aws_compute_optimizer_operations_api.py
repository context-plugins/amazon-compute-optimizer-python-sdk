from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingReasonCodeAwsComputeOptimizerOperationsApi(str, Enum):
    INVALID_CLOUD_WATCH_APPLICATION_INSIGHTS_SETUP = "InvalidCloudWatchApplicationInsightsSetup"
    CLOUD_WATCH_APPLICATION_INSIGHTS_ERROR = "CloudWatchApplicationInsightsError"
    LICENSE_OVERPROVISIONED = "LicenseOverprovisioned"
    OPTIMIZED = "Optimized"

    __str__ = str.__str__


FindingReasonCodeAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    FindingReasonCodeAwsComputeOptimizerOperationsApi | str,
    open_enum_validator(FindingReasonCodeAwsComputeOptimizerOperationsApi),
]
