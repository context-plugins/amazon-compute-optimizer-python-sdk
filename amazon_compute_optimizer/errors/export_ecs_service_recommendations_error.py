from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportEcsServiceRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportEcsServiceRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ExportEcsServiceRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_ecs_service_recommendations_error_mapper: Final[
    ErrorMapper[ExportEcsServiceRecommendationsErrorBody]
] = _ExportEcsServiceRecommendationsError()
