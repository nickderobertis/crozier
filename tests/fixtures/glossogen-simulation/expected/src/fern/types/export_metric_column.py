

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExportMetricColumn(UniversalBaseModel):
    """
    One evaluator metric an export can carry.

    ``rounds_reported`` is how many round observations this metric carries across
    the selection. It is not a row count: every metric is a column, so metrics
    share the rows they fall on. The largest of them is what a caller estimates
    the round table's height from, since one metric's rounds are usually a subset
    of another's rather than disjoint.

    There is no per-metric agent count. The agent table is keyed on the run's
    registered roster, so its height is ``agent_row_count`` on the selection and
    no choice of metrics moves it.
    """

    metric_name: str
    label: str
    score_unit: str
    runs_with_value: int
    rounds_reported: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
