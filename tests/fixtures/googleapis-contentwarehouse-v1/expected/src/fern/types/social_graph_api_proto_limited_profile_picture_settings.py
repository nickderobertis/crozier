

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_limited_profile_picture_settings_profile_picture_option import (
    SocialGraphApiProtoLimitedProfilePictureSettingsProfilePictureOption,
)


class SocialGraphApiProtoLimitedProfilePictureSettings(UniversalBaseModel):
    profile_picture_option: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoLimitedProfilePictureSettingsProfilePictureOption],
        FieldMetadata(alias="profilePictureOption"),
        pydantic.Field(alias="profilePictureOption"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
