from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEnrollmentStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEnrollmentStatusError:
    def map(self, status_code: int, content: bytes) -> GetEnrollmentStatusErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_enrollment_status_error_mapper: Final[ErrorMapper[GetEnrollmentStatusErrorBody]] = _GetEnrollmentStatusError()
