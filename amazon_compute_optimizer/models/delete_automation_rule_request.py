from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteAutomationRuleRequest(SdkBaseModel):
    rule_arn: str = Field(alias="ruleArn")
    """The ARN of the rule to delete."""

    rule_revision: int = Field(alias="ruleRevision")
    """The revision number of the rule to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique identifier to ensure idempotency of the request."""


class DeleteAutomationRuleRequestDict(TypedDict):
    rule_arn: str
    rule_revision: int
    client_token: NotRequired[str]
