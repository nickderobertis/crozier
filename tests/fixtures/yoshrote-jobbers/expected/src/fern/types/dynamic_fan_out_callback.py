

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class DynamicFanOutCallback(UniversalBaseModel):
    """
    Declarative dynamic fan-out driven by the dispatcher task's result data.

    The processor reads arm parameters from the dispatcher task's results and
    spawns one arm instance per entry.

    ``arm_root`` is a template ``DAGTaskSpec`` for the root of each arm chain.
    Each entry in ``dispatcher.results[items_key]`` (a list of dicts) is
    shallow-merged into the arm root's parameters (entry values take precedence
    over the template's static parameters).

    ``collector`` is submitted once all arm terminals have completed (fan-in).

    ``propagate_fan_in`` mirrors the same field on ``DynamicFanOut``: when
    ``True`` (the default), if this dispatcher is itself an arm of an outer
    fan-in, the outer fan-in responsibility is transferred to ``collector``
    so the outer fan-in waits for the collector rather than the dispatcher.

    This callback type is produced by the mermaid parser when it encounters a
    ``-->>`` fan-out edge.  Task functions that need runtime control over arm
    structure should continue to use ``DynamicFanOut`` / ``TaskResult`` instead.
    """

    arm_root: "DagTaskSpec"
    collector: "DagTaskSpec"
    items_key: typing.Optional[str] = None
    fan_in_ttl: typing.Optional[int] = None
    propagate_fan_in: typing.Optional[bool] = None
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
from .fan_in_callback import FanInCallback
from .simple_callback import SimpleCallback

update_forward_refs(
    DynamicFanOutCallback,
    DagTaskSpec=DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    FanInCallback=FanInCallback,
    SimpleCallback=SimpleCallback,
)
