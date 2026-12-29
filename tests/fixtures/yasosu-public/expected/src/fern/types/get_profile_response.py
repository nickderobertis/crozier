

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_type import SessionType
from .user_role import UserRole


class GetProfileResponse(UniversalBaseModel):
    """
    The profile of the current user
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name of the user, based on the linked auth services"),
    ] = None
    """
    Display name of the user, based on the linked auth services
    """

    session_type: typing_extensions.Annotated[
        SessionType,
        FieldMetadata(alias="sessionType"),
        pydantic.Field(
            alias="sessionType", description="The type of session that was used to make the current request"
        ),
    ]
    """
    The type of session that was used to make the current request
    """

    role: UserRole

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
