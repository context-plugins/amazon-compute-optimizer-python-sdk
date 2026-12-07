from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRecommendationExportJobsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRecommendationExportJobsError:
    def map(self, status_code: int, content: bytes) -> DescribeRecommendationExportJobsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_recommendation_export_jobs_error_mapper: Final[
    ErrorMapper[DescribeRecommendationExportJobsErrorBody]
] = _DescribeRecommendationExportJobsError()
