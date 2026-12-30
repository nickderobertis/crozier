

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityActionsReminderPerson(UniversalBaseModel):
    """
    A representation of a person other than the current user, who may have created the reminder for the current user, or will receive it from them.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description='REQUIRED. Their full name, which will be shown/spoken when referring to this person informally, e.g. "You have 2 reminders from Dave Smith."',
        ),
    ] = None
    """
    REQUIRED. Their full name, which will be shown/spoken when referring to this person informally, e.g. "You have 2 reminders from Dave Smith."
    """

    email_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="emailAddress"),
        pydantic.Field(alias="emailAddress", description="OPTIONAL. Their email address."),
    ] = None
    """
    OPTIONAL. Their email address.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(
            alias="gaiaId", description="REQUIRED. Their gaia id (used by the backend for CRUD operations)."
        ),
    ] = None
    """
    REQUIRED. Their gaia id (used by the backend for CRUD operations).
    """

    given_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="givenName"),
        pydantic.Field(
            alias="givenName",
            description='REQUIRED. Their given name, which will be shown/spoken when referring to this person informally, e.g. "You have 2 reminders from Dave."',
        ),
    ] = None
    """
    REQUIRED. Their given name, which will be shown/spoken when referring to this person informally, e.g. "You have 2 reminders from Dave."
    """

    photo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photoUrl"),
        pydantic.Field(
            alias="photoUrl",
            description="OPTIONAL. The URL of the photo. This field is read from photo field from go/people-api. Also see go/khdgk for URL formats. This field might be missing if user does not have photo URL available.",
        ),
    ] = None
    """
    OPTIONAL. The URL of the photo. This field is read from photo field from go/people-api. Also see go/khdgk for URL formats. This field might be missing if user does not have photo URL available.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
