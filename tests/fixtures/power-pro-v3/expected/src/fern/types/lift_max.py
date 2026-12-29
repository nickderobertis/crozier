

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lift_max_type import LiftMaxType


class LiftMax(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    lift_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="liftId"), pydantic.Field(alias="liftId")
    ] = None
    type: typing.Optional[LiftMaxType] = None
    value: typing.Optional[float] = None
    effective_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="effectiveDate"), pydantic.Field(alias="effectiveDate")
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
