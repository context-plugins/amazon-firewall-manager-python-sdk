from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_type import DestinationTypeOrStr
from .enums.target_type import TargetTypeOrStr


class Route(SdkBaseModel):
    destination_type: Optional[DestinationTypeOrStr] = Field(default=UNSET, alias="DestinationType")
    """The type of destination for the route."""

    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="TargetType")
    """The type of target for the route."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The destination of the route."""

    target: Optional[str] = Field(default=UNSET, alias="Target")
    """The route's target."""


class RouteDict(TypedDict):
    destination_type: NotRequired[DestinationTypeOrStr]
    target_type: NotRequired[TargetTypeOrStr]
    destination: NotRequired[str]
    target: NotRequired[str]
