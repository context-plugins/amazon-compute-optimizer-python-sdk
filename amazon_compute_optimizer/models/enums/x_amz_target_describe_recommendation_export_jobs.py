from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRecommendationExportJobs(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_DESCRIBE_RECOMMENDATION_EXPORT_JOBS = "ComputeOptimizerService.DescribeRecommendationExportJobs"

    __str__ = str.__str__


XAmzTargetDescribeRecommendationExportJobsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRecommendationExportJobs | str, open_enum_validator(XAmzTargetDescribeRecommendationExportJobs)
]
