

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_hangouts_extended_data_had_past_hangout_state import (
    AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataHadPastHangoutState,
)
from .apps_people_oz_external_mergedpeopleapi_hangouts_extended_data_invitation_status import (
    AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus,
)
from .apps_people_oz_external_mergedpeopleapi_hangouts_extended_data_user_type import (
    AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType,
)


class AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedData(UniversalBaseModel):
    """
    Extension data for use in Hangouts.
    """

    had_past_hangout_state: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataHadPastHangoutState],
        FieldMetadata(alias="hadPastHangoutState"),
        pydantic.Field(alias="hadPastHangoutState"),
    ] = None
    invitation_status: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus],
        FieldMetadata(alias="invitationStatus"),
        pydantic.Field(
            alias="invitationStatus",
            description="Populated for all contacts. Only set if had_past_hangout_state == HAD_PAST_HANGOUT. INVITATION_NEEDED is not a valid value because there already is a past hangout, which means either the invitation is still pending or it’s been accepted.",
        ),
    ] = None
    """
    Populated for all contacts. Only set if had_past_hangout_state == HAD_PAST_HANGOUT. INVITATION_NEEDED is not a valid value because there already is a past hangout, which means either the invitation is still pending or it’s been accepted.
    """

    is_bot: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBot"),
        pydantic.Field(alias="isBot", description="True if this is a Hangouts bot."),
    ] = None
    """
    True if this is a Hangouts bot.
    """

    is_dismissed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDismissed"), pydantic.Field(alias="isDismissed")
    ] = None
    is_favorite: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isFavorite"), pydantic.Field(alias="isFavorite")
    ] = None
    is_pinned: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPinned"), pydantic.Field(alias="isPinned")
    ] = None
    user_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType],
        FieldMetadata(alias="userType"),
        pydantic.Field(alias="userType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
