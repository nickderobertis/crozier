

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_profile_name_modification_history_quota_enforcement_status import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus,
)


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistory(UniversalBaseModel):
    """
    See ABUSE_NAME_LAST_MODIFIED in //depot/google3/focus/backend/proto/backend.proto which maps to //depot/google3/focus/proto/profileattribute.proto
    """

    computed_name_changes_remaining: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="computedNameChangesRemaining"),
        pydantic.Field(
            alias="computedNameChangesRemaining",
            description="The number of name changes remaining at RPC request time. This can be more than name_changes_remaining, if user hasn't changed name for some time and accrued quota since last change.",
        ),
    ] = None
    """
    The number of name changes remaining at RPC request time. This can be more than name_changes_remaining, if user hasn't changed name for some time and accrued quota since last change.
    """

    computed_nickname_changes_remaining: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="computedNicknameChangesRemaining"),
        pydantic.Field(
            alias="computedNicknameChangesRemaining",
            description="The number of nickname changes remaining at RPC request time. This can be more than nickname_changes_remaining, if user hasn't changed nickname for some time and accrued quota since last change.",
        ),
    ] = None
    """
    The number of nickname changes remaining at RPC request time. This can be more than nickname_changes_remaining, if user hasn't changed nickname for some time and accrued quota since last change.
    """

    name_changes_remaining: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nameChangesRemaining"),
        pydantic.Field(
            alias="nameChangesRemaining",
            description="The number of name changes remaining at the time the name was last modified.",
        ),
    ] = None
    """
    The number of name changes remaining at the time the name was last modified.
    """

    name_last_modified: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nameLastModified"),
        pydantic.Field(
            alias="nameLastModified", description="The last time the profile name was modified in milliseconds UTC."
        ),
    ] = None
    """
    The last time the profile name was modified in milliseconds UTC.
    """

    nickname_changes_remaining: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nicknameChangesRemaining"),
        pydantic.Field(
            alias="nicknameChangesRemaining",
            description="The number of nickname changes remaining at the time the nickname was last modified.",
        ),
    ] = None
    """
    The number of nickname changes remaining at the time the nickname was last modified.
    """

    nickname_last_modified: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nicknameLastModified"),
        pydantic.Field(
            alias="nicknameLastModified",
            description="The last time the profile nickname was modified in milliseconds UTC.",
        ),
    ] = None
    """
    The last time the profile nickname was modified in milliseconds UTC.
    """

    quota_enforcement_status: typing_extensions.Annotated[
        typing.Optional[
            AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus
        ],
        FieldMetadata(alias="quotaEnforcementStatus"),
        pydantic.Field(alias="quotaEnforcementStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
