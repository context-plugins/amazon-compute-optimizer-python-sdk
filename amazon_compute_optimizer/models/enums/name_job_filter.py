from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameJobFilter(str, Enum):
    """The name of the filter. Specify ResourceType to return export jobs of a specific resource type (for example,
    Ec2Instance). Specify JobStatus to return export jobs with a specific status (e.g, Complete)."""

    RESOURCE_TYPE = "ResourceType"
    JOB_STATUS = "JobStatus"

    __str__ = str.__str__


NameJobFilterOrStr: TypeAlias = Annotated[NameJobFilter | str, open_enum_validator(NameJobFilter)]
