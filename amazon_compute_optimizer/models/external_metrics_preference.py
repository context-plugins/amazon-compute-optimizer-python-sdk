from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source import SourceOrStr


class ExternalMetricsPreference(SdkBaseModel):
    source: Optional[SourceOrStr] = UNSET
    """Contains the source options for external metrics preferences."""


class ExternalMetricsPreferenceDict(TypedDict):
    source: NotRequired[SourceOrStr]
