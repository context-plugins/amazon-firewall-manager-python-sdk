from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetNotificationChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetNotificationChannelError:
    def map(self, status_code: int, content: bytes) -> GetNotificationChannelErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_notification_channel_error_mapper: Final[
    ErrorMapper[GetNotificationChannelErrorBody]
] = _GetNotificationChannelError()
