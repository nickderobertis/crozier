

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventDeleteResponse(UniversalBaseModel):
    deleted_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="deletedCount"), pydantic.Field(alias="deletedCount")
    ]
    deleted_before: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="deletedBefore"), pydantic.Field(alias="deletedBefore")
    ] = None
    deleted_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="deletedAt"), pydantic.Field(alias="deletedAt")
    ]
    deleted_all: typing_extensions.Annotated[
        bool, FieldMetadata(alias="deletedAll"), pydantic.Field(alias="deletedAll")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
