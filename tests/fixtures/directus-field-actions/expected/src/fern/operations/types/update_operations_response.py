

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ...types.x_metadata import XMetadata


class UpdateOperationsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List["Operations"]] = None
    meta: typing.Optional[XMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.flows import Flows
from ...types.flows_operation import FlowsOperation
from ...types.flows_operations_item import FlowsOperationsItem
from ...types.operations import Operations
from ...types.operations_flow import OperationsFlow
from ...types.operations_reject import OperationsReject
from ...types.operations_resolve import OperationsResolve

update_forward_refs(
    UpdateOperationsResponse,
    Flows=Flows,
    FlowsOperation=FlowsOperation,
    FlowsOperationsItem=FlowsOperationsItem,
    Operations=Operations,
    OperationsFlow=OperationsFlow,
    OperationsReject=OperationsReject,
    OperationsResolve=OperationsResolve,
)
