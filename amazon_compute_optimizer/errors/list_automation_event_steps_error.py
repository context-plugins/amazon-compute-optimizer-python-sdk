from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAutomationEventStepsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAutomationEventStepsError:
    def map(self, status_code: int, content: bytes) -> ListAutomationEventStepsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_automation_event_steps_error_mapper: Final[
    ErrorMapper[ListAutomationEventStepsErrorBody]
] = _ListAutomationEventStepsError()
