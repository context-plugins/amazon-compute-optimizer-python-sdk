from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .double_criteria_condition import DoubleCriteriaCondition, DoubleCriteriaConditionDict
from .integer_criteria_condition import IntegerCriteriaCondition, IntegerCriteriaConditionDict
from .resource_tags_criteria_condition import ResourceTagsCriteriaCondition, ResourceTagsCriteriaConditionDict
from .string_criteria_condition import StringCriteriaCondition, StringCriteriaConditionDict


class Criteria(SdkBaseModel):
    region: Optional[list[StringCriteriaCondition]] = UNSET
    """Filter criteria for Amazon Web Services regions where resources must be located."""

    resource_arn: Optional[list[StringCriteriaCondition]] = Field(default=UNSET, alias="resourceArn")
    """Filter criteria for specific resource ARNs to include or exclude."""

    ebs_volume_type: Optional[list[StringCriteriaCondition]] = Field(default=UNSET, alias="ebsVolumeType")
    """Filter criteria for EBS volume types, such as gp2, gp3, io1, io2, st1, or sc1."""

    ebs_volume_size_in_gib: Optional[list[IntegerCriteriaCondition]] = Field(default=UNSET, alias="ebsVolumeSizeInGib")
    """Filter criteria for EBS volume sizes in gibibytes (GiB)."""

    estimated_monthly_savings: Optional[list[DoubleCriteriaCondition]] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )
    """Filter criteria for estimated monthly cost savings from the recommended action."""

    resource_tag: Optional[list[ResourceTagsCriteriaCondition]] = Field(default=UNSET, alias="resourceTag")
    """Filter criteria for resource tags, allowing filtering by tag key and value combinations."""

    look_back_period_in_days: Optional[list[IntegerCriteriaCondition]] = Field(
        default=UNSET, alias="lookBackPeriodInDays"
    )
    """Filter criteria for the lookback period in days used to analyze resource utilization."""

    restart_needed: Optional[list[StringCriteriaCondition]] = Field(default=UNSET, alias="restartNeeded")
    """Filter criteria indicating whether the recommended action requires a resource restart."""


class CriteriaDict(TypedDict):
    region: NotRequired[list[StringCriteriaConditionDict]]
    resource_arn: NotRequired[list[StringCriteriaConditionDict]]
    ebs_volume_type: NotRequired[list[StringCriteriaConditionDict]]
    ebs_volume_size_in_gib: NotRequired[list[IntegerCriteriaConditionDict]]
    estimated_monthly_savings: NotRequired[list[DoubleCriteriaConditionDict]]
    resource_tag: NotRequired[list[ResourceTagsCriteriaConditionDict]]
    look_back_period_in_days: NotRequired[list[IntegerCriteriaConditionDict]]
    restart_needed: NotRequired[list[StringCriteriaConditionDict]]
