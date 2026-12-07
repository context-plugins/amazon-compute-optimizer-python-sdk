from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[AcoAutomationTag]] = UNSET
    """The list of tags associated with the specified resource."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[AcoAutomationTagDict]]
