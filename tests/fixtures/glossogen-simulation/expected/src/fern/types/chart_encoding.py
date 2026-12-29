

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChartEncoding(UniversalBaseModel):
    """
    Which of a query's measures the chart's axes read.

    ``measure_index`` is the measure a bar, line, or heatmap draws when the query
    groups by two keys and the second is the series. ``y_measure_index`` is the
    scatter's second axis. Both index into the query's ``measures`` list, so a
    reordered query keeps its chart pointing at the same position rather than at a
    name that may no longer be there.

    ``error_measure_index`` names a second measure over the same metric, usually its
    standard error, drawn as error bars on the measure at ``measure_index``. It is
    ``None`` when the chart carries none, which is not the same as zero spread: a bar
    with no error bars says nothing about its spread, and one with a zero-length bar
    says the spread was measured and was zero.

    It is the one field here with a default, and the reason is that this model is
    stored. A dashboard saved last month has to keep opening after a field is added,
    and a required field would turn every one of them into a validation error on read.
    Fields added to a stored spec from here on carry the same kind of default.
    """

    measure_index: int
    y_measure_index: int
    error_measure_index: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
