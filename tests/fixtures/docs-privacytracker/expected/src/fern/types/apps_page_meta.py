

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_page_meta_user_verdicts_value import AppsPageMetaUserVerdictsValue


class AppsPageMeta(UniversalBaseModel):
    """
    Present only when `meta=grid` was requested. Per-app side-band
    maps keyed by app id, scoped to this page's apps — an absent key
    means "no data" (no badge / undecided / no pending changes / no
    device links).
    """

    profile_badges: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="profileBadges"),
        pydantic.Field(alias="profileBadges", description="appId → privacy-profile match badge."),
    ] = None
    """
    appId → privacy-profile match badge.
    """

    pending_change_categories_by_app: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="pendingChangeCategoriesByApp"),
        pydantic.Field(
            alias="pendingChangeCategoriesByApp",
            description="appId → `{ privacy, accessibility, policy }` booleans for\nunacknowledged changes to review. `policy` comes from a\nflagged privacy-policy change, and only a text change recorded\nwhile `flag.notifications.types.policy_updates` is on (off by\ndefault) is flagged.",
        ),
    ] = None
    """
    appId → `{ privacy, accessibility, policy }` booleans for
    unacknowledged changes to review. `policy` comes from a
    flagged privacy-policy change, and only a text change recorded
    while `flag.notifications.types.policy_updates` is on (off by
    default) is flagged.
    """

    user_verdicts: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AppsPageMetaUserVerdictsValue]],
        FieldMetadata(alias="userVerdicts"),
        pydantic.Field(alias="userVerdicts", description="appId → the user's own verdict."),
    ] = None
    """
    appId → the user's own verdict.
    """

    app_device_map: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.List[str]]],
        FieldMetadata(alias="appDeviceMap"),
        pydantic.Field(alias="appDeviceMap", description="appId → linked device ids."),
    ] = None
    """
    appId → linked device ids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
