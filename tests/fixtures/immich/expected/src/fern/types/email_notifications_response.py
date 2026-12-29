

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EmailNotificationsResponse(UniversalBaseModel):
    album_invite: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="albumInvite"),
        pydantic.Field(alias="albumInvite", description="Whether to receive email notifications for album invites"),
    ]
    """
    Whether to receive email notifications for album invites
    """

    album_update: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="albumUpdate"),
        pydantic.Field(alias="albumUpdate", description="Whether to receive email notifications for album updates"),
    ]
    """
    Whether to receive email notifications for album updates
    """

    enabled: bool = pydantic.Field()
    """
    Whether email notifications are enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
