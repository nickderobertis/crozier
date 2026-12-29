

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .maintenance_detect_install_storage_folder_dto import MaintenanceDetectInstallStorageFolderDto


class MaintenanceDetectInstallResponseDto(UniversalBaseModel):
    storage: typing.List[MaintenanceDetectInstallStorageFolderDto]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
