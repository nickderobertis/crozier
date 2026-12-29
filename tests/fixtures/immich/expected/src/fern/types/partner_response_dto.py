

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_avatar_color import UserAvatarColor


class PartnerResponseDto(UniversalBaseModel):
    """
    Partner response
    """

    avatar_color: typing_extensions.Annotated[
        UserAvatarColor, FieldMetadata(alias="avatarColor"), pydantic.Field(alias="avatarColor")
    ]
    email: str = pydantic.Field()
    """
    User email
    """

    id: str = pydantic.Field()
    """
    User ID
    """

    in_timeline: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inTimeline"),
        pydantic.Field(alias="inTimeline", description="Show in timeline"),
    ] = None
    """
    Show in timeline
    """

    name: str = pydantic.Field()
    """
    User name
    """

    profile_changed_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="profileChangedAt"),
        pydantic.Field(alias="profileChangedAt", description="Profile change date"),
    ]
    """
    Profile change date
    """

    profile_image_path: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="profileImagePath"),
        pydantic.Field(alias="profileImagePath", description="Profile image path"),
    ]
    """
    Profile image path
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
