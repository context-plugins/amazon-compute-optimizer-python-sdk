from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .summary_dimension import SummaryDimension, SummaryDimensionDict
from .summary_totals import SummaryTotals, SummaryTotalsDict
from .time_period import TimePeriod, TimePeriodDict


class AutomationEventSummary(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key identifier for this summary grouping."""

    dimensions: Optional[list[SummaryDimension]] = UNSET
    """The dimensions used to group this summary, such as event status."""

    time_period: Optional[TimePeriod] = Field(default=UNSET, alias="timePeriod")
    total: Optional[SummaryTotals] = UNSET


class AutomationEventSummaryDict(TypedDict):
    key: NotRequired[str]
    dimensions: NotRequired[list[SummaryDimensionDict]]
    time_period: NotRequired[TimePeriodDict]
    total: NotRequired[SummaryTotalsDict]
