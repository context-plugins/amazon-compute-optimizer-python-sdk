from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAutomationRuleRequest(SdkBaseModel):
    rule_arn: str = Field(alias="ruleArn")
    """The ARN of the rule to retrieve."""


class GetAutomationRuleRequestDict(TypedDict):
    rule_arn: str
