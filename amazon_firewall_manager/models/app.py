from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class App(SdkBaseModel):
    app_name: str = Field(alias="AppName")
    """The application's name."""

    protocol: str = Field(alias="Protocol")
    """The IP protocol name or number. The name can be one of tcp, udp, or icmp. For information on possible numbers,
    see Protocol Numbers."""

    port: int = Field(alias="Port")
    """The application's port number, for example 80."""


class AppDict(TypedDict):
    app_name: str
    protocol: str
    port: int
