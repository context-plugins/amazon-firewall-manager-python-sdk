from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutNotificationChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutNotificationChannelError:
    def map(self, status_code: int, content: bytes) -> PutNotificationChannelErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_notification_channel_error_mapper: Final[
    ErrorMapper[PutNotificationChannelErrorBody]
] = _PutNotificationChannelError()
