from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLambdaFunctionRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLambdaFunctionRecommendationsError:
    def map(self, status_code: int, content: bytes) -> GetLambdaFunctionRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_lambda_function_recommendations_error_mapper: Final[
    ErrorMapper[GetLambdaFunctionRecommendationsErrorBody]
] = _GetLambdaFunctionRecommendationsError()
