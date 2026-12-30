

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_web_key_dto import JsonWebKeyDto
from .key_type import KeyType


class KeyInfoDto(UniversalBaseModel):
    id: str
    type: KeyType
    default: bool
    public_key: typing_extensions.Annotated[
        JsonWebKeyDto, FieldMetadata(alias="publicKey"), pydantic.Field(alias="publicKey")
    ]
    created_date: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdDate"), pydantic.Field(alias="createdDate")
    ]
    modified_date: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="modifiedDate"), pydantic.Field(alias="modifiedDate")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
