

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .component import Component


class ComponentsResponse(UniversalBaseModel):
    """
    Everything a topic page needs to render, in one response.

    `components` is ordered, and the order is meaningful -- it is the producer's
    argument, not an arbitrary set. The frontend preserves it and computes
    widths itself.
    """

    category: str = pydantic.Field()
    """
    A key from GET /api/components.
    """

    generated_at: typing.Optional[str] = pydantic.Field(default=None)
    """
    When the producer built these, ISO-8601. Empty if unknown.
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    fixture | agent. Until the RAG agent lands these are hand-written development fixtures; the UI marks them so nobody reads placeholder content as bank data.
    """

    components: typing.Optional[typing.List[Component]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
