from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAutomationRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAutomationRulesError:
    def map(self, status_code: int, content: bytes) -> ListAutomationRulesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_automation_rules_error_mapper: Final[ErrorMapper[ListAutomationRulesErrorBody]] = _ListAutomationRulesError()
