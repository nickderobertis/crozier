

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .load_strategy import LoadStrategy
from .set_scheme import SetScheme


class Prescription(UniversalBaseModel):
    id: typing.Optional[str] = None
    lift_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="liftId"), pydantic.Field(alias="liftId")
    ] = None
    load_strategy: typing_extensions.Annotated[
        typing.Optional[LoadStrategy], FieldMetadata(alias="loadStrategy"), pydantic.Field(alias="loadStrategy")
    ] = None
    set_scheme: typing_extensions.Annotated[
        typing.Optional[SetScheme], FieldMetadata(alias="setScheme"), pydantic.Field(alias="setScheme")
    ] = None
    order: typing.Optional[int] = None
    notes: typing.Optional[str] = None
    rest_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="restSeconds"), pydantic.Field(alias="restSeconds")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
