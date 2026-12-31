

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class DagTaskSpecDagCallbacksItem_DynamicFanout(UniversalBaseModel):
    type: typing.Literal["dynamic_fanout"] = "dynamic_fanout"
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


class DagTaskSpecDagCallbacksItem_FanIn(UniversalBaseModel):
    type: typing.Literal["fan_in"] = "fan_in"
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


class DagTaskSpecDagCallbacksItem_Simple(UniversalBaseModel):
    type: typing.Literal["simple"] = "simple"
    task: "DagTaskSpec"
    error_callback: typing.Optional["DagTaskSpec"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


DagTaskSpecDagCallbacksItem = typing_extensions.Annotated[
    typing.Union[
        DagTaskSpecDagCallbacksItem_DynamicFanout, DagTaskSpecDagCallbacksItem_FanIn, DagTaskSpecDagCallbacksItem_Simple
    ],
    pydantic.Field(discriminator="type"),
]
from .dag_task_spec import DagTaskSpec
from .fan_in_callback import FanInCallback
from .simple_callback import SimpleCallback
from .dynamic_fan_out_callback import DynamicFanOutCallback

update_forward_refs(
    DagTaskSpecDagCallbacksItem_DynamicFanout,
    DagTaskSpec=DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    FanInCallback=FanInCallback,
    SimpleCallback=SimpleCallback,
)
update_forward_refs(
    DagTaskSpecDagCallbacksItem_FanIn,
    DagTaskSpec=DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    DynamicFanOutCallback=DynamicFanOutCallback,
    SimpleCallback=SimpleCallback,
)
update_forward_refs(
    DagTaskSpecDagCallbacksItem_Simple,
    DagTaskSpec=DagTaskSpec,
    DagTaskSpecDagCallbacksItem=DagTaskSpecDagCallbacksItem,
    DynamicFanOutCallback=DynamicFanOutCallback,
    FanInCallback=FanInCallback,
)
