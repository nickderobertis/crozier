

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VersionCommandResponse(UniversalBaseModel):
    version_command: typing_extensions.Annotated[
        str, FieldMetadata(alias="versionCommand"), pydantic.Field(alias="versionCommand")
    ]
    provision_key: typing_extensions.Annotated[
        str, FieldMetadata(alias="provisionKey"), pydantic.Field(alias="provisionKey")
    ]
    expiration_time: typing_extensions.Annotated[
        str, FieldMetadata(alias="expirationTime"), pydantic.Field(alias="expirationTime")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
