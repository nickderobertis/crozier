

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_query_spec import AnalysisQuerySpec
from .chart_encoding import ChartEncoding
from .chart_kind import ChartKind


class ChartSpec(UniversalBaseModel):
    """
    One chart: a title, a form, and the query behind it.

    The encoding is validated against the query it belongs to. An index pointing past
    the measures is not a visible error: every cell it reads comes back missing, so
    the chart draws an empty frame under a header still reporting its groups and runs.
    That is worse than a refusal, and it is what a saved chart does after a measure is
    removed from it.
    """

    chart_id: str
    title: str
    kind: ChartKind
    query: AnalysisQuerySpec
    encoding: ChartEncoding

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
