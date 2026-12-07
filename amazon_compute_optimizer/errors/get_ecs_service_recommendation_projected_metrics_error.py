from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEcsServiceRecommendationProjectedMetricsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEcsServiceRecommendationProjectedMetricsError:
    def map(self, status_code: int, content: bytes) -> GetEcsServiceRecommendationProjectedMetricsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ecs_service_recommendation_projected_metrics_error_mapper: Final[
    ErrorMapper[GetEcsServiceRecommendationProjectedMetricsErrorBody]
] = _GetEcsServiceRecommendationProjectedMetricsError()
