from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartAutomationEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartAutomationEventError:
    def map(self, status_code: int, content: bytes) -> StartAutomationEventErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_automation_event_error_mapper: Final[ErrorMapper[StartAutomationEventErrorBody]] = _StartAutomationEventError()
