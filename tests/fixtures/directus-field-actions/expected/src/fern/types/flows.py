

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .flows_status import FlowsStatus
from .flows_user_created import FlowsUserCreated


class Flows(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the flow.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the flow.
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    Icon displayed in the Admin App for the flow.
    """

    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Color of the icon displayed in the Admin App for the flow.
    """

    description: typing.Optional[str] = None
    status: typing.Optional[FlowsStatus] = pydantic.Field(default=None)
    """
    Current status of the flow.
    """

    trigger: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.
    """

    accountability: typing.Optional[str] = pydantic.Field(default=None)
    """
    The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.
    """

    options: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Options of the selected trigger for the flow.
    """

    operation: typing.Optional["FlowsOperation"] = pydantic.Field(default=None)
    """
    UUID of the operation connected to the trigger in the flow.
    """

    date_created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp in ISO8601 when the flow was created.
    """

    user_created: typing.Optional[FlowsUserCreated] = pydantic.Field(default=None)
    """
    The user who created the flow.
    """

    operations: typing.Optional[typing.List["FlowsOperationsItem"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .flows_operation import FlowsOperation
from .flows_operations_item import FlowsOperationsItem
from .operations import Operations
from .operations_flow import OperationsFlow
from .operations_reject import OperationsReject
from .operations_resolve import OperationsResolve

update_forward_refs(
    Flows,
    FlowsOperation=FlowsOperation,
    FlowsOperationsItem=FlowsOperationsItem,
    Operations=Operations,
    OperationsFlow=OperationsFlow,
    OperationsReject=OperationsReject,
    OperationsResolve=OperationsResolve,
)
