from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportEbsVolumeRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportEbsVolumeRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ExportEbsVolumeRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_ebs_volume_recommendations_error_mapper: Final[
    ErrorMapper[ExportEbsVolumeRecommendationsErrorBody]
] = _ExportEbsVolumeRecommendationsError()
