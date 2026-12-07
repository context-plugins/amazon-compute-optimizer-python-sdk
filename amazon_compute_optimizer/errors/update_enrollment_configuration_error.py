from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateEnrollmentConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateEnrollmentConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateEnrollmentConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_enrollment_configuration_error_mapper: Final[
    ErrorMapper[UpdateEnrollmentConfigurationErrorBody]
] = _UpdateEnrollmentConfigurationError()
