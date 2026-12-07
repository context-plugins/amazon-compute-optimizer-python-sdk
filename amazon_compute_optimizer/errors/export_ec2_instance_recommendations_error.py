from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportEc2InstanceRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportEc2InstanceRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ExportEc2InstanceRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_ec2_instance_recommendations_error_mapper: Final[
    ErrorMapper[ExportEc2InstanceRecommendationsErrorBody]
] = _ExportEc2InstanceRecommendationsError()
