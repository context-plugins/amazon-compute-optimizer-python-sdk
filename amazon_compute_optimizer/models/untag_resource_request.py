from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource to untag."""

    rule_revision: int = Field(alias="ruleRevision")
    """The revision number of the automation rule to untag. This ensures you're untagging the correct version of the
    rule."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The keys of the tags to remove from the resource."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64
    characters long and contain only alphanumeric characters, underscores, and hyphens."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    rule_revision: int
    tag_keys: list[str]
    client_token: NotRequired[str]
