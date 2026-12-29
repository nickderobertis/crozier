

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProgramListItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    description: typing.Optional[str] = None
    cycle_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cycleId"), pydantic.Field(alias="cycleId")
    ] = None
    weekly_lookup_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="weeklyLookupId"), pydantic.Field(alias="weeklyLookupId")
    ] = None
    daily_lookup_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dailyLookupId"), pydantic.Field(alias="dailyLookupId")
    ] = None
    default_rounding: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="defaultRounding"), pydantic.Field(alias="defaultRounding")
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
