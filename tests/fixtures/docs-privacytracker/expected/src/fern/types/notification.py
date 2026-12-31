

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .change_entry import ChangeEntry


class Notification(UniversalBaseModel):
    """
    One row of the bell feed, with the database's column names. There is
    no `kind` field: what a notification is about is in `change_summary`.
    """

    id: str
    app_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Apple's numeric track ID, or one of these synthetic ids:
    `__sync_resume__`, `__wayback_resume__`, `__policy_resume__`,
    `__import__`, `__manual_apps__`, `__ai_timeout__`,
    `__parser_fallthrough__`.
    """

    app_name: str = pydantic.Field()
    """
    The app's name when the notification was written, or a label
    such as `App Store sync` or `Import finished`.
    """

    change_summary: typing.List[ChangeEntry] = pydantic.Field()
    """
    What the notification is about. A label change lists every change
    one sync found: privacy-label entries, which have no `category`,
    plus any `accessibility` and `age-rating` entries. A privacy-policy
    text change has one entry with `type` `policy`, `category`
    `privacy-policy` and `policy_event` `changed`. It's written only
    while `flag.notifications.types.policy_updates` is on.
    
    Every other notification has one entry whose `type` names it:
    `sync_resumed` or `sync_stale_cleared` after a restart (and the
    `wayback_` and `policy_` equivalents), `import_completed`,
    `manual_apps_prompt`, `ai_timeout`, `profile_mismatch`,
    `version_update` or `parser_fallthrough`. These entries carry
    their own fields beside `description`, such as `appsRemaining`
    and `totalApps` on a resume notice.
    
    The server filters entries by the four
    `flag.notifications.types.*` flags, and only an entry whose
    `type` is one of the five change types (`added`, `removed`,
    `modified`, `policy`, `wayback`) is filtered at all. Among those,
    `privacy-policy` entries follow `policy_updates`, `accessibility`
    entries follow `accessibility_changes`, an `added` entry whose
    `description` starts `New privacy label: ` follows
    `new_privacy_types`, and every other one follows `label_changes`.
    An `added` entry for a category added to a type that was already
    there is a `label_changes` entry, not a `new_privacy_types` one;
    `details` doesn't decide this, because it's the whole-new type
    that carries the category titles. Entries whose flag is off are
    removed, and a notification left with none is dropped.
    
    The single-entry notifications above carry a `type` outside those
    five, so none of the four flags governs them and they stay in the
    list and the unread count whatever the flags are set to. So does
    an entry with a `type` this list doesn't name. The bell applies
    the user's own switch for each of them instead, as
    `GET /api/notifications` describes.
    """

    created_at: int = pydantic.Field()
    """
    Unix timestamp (ms).
    """

    read: int = pydantic.Field()
    """
    1 once the notification has been marked read.
    """

    stale: int = pydantic.Field()
    """
    1 once an import row that pointed at this app is re-matched to a
    different App Store listing. The bell shows these rows faded and
    struck through.
    """

    icon_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iconUrl"),
        pydantic.Field(
            alias="iconUrl",
            description="Icon of the tracked app with this `app_id`. Null for synthetic\nids, for apps no longer tracked and for apps with no stored icon.",
        ),
    ] = None
    """
    Icon of the tracked app with this `app_id`. Null for synthetic
    ids, for apps no longer tracked and for apps with no stored icon.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
