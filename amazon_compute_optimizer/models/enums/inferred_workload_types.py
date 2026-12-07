from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InferredWorkloadTypes(str, Enum):
    """Describes the activation status of the inferred workload types preference. A status of Active confirms that the
    preference is applied in the latest recommendation refresh. A status of Inactive confirms that it's not yet applied
    to recommendations."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


InferredWorkloadTypesOrStr: TypeAlias = Annotated[
    InferredWorkloadTypes | str, open_enum_validator(InferredWorkloadTypes)
]
