

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_birthday_decoration_birthday_decoration_visibility import (
    SocialGraphApiProtoBirthdayDecorationBirthdayDecorationVisibility,
)


class SocialGraphApiProtoBirthdayDecoration(UniversalBaseModel):
    birthday_decoration_visibility: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoBirthdayDecorationBirthdayDecorationVisibility],
        FieldMetadata(alias="birthdayDecorationVisibility"),
        pydantic.Field(alias="birthdayDecorationVisibility"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
