from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRdsDatabaseRecommendationProjectedMetricsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRdsDatabaseRecommendationProjectedMetricsError:
    def map(self, status_code: int, content: bytes) -> GetRdsDatabaseRecommendationProjectedMetricsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_rds_database_recommendation_projected_metrics_error_mapper: Final[
    ErrorMapper[GetRdsDatabaseRecommendationProjectedMetricsErrorBody]
] = _GetRdsDatabaseRecommendationProjectedMetricsError()
