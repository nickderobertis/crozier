

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class FanInCallback(UniversalBaseModel):
    """
    Submit `task` only once all fan-in predecessors have completed.

    `fan_in_key` is a Redis key for a set of pending predecessor task IDs.
    Each predecessor removes its own ID via `TaskStateProtocol.fan_in_complete`;
    when the set becomes empty the collector task is submitted.
    """

    task: "DagTaskSpec"
    fan_in_key: str
    error_callback: typing.Optional["DagTaskSpec"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .dag_task_spec import DagTaskSpec
from .dag_task_spec_dag_callbacks_item import DagTaskSpecDagCallbacksItem
from .dynamic_fan_out_callback import DynamicFanOutCallback
from .simple_callback import SimpleCallback

update_forward_refs(
    FanInCallback,
    DagTaskSpec=DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    DynamicFanOutCallback=DynamicFanOutCallback,
    SimpleCallback=SimpleCallback,
)
