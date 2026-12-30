

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class DagTaskSpec(UniversalBaseModel):
    """
    Serialisable specification for a single task node.

    The `id` is pre-assigned at DAG construction time so that fan-in sets can
    reference it before the task is ever submitted.
    """

    id: typing.Optional[bytes] = None
    name: str
    queue: typing.Optional[str] = None
    version: typing.Optional[int] = None
    parameters: typing.Optional[typing.Dict[str, typing.Any]] = None
    dag_callbacks: typing.Optional[typing.List["DagTaskSpecDagCallbacksItem"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .dag_task_spec_dag_callbacks_item import DagTaskSpecDagCallbacksItem
from .dynamic_fan_out_callback import DynamicFanOutCallback
from .fan_in_callback import FanInCallback
from .simple_callback import SimpleCallback

update_forward_refs(
    DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    DynamicFanOutCallback=DynamicFanOutCallback,
    FanInCallback=FanInCallback,
    SimpleCallback=SimpleCallback,
)
