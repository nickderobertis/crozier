

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Collaborator(UniversalBaseModel):
    user_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    email: typing.Optional[str] = None
    added_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="addedAt"), pydantic.Field(alias="addedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
