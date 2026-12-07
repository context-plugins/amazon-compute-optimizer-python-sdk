from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_destination import S3Destination, S3DestinationDict


class ExportDestination(SdkBaseModel):
    s3: Optional[S3Destination] = UNSET


class ExportDestinationDict(TypedDict):
    s3: NotRequired[S3DestinationDict]
