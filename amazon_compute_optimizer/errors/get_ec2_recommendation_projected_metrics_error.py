from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEc2RecommendationProjectedMetricsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEc2RecommendationProjectedMetricsError:
    def map(self, status_code: int, content: bytes) -> GetEc2RecommendationProjectedMetricsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ec2_recommendation_projected_metrics_error_mapper: Final[
    ErrorMapper[GetEc2RecommendationProjectedMetricsErrorBody]
] = _GetEc2RecommendationProjectedMetricsError()
