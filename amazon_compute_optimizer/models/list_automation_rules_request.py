from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_filter import AcoAutomationFilter, AcoAutomationFilterDict


class ListAutomationRulesRequest(SdkBaseModel):
    filters: Optional[list[AcoAutomationFilter]] = UNSET
    """The filters to apply to the list of automation rules."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of automation rules to return in a single response. Valid range is 1-1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination to retrieve the next set of results when the response is truncated."""


class ListAutomationRulesRequestDict(TypedDict):
    filters: NotRequired[list[AcoAutomationFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
