from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEffectiveRecommendationPreferencesRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource for which to confirm effective recommendation preferences. Only
    EC2 instance and Auto Scaling group ARNs are currently supported."""


class GetEffectiveRecommendationPreferencesRequestDict(TypedDict):
    resource_arn: str
