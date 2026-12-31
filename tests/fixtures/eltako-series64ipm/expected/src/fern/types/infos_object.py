

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .version_object import VersionObject


class InfosObject(UniversalBaseModel):
    """
    System information
    """

    software_version: typing_extensions.Annotated[
        VersionObject, FieldMetadata(alias="softwareVersion"), pydantic.Field(alias="softwareVersion")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
