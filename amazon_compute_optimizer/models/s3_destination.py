from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Destination(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The name of the Amazon S3 bucket used as the destination of an export file."""

    key: Optional[str] = UNSET
    """The Amazon S3 bucket key of an export file. The key uniquely identifies the object, or export file, in the S3
    bucket."""

    metadata_key: Optional[str] = Field(default=UNSET, alias="metadataKey")
    """The Amazon S3 bucket key of a metadata file. The key uniquely identifies the object, or metadata file, in the S3
    bucket."""


class S3DestinationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    metadata_key: NotRequired[str]
