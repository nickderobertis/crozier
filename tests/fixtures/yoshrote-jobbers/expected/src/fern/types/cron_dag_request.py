

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .concurrency_policy import ConcurrencyPolicy


class CronDagRequest(UniversalBaseModel):
    """
    Request body for creating or updating a cron-scheduled DAG.
    """

    name: str = pydantic.Field()
    """
    Human-readable name for the cron entry.
    """

    cron_expr: str = pydantic.Field()
    """
    Standard 5-field cron expression (e.g. '0 6 * * *').
    """

    diagram: str = pydantic.Field()
    """
    Mermaid flowchart text describing the DAG.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the entry fires on schedule.
    """

    concurrency_policy: typing.Optional[ConcurrencyPolicy] = pydantic.Field(default=None)
    """
    What to do when a new run fires while the previous one is still active.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
