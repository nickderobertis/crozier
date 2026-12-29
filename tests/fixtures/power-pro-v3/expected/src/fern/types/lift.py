

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Lift(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    is_competition_lift: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isCompetitionLift"), pydantic.Field(alias="isCompetitionLift")
    ] = None
    parent_lift_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentLiftId"), pydantic.Field(alias="parentLiftId")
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
