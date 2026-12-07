from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """Contains the source options for external metrics preferences."""

    DATADOG = "Datadog"
    DYNATRACE = "Dynatrace"
    NEW_RELIC = "NewRelic"
    INSTANA = "Instana"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
