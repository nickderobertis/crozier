

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NotificationPrefsPrefs(UniversalBaseModel):
    """
    Every switch's current value, in this order: the four snake_case
    flag keys, each resolved through the flag cascade (your override,
    then the focus default, then the hard default), then all nine
    camelCase keys. `labelChanges` and `policyUpdates` repeat their
    flags' values. The other seven come from `notification_prefs`,
    with `defaults` filling any type that was never saved. If the flag
    resolver fails, `prefs` holds only the camelCase keys saved in
    `notification_prefs`.
    """

    label_changes: typing.Optional[bool] = None
    policy_updates: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Privacy-policy text changes. Off by default.
    """

    accessibility_changes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Off unless your focus includes accessibility.
    """

    new_privacy_types: typing.Optional[bool] = None
    label_changes: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="labelChanges"),
        pydantic.Field(alias="labelChanges", description="Same value as `label_changes`."),
    ] = None
    """
    Same value as `label_changes`.
    """

    profile_mismatch: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="profileMismatch"), pydantic.Field(alias="profileMismatch")
    ] = None
    policy_updates: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="policyUpdates"),
        pydantic.Field(alias="policyUpdates", description="Same value as `policy_updates`."),
    ] = None
    """
    Same value as `policy_updates`.
    """

    version_updates: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="versionUpdates"), pydantic.Field(alias="versionUpdates")
    ] = None
    import_completed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="importCompleted"), pydantic.Field(alias="importCompleted")
    ] = None
    manual_apps_prompt: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="manualAppsPrompt"), pydantic.Field(alias="manualAppsPrompt")
    ] = None
    ai_timeout: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="aiTimeout"), pydantic.Field(alias="aiTimeout")
    ] = None
    job_resumed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="jobResumed"),
        pydantic.Field(
            alias="jobResumed",
            description="The `sync_resumed`, `wayback_resumed`, `policy_resumed` and\n`*_stale_cleared` notices. Hiding them doesn't stop the job\nresuming; `flag.notifications.resume.enabled` is the separate\nswitch for whether those rows are written at all.",
        ),
    ] = None
    """
    The `sync_resumed`, `wayback_resumed`, `policy_resumed` and
    `*_stale_cleared` notices. Hiding them doesn't stop the job
    resuming; `flag.notifications.resume.enabled` is the separate
    switch for whether those rows are written at all.
    """

    parser_fallthrough: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="parserFallthrough"),
        pydantic.Field(alias="parserFallthrough", description="The `parser_fallthrough` warning."),
    ] = None
    """
    The `parser_fallthrough` warning.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
