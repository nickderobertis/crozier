

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .operations_user_created import OperationsUserCreated


class Operations(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the operation.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the operation.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Key for the operation. Must be unique within a given flow.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.
    """

    position_x: typing.Optional[int] = pydantic.Field(default=None)
    """
    Position of the operation on the X axis within the flow workspace.
    """

    position_y: typing.Optional[int] = pydantic.Field(default=None)
    """
    Position of the operation on the Y axis within the flow workspace.
    """

    options: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Options depending on the type of the operation.
    """

    resolve: typing.Optional["OperationsResolve"] = pydantic.Field(default=None)
    """
    The operation triggered when the current operation succeeds (or `then` logic of a condition operation).
    """

    reject: typing.Optional["OperationsReject"] = pydantic.Field(default=None)
    """
    The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).
    """

    flow: typing.Optional["OperationsFlow"] = None
    date_created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp in ISO8601 when the operation was created.
    """

    user_created: typing.Optional[OperationsUserCreated] = pydantic.Field(default=None)
    """
    The user who created the operation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .flows import Flows
from .flows_operation import FlowsOperation
from .flows_operations_item import FlowsOperationsItem
from .operations_flow import OperationsFlow
from .operations_reject import OperationsReject
from .operations_resolve import OperationsResolve

update_forward_refs(
    Operations,
    Flows=Flows,
    FlowsOperation=FlowsOperation,
    FlowsOperationsItem=FlowsOperationsItem,
    OperationsFlow=OperationsFlow,
    OperationsReject=OperationsReject,
    OperationsResolve=OperationsResolve,
)
