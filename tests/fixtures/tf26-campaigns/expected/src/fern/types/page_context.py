

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PageContext(UniversalBaseModel):
    """
    What the browser saw, for the overview agent to read.

    Text only. A screenshot used to travel here too, and it was dropped: it cost
    minutes of vision prefill per table and carried nothing the outline does not
    — once `data-outline-list` taught the outline to keep short-line cards like
    "banks that do not offer this", which is the one thing the picture had been
    covering for.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The page as a semantic outline, in markdown, wrapped in a `<page-snapshot>` element. Deliberately unbounded, like every other payload on its way to a model in this app: half a page answers a question about the other half wrongly.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
