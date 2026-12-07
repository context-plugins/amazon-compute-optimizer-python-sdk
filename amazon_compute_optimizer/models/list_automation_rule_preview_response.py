from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .preview_result import PreviewResult, PreviewResultDict


class ListAutomationRulePreviewResponse(SdkBaseModel):
    preview_results: Optional[list[PreviewResult]] = Field(default=UNSET, alias="previewResults")
    """The list of actions that would be taken based on the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListAutomationRulePreviewResponseDict(TypedDict):
    preview_results: NotRequired[list[PreviewResultDict]]
    next_token: NotRequired[str]
