from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEnrollmentConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEnrollmentConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetEnrollmentConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_enrollment_configuration_error_mapper: Final[
    ErrorMapper[GetEnrollmentConfigurationErrorBody]
] = _GetEnrollmentConfigurationError()
