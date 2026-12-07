from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTagLogicalOperator(str, Enum):
    """Specifies whether to combine multiple resource tags with AND, so that a resource must have all tags to be
    included or excluded, or OR, so that a resource must have at least one tag. Default: AND"""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


ResourceTagLogicalOperatorOrStr: TypeAlias = Annotated[
    ResourceTagLogicalOperator | str, open_enum_validator(ResourceTagLogicalOperator)
]
