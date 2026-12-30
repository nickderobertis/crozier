

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ModificationInfo(UniversalBaseModel):
    created_by: typing_extensions.Annotated[str, FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")]
    created_time: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdTime"), pydantic.Field(alias="createdTime")
    ]
    last_modified_by: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastModifiedBy"), pydantic.Field(alias="lastModifiedBy")
    ]
    last_modified_time: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="lastModifiedTime"), pydantic.Field(alias="lastModifiedTime")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
