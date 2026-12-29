

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateProfileImageResponseDto(UniversalBaseModel):
    profile_changed_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="profileChangedAt"),
        pydantic.Field(alias="profileChangedAt", description="Profile image change date"),
    ]
    """
    Profile image change date
    """

    profile_image_path: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="profileImagePath"),
        pydantic.Field(alias="profileImagePath", description="Profile image file path"),
    ]
    """
    Profile image file path
    """

    user_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="User ID")
    ]
    """
    User ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
