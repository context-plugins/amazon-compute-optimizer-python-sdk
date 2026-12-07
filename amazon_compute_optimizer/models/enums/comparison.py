from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Comparison(str, Enum):
    """The comparison operator used to evaluate the attribute against the specified values."""

    STRING_EQUALS = "StringEquals"
    STRING_NOT_EQUALS = "StringNotEquals"
    STRING_EQUALS_IGNORE_CASE = "StringEqualsIgnoreCase"
    STRING_NOT_EQUALS_IGNORE_CASE = "StringNotEqualsIgnoreCase"
    STRING_LIKE = "StringLike"
    STRING_NOT_LIKE = "StringNotLike"
    NUMERIC_EQUALS = "NumericEquals"
    NUMERIC_NOT_EQUALS = "NumericNotEquals"
    NUMERIC_LESS_THAN = "NumericLessThan"
    NUMERIC_LESS_THAN_EQUALS = "NumericLessThanEquals"
    NUMERIC_GREATER_THAN = "NumericGreaterThan"
    NUMERIC_GREATER_THAN_EQUALS = "NumericGreaterThanEquals"
    STRING_EQUALS_IF_EXISTS = "StringEqualsIfExists"
    STRING_NOT_EQUALS_IF_EXISTS = "StringNotEqualsIfExists"
    STRING_EQUALS_IGNORE_CASE_IF_EXISTS = "StringEqualsIgnoreCaseIfExists"
    STRING_NOT_EQUALS_IGNORE_CASE_IF_EXISTS = "StringNotEqualsIgnoreCaseIfExists"
    STRING_LIKE_IF_EXISTS = "StringLikeIfExists"
    STRING_NOT_LIKE_IF_EXISTS = "StringNotLikeIfExists"
    NUMERIC_EQUALS_IF_EXISTS = "NumericEqualsIfExists"
    NUMERIC_NOT_EQUALS_IF_EXISTS = "NumericNotEqualsIfExists"
    NUMERIC_LESS_THAN_IF_EXISTS = "NumericLessThanIfExists"
    NUMERIC_LESS_THAN_EQUALS_IF_EXISTS = "NumericLessThanEqualsIfExists"
    NUMERIC_GREATER_THAN_IF_EXISTS = "NumericGreaterThanIfExists"
    NUMERIC_GREATER_THAN_EQUALS_IF_EXISTS = "NumericGreaterThanEqualsIfExists"

    __str__ = str.__str__


ComparisonOrStr: TypeAlias = Annotated[Comparison | str, open_enum_validator(Comparison)]
