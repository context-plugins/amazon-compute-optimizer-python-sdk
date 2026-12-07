from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEnrollmentStatusesForOrganizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEnrollmentStatusesForOrganizationError:
    def map(self, status_code: int, content: bytes) -> GetEnrollmentStatusesForOrganizationErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_enrollment_statuses_for_organization_error_mapper: Final[
    ErrorMapper[GetEnrollmentStatusesForOrganizationErrorBody]
] = _GetEnrollmentStatusesForOrganizationError()
