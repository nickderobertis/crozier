

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .database_backup_dto import DatabaseBackupDto


class DatabaseBackupListResponseDto(UniversalBaseModel):
    backups: typing.List[DatabaseBackupDto] = pydantic.Field()
    """
    List of backups
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
