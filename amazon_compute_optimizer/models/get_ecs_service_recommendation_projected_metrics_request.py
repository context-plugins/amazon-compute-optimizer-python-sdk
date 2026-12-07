from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.stat import StatOrStr


class GetEcsServiceRecommendationProjectedMetricsRequest(SdkBaseModel):
    service_arn: str = Field(alias="serviceArn")
    """The ARN that identifies the Amazon ECS service. The following is the format of the ARN:
    arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name"""

    stat: StatOrStr
    """The statistic of the projected metrics."""

    period: int
    """The granularity, in seconds, of the projected metrics data points."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The timestamp of the first projected metrics data point to return."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The timestamp of the last projected metrics data point to return."""


class GetEcsServiceRecommendationProjectedMetricsRequestDict(TypedDict):
    service_arn: str
    stat: StatOrStr
    period: int
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
