

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .data_preferences_zero_retention_by import DataPreferencesZeroRetentionBy


class DataPreferences(UniversalBaseModel):
    """
    The person's own data section, in every context they work in, and who holds Zero data retention on in the token's context.
    """

    zero_retention: bool = pydantic.Field()
    """
    The person's own Zero data retention, `false` until the person sets it. While it is on, the model requests of the person's sessions, of their own API keys and of Parsing in their personal context go only to endpoints whose terms keep nothing of them, by each model's data terms: a model such an endpoint serves runs through it alone, and a model none serves is not available, so a level with no other is refused `zero_retention`, and a change to such a model and a message into a session on one are refused `zero_retention`; Auto's decisions about the person's messages go only to such endpoints too. A session that took it keeps it until the session ends, the setting turned off or not; a key is released when it is turned off. It is the person's own choice: in an organization's context, the organization's setting can hold Zero data retention on while this reads `false` (see `zero_retention_by`).
    """

    zero_retention_by: typing.Optional[DataPreferencesZeroRetentionBy] = pydantic.Field(default=None)
    """
    Present while Zero data retention is on for the person in the token's context: `organization` while the context's organization keeps it on, which it does until an owner or an admin turns it off, whatever the person chose, so a client shows the person's switch on and not theirs to change there; `person` while only the person's own setting holds it.
    """

    zero_retention_routes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    `true`: Zero data retention sends a session's model requests only to endpoints that keep nothing of them, closing only a model no such endpoint serves, rather than closing every model one of whose endpoints may keep a request. A client offers the setting where this is `true`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
