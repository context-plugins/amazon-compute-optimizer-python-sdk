from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MigrationEffort(str, Enum):
    """The level of effort required to migrate from the current instance type to the recommended instance type. For
    example, the migration effort is Low if Amazon EMR is the inferred workload type and an Amazon Web Services Graviton
    instance type is recommended. The migration effort is Medium if a workload type couldn't be inferred but an Amazon
    Web Services Graviton instance type is recommended. The migration effort is VeryLow if both the current and
    recommended instance types are of the same CPU architecture."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


MigrationEffortOrStr: TypeAlias = Annotated[MigrationEffort | str, open_enum_validator(MigrationEffort)]
