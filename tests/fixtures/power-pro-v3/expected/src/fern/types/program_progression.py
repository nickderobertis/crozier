

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProgramProgression(UniversalBaseModel):
    id: typing.Optional[str] = None
    program_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="programId"), pydantic.Field(alias="programId")
    ] = None
    progression_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="progressionId"), pydantic.Field(alias="progressionId")
    ] = None
    lift_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="liftId"), pydantic.Field(alias="liftId")
    ] = None
    priority: typing.Optional[int] = None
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
