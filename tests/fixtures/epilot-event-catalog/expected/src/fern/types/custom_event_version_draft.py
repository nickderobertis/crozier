

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_event_version_draft_change_class import CustomEventVersionDraftChangeClass
from .event_config import EventConfig
from .field_change import FieldChange


class CustomEventVersionDraft(UniversalBaseModel):
    """
    A pending successor to a published custom event, with the version it would become.
    """

    config: EventConfig
    change_class: CustomEventVersionDraftChangeClass = pydantic.Field()
    """
    How the draft differs from the live version.
    - `none`: nothing changed, so there is nothing to publish.
    - `minor`: purely additive — new payload fields or new graph nodes. Pinned consumers keep
      their exact shape once the additions are stripped.
    - `major`: an existing field's projection changed. The schema is unchanged, so only a
      version bump tells a pinned consumer that familiar fields now carry different values.
    - `blocked`: removals, retypes or loosened requiredness. These need a transformer only a
      human can author, or data that no longer travels with the event.
    """

    next_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The version this draft would be published as. Null when `change_class` is none or blocked.
    """

    changes: typing.List[FieldChange] = pydantic.Field()
    """
    Declared field-level changes against the live version.
    """

    remapped_fields: typing.List[str] = pydantic.Field()
    """
    Fields whose projection changed while their schema stayed identical.
    """

    added_nodes: typing.List[str] = pydantic.Field()
    """
    Entity-graph nodes this draft adds, which surface as new top-level payload keys.
    """

    blocked_reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Why the draft cannot be versioned automatically. Present only when `change_class` is `blocked`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
