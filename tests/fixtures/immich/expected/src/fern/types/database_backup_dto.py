

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DatabaseBackupDto(UniversalBaseModel):
    filename: str = pydantic.Field()
    """
    Backup filename
    """

    filesize: int = pydantic.Field()
    """
    Backup file size
    """

    timezone: str = pydantic.Field()
    """
    Backup timezone
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
