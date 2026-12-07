from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAutomationEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAutomationEventError:
    def map(self, status_code: int, content: bytes) -> GetAutomationEventErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_automation_event_error_mapper: Final[ErrorMapper[GetAutomationEventErrorBody]] = _GetAutomationEventError()
