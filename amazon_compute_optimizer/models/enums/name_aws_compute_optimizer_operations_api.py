from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsComputeOptimizerOperationsApi(str, Enum):
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. You can
    filter your idle resource recommendations by tag:key and tag-key tags. A tag:key is a key and value combination of a
    tag assigned to your idle resource recommendations. Use the tag key in the filter name and the tag value as the
    filter value. For example, to find all idle resource service recommendations that have a tag with the key of Owner
    and the value of TeamA, specify tag:Owner for the filter name and TeamA for the filter value. A tag-key is the key
    of a tag assigned to your i"""

    FINDING = "Finding"
    RESOURCE_TYPE = "ResourceType"

    __str__ = str.__str__


NameAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    NameAwsComputeOptimizerOperationsApi | str, open_enum_validator(NameAwsComputeOptimizerOperationsApi)
]
