from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .preview_result_summary import PreviewResultSummary, PreviewResultSummaryDict


class ListAutomationRulePreviewSummariesResponse(SdkBaseModel):
    preview_result_summaries: Optional[list[PreviewResultSummary]] = Field(
        default=UNSET, alias="previewResultSummaries"
    )
    """The list of automation rule preview summaries that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListAutomationRulePreviewSummariesResponseDict(TypedDict):
    preview_result_summaries: NotRequired[list[PreviewResultSummaryDict]]
    next_token: NotRequired[str]
