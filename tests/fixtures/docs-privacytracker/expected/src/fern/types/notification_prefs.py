

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .notification_prefs_prefs import NotificationPrefsPrefs


class NotificationPrefs(UniversalBaseModel):
    """
    Per-type notification switches under two sets of names. The four
    snake_case keys are the `flag.notifications.types.*` feature flags.
    The nine camelCase keys are the types the Settings view and the bell
    use. Two types are in both sets: `labelChanges` is the same switch as
    `label_changes`, and `policyUpdates` the same as `policy_updates`.
    The other seven camelCase types are stored in the
    `notification_prefs` setting. Privacy-policy text changes are opt-in: `policy_updates` and
    `policyUpdates` stay false until
    `flag.notifications.types.policy_updates` is on.
    """

    prefs: NotificationPrefsPrefs = pydantic.Field()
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

    stored: typing.Dict[str, bool] = pydantic.Field()
    """
    Same values as `prefs`.
    """

    defaults: typing.Dict[str, bool] = pydantic.Field()
    """
    The Settings view's defaults, keyed by its own type names. Fixed
    values, not the flags' resolved state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
