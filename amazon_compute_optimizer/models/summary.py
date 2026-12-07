from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_summary import NameSummaryOrStr
from .reason_code_summary import ReasonCodeSummary, ReasonCodeSummaryDict


class Summary(SdkBaseModel):
    name: Optional[NameSummaryOrStr] = UNSET
    """The finding classification of the recommendation."""

    value: Optional[float] = UNSET
    """The value of the recommendation summary."""

    reason_code_summaries: Optional[list[ReasonCodeSummary]] = Field(default=UNSET, alias="reasonCodeSummaries")
    """An array of objects that summarize a finding reason code."""


class SummaryDict(TypedDict):
    name: NotRequired[NameSummaryOrStr]
    value: NotRequired[float]
    reason_code_summaries: NotRequired[list[ReasonCodeSummaryDict]]
