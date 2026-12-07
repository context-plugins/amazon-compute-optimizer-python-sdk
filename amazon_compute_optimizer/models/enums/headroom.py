from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Headroom(str, Enum):
    """The headroom value in percentage used for the specified metric parameter. The following lists the valid values
    for CPU and memory utilization. CPU utilization: PERCENT_30 | PERCENT_20 | PERCENT_0 Memory utilization: PERCENT_30
    | PERCENT_20 | PERCENT_10"""

    PERCENT_30 = "PERCENT_30"
    PERCENT_20 = "PERCENT_20"
    PERCENT_10 = "PERCENT_10"
    PERCENT_0 = "PERCENT_0"

    __str__ = str.__str__


HeadroomOrStr: TypeAlias = Annotated[Headroom | str, open_enum_validator(Headroom)]
