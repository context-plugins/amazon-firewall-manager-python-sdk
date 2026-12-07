from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationType(str, Enum):
    """The type of destination for the route."""

    IPV4 = "IPV4"
    IPV6 = "IPV6"
    PREFIX_LIST = "PREFIX_LIST"

    __str__ = str.__str__


DestinationTypeOrStr: TypeAlias = Annotated[DestinationType | str, open_enum_validator(DestinationType)]
