from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Schedule(SdkBaseModel):
    schedule_expression: Optional[str] = Field(default=UNSET, alias="scheduleExpression")
    """The expression that defines when the schedule runs. cron expression is supported. A cron expression consists of
    six fields separated by white spaces: (minutes hours day_of_month month day_of_week year) You can schedule rules to
    run at most once per day. Your cron expression must use specific values (not wildcards) for the minutes and hours
    fields. For example: (30 12 * * *) runs daily at 12:30 PM UTC."""

    schedule_expression_timezone: Optional[str] = Field(default=UNSET, alias="scheduleExpressionTimezone")
    """The timezone to use when interpreting the schedule expression."""

    execution_window_in_minutes: Optional[int] = Field(default=UNSET, alias="executionWindowInMinutes")
    """The time window in minutes during which the automation rule can start implementing recommended actions."""


class ScheduleDict(TypedDict):
    schedule_expression: NotRequired[str]
    schedule_expression_timezone: NotRequired[str]
    execution_window_in_minutes: NotRequired[int]
