from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource to tag."""

    rule_revision: int = Field(alias="ruleRevision")
    """The revision number of the automation rule to tag. This ensures you're tagging the correct version of the
    rule."""

    tags: list[AcoAutomationTag]
    """The tags to add to the resource."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64
    characters long and contain only alphanumeric characters, underscores, and hyphens."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    rule_revision: int
    tags: list[AcoAutomationTagDict]
    client_token: NotRequired[str]
