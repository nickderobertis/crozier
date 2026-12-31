

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_entry_category import ChangeEntryCategory
from .change_entry_policy_event import ChangeEntryPolicyEvent


class ChangeEntry(UniversalBaseModel):
    """
    One change entry, as the changelog feed and notifications return it.
    `type` and `category` say what changed. There is no `kind` field.
    """

    type: str = pydantic.Field()
    """
    `added` or `removed` for a privacy-label or accessibility
    change, `modified` for an age-rating change, `policy` for a
    privacy-policy event and `wayback` for a historical-import
    attempt. Those five are the change types. Notifications of other
    kinds carry a single entry with its own `type`, listed under
    `Notification.change_summary`, and the per-type flags don't
    filter those.
    """

    category: typing.Optional[ChangeEntryCategory] = pydantic.Field(default=None)
    """
    Left out on privacy-label changes. The app reads a missing
    category as `privacy-label`.
    """

    description: str = pydantic.Field()
    """
    The change as one English sentence. Every entry has one.
    """

    details: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Extra lines. An `added` entry for a whole new privacy type lists
    the type's data categories, but lists none when the new type
    arrives with no categories yet. So `details` doesn't tell a whole
    new privacy type from a category added to a type that was already
    there; the `New privacy label: ` prefix on `description` is what
    does. A privacy-policy entry gives the word count, how the text
    was fetched and what to do next.
    """

    policy_event: typing.Optional[ChangeEntryPolicyEvent] = pydantic.Field(default=None)
    """
    On `privacy-policy` entries. Only a `changed` event is flagged as a
    change or notified, and only while
    `flag.notifications.types.policy_updates` is on. Snapshots flagged
    by earlier versions can also hold `first` or `error`.
    """

    policy_version_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    On `privacy-policy` entries, the id of the stored policy version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
