from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AWSFMS_20180101_ASSOCIATE_ADMIN_ACCOUNT = "AWSFMS_20180101.AssociateAdminAccount"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
