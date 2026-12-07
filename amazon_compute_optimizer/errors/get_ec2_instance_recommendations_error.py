from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEc2InstanceRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEc2InstanceRecommendationsError:
    def map(self, status_code: int, content: bytes) -> GetEc2InstanceRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ec2_instance_recommendations_error_mapper: Final[
    ErrorMapper[GetEc2InstanceRecommendationsErrorBody]
] = _GetEc2InstanceRecommendationsError()
