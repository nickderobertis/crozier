

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Instructions(UniversalBaseModel):
    """
    The person's standing instructions, given to each session they start in their personal context, after the agent's own. A change applies from their next session.
    """

    max_chars: int
    text: str = pydantic.Field()
    """
    At most `max_chars` characters; text in a script whose characters take three or four bytes in UTF-8 reaches the limit sooner. Empty when not set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
