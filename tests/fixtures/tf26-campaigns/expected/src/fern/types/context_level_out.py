

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContextLevelOut(UniversalBaseModel):
    """
    How full one conversation's thread is, and when it compacts.

    Every figure is in the units the agent's own threshold uses, read from the
    middleware that governs that thread. The alternative -- counting separately
    for display -- produces a number that drifts from the one that actually
    fires, which is worse than showing nothing.
    """

    used_tokens: int = pydantic.Field()
    """
    Tokens the conversation currently occupies.
    """

    usable_tokens: int = pydantic.Field()
    """
    What the conversation can occupy: the window the model's host reports, less the system prompt and tool schemas that ride on every request and no summary can remove.
    """

    fraction: float = pydantic.Field()
    """
    used/usable, clamped to 1.0.
    """

    compact_at_tokens: int = pydantic.Field()
    """
    The level at which compaction happens without being asked.
    """

    tokens_until_compaction: int = pydantic.Field()
    """
    Headroom before that, floored at 0.
    """

    keep_messages: int = pydantic.Field()
    """
    Messages left verbatim when it does; the rest become a summary.
    """

    message_count: int = pydantic.Field()
    """
    Messages currently on the thread.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
