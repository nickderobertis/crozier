

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HtmlrenderWebkitHeadlessProtoRenderStatsCounter(UniversalBaseModel):
    """
    Render event counters.
    """

    count: typing.Optional[str] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    By convention, counters may contain a "." which we use to separate a metric name from a counter name in streamz.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
