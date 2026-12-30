

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .drive_info import DriveInfo
from .rekordbox_drive_status import RekordboxDriveStatus


class AnnotatedDrive(DriveInfo):
    rekordbox: typing.Optional[RekordboxDriveStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
