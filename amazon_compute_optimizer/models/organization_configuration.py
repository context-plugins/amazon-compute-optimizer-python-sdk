from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_apply_order import RuleApplyOrderOrStr


class OrganizationConfiguration(SdkBaseModel):
    rule_apply_order: Optional[RuleApplyOrderOrStr] = Field(default=UNSET, alias="ruleApplyOrder")
    """Specifies when organization rules should be applied relative to account rules."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """List of specific Amazon Web Services account IDs where the organization rule should be applied."""


class OrganizationConfigurationDict(TypedDict):
    rule_apply_order: NotRequired[RuleApplyOrderOrStr]
    account_ids: NotRequired[list[str]]
