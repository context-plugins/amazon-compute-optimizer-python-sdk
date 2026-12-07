from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_job_filter import NameJobFilterOrStr


class JobFilter(SdkBaseModel):
    name: Optional[NameJobFilterOrStr] = UNSET
    """The name of the filter. Specify ResourceType to return export jobs of a specific resource type (for example,
    Ec2Instance). Specify JobStatus to return export jobs with a specific status (e.g, Complete)."""

    values: Optional[list[str]] = UNSET
    """The value of the filter. The valid values for this parameter are as follows, depending on what you specify for
    the name parameter: Specify Ec2Instance or AutoScalingGroup if you specify the name parameter as ResourceType. There
    is no filter for EBS volumes because volume recommendations cannot be exported at this time. Specify Queued,
    InProgress, Complete, or Failed if you specify the name parameter as JobStatus."""


class JobFilterDict(TypedDict):
    name: NotRequired[NameJobFilterOrStr]
    values: NotRequired[list[str]]
