

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class SimpleCallback(UniversalBaseModel):
    """
    Submit `task` immediately when the parent task completes.
    """

    task: "DagTaskSpec"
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
from .fan_in_callback import FanInCallback

update_forward_refs(
    SimpleCallback,
    DagTaskSpec=DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    DynamicFanOutCallback=DynamicFanOutCallback,
    FanInCallback=FanInCallback,
)
