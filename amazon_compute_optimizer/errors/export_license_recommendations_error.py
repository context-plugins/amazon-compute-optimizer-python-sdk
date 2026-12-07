from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportLicenseRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportLicenseRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ExportLicenseRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_license_recommendations_error_mapper: Final[
    ErrorMapper[ExportLicenseRecommendationsErrorBody]
] = _ExportLicenseRecommendationsError()
