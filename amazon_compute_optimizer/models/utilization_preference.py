from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customizable_metric_parameters import CustomizableMetricParameters, CustomizableMetricParametersDict
from .enums.metric_name import MetricNameOrStr


class UtilizationPreference(SdkBaseModel):
    metric_name: Optional[MetricNameOrStr] = Field(default=UNSET, alias="metricName")
    """The name of the resource utilization metric name to customize."""

    metric_parameters: Optional[CustomizableMetricParameters] = Field(default=UNSET, alias="metricParameters")


class UtilizationPreferenceDict(TypedDict):
    metric_name: NotRequired[MetricNameOrStr]
    metric_parameters: NotRequired[CustomizableMetricParametersDict]
