

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .storage_folder import StorageFolder


class MaintenanceDetectInstallStorageFolderDto(UniversalBaseModel):
    files: int = pydantic.Field()
    """
    Number of files in the folder
    """

    folder: StorageFolder
    readable: bool = pydantic.Field()
    """
    Whether the folder is readable
    """

    writable: bool = pydantic.Field()
    """
    Whether the folder is writable
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
