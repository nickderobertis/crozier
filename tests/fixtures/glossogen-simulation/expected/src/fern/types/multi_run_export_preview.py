

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_metric_column import ExportMetricColumn
from .export_value_column import ExportValueColumn


class MultiRunExportPreview(UniversalBaseModel):
    """
    Everything a client needs to describe an export before requesting it.

    ``raw_bytes_estimate`` is the on-disk size of the run folders a raw export
    would carry, and is ``None`` when it was not asked for. ``missing_run_ids``
    lists explicitly named ids that no longer resolve to a run this group owns.

    ``agent_row_count`` and ``message_row_count`` are what the agent and message
    tables would hold. Both are run-level totals rather than per-metric ones: an
    agent row is an agent and a message row is a message, so no choice of metrics
    changes either. The agent count is the registered roster, which is what that
    table is keyed on.

    ``round_context_row_estimate`` is the rounds the selection played, which is
    what a table of one row per run and round holds. It is an estimate and named
    one, because a round nothing was injected in has no row and the preview does
    not open the event logs to find out.
    """

    run_count: int
    run_ids: typing.List[str]
    scenario_names: typing.List[str]
    evaluated_run_count: int
    in_progress_run_count: int
    runs_without_report: typing.List[str]
    missing_run_ids: typing.List[str]
    raw_bytes_estimate: typing.Optional[int] = None
    agent_row_count: int
    message_row_count: int
    round_context_row_estimate: int
    columns: typing.List[ExportValueColumn]
    metrics: typing.List[ExportMetricColumn]
    max_run_count: int
    max_raw_bytes: int
    max_csv_bytes: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
