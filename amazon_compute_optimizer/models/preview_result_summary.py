from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_preview_total import RulePreviewTotal, RulePreviewTotalDict


class PreviewResultSummary(SdkBaseModel):
    key: str
    """The key identifier for this preview result summary."""

    total: RulePreviewTotal


class PreviewResultSummaryDict(TypedDict):
    key: str
    total: RulePreviewTotalDict
