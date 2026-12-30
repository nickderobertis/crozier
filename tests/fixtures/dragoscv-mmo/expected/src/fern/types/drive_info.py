

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drive_info_type import DriveInfoType


class DriveInfo(UniversalBaseModel):
    path: str
    label: str
    format: str
    total_size: typing_extensions.Annotated[float, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize")]
    free_space: typing_extensions.Annotated[float, FieldMetadata(alias="freeSpace"), pydantic.Field(alias="freeSpace")]
    used_space: typing_extensions.Annotated[float, FieldMetadata(alias="usedSpace"), pydantic.Field(alias="usedSpace")]
    type: DriveInfoType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
