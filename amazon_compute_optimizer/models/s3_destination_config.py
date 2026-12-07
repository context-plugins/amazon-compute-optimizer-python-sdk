from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3DestinationConfig(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The name of the Amazon S3 bucket to use as the destination for an export job."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The Amazon S3 bucket prefix for an export job."""


class S3DestinationConfigDict(TypedDict):
    bucket: NotRequired[str]
    key_prefix: NotRequired[str]
