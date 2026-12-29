

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Badge(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    category: typing.Optional[str] = None
    icon_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iconUrl"), pydantic.Field(alias="iconUrl")
    ] = None
    unlocked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="unlockedAt"), pydantic.Field(alias="unlockedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
