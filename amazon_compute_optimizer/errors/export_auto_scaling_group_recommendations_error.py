from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportAutoScalingGroupRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportAutoScalingGroupRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ExportAutoScalingGroupRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_auto_scaling_group_recommendations_error_mapper: Final[
    ErrorMapper[ExportAutoScalingGroupRecommendationsErrorBody]
] = _ExportAutoScalingGroupRecommendationsError()
