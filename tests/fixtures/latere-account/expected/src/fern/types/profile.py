

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Profile(UniversalBaseModel):
    """
    The person's own, in every context, and given to the sessions they start in their personal context.
    """

    call_me: str = pydantic.Field()
    """
    What the person asks to be called, at most `max_call_me` characters on one line; empty when not set.
    """

    max_call_me: int
    work: str = pydantic.Field()
    """
    One of `works`, empty when not set. A client words each in the reader's language.
    """

    works: typing.List[str] = pydantic.Field()
    """
    The kinds of work a person chooses from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
