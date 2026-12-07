from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAutomationRulePreviewSummariesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAutomationRulePreviewSummariesError:
    def map(self, status_code: int, content: bytes) -> ListAutomationRulePreviewSummariesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_automation_rule_preview_summaries_error_mapper: Final[
    ErrorMapper[ListAutomationRulePreviewSummariesErrorBody]
] = _ListAutomationRulePreviewSummariesError()
