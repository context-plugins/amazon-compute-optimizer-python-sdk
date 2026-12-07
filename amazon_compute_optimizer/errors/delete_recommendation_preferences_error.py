from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRecommendationPreferencesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRecommendationPreferencesError:
    def map(self, status_code: int, content: bytes) -> DeleteRecommendationPreferencesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_recommendation_preferences_error_mapper: Final[
    ErrorMapper[DeleteRecommendationPreferencesErrorBody]
] = _DeleteRecommendationPreferencesError()
