from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportLambdaFunctionRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportLambdaFunctionRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ExportLambdaFunctionRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_lambda_function_recommendations_error_mapper: Final[
    ErrorMapper[ExportLambdaFunctionRecommendationsErrorBody]
] = _ExportLambdaFunctionRecommendationsError()
