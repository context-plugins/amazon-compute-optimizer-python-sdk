from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecommendationExportJob(str, Enum):
    """The status of the export job."""

    QUEUED = "Queued"
    IN_PROGRESS = "InProgress"
    COMPLETE = "Complete"
    FAILED = "Failed"

    __str__ = str.__str__


StatusRecommendationExportJobOrStr: TypeAlias = Annotated[
    StatusRecommendationExportJob | str, open_enum_validator(StatusRecommendationExportJob)
]
