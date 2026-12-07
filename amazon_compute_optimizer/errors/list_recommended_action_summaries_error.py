from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRecommendedActionSummariesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRecommendedActionSummariesError:
    def map(self, status_code: int, content: bytes) -> ListRecommendedActionSummariesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_recommended_action_summaries_error_mapper: Final[
    ErrorMapper[ListRecommendedActionSummariesErrorBody]
] = _ListRecommendedActionSummariesError()
