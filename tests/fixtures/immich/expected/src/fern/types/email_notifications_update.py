

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EmailNotificationsUpdate(UniversalBaseModel):
    album_invite: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="albumInvite"),
        pydantic.Field(alias="albumInvite", description="Whether to receive email notifications for album invites"),
    ] = None
    """
    Whether to receive email notifications for album invites
    """

    album_update: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="albumUpdate"),
        pydantic.Field(alias="albumUpdate", description="Whether to receive email notifications for album updates"),
    ] = None
    """
    Whether to receive email notifications for album updates
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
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
