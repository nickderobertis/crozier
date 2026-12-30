

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .action_state import ActionState
from .operation_branch import OperationBranch
from .operation_cashier import OperationCashier
from .operation_customer import OperationCustomer
from .operation_origin import OperationOrigin


class Base(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Transaction ID in the UDS.
    """

    date_created: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateCreated"),
        pydantic.Field(alias="dateCreated", description="Transaction date."),
    ] = None
    """
    Transaction date.
    """

    state: typing.Optional[ActionState] = None
    customer: typing.Optional[OperationCustomer] = None
    cashier: typing.Optional[OperationCashier] = pydantic.Field(default=None)
    """
    Cashier information.
    """

    branch: typing.Optional[OperationBranch] = pydantic.Field(default=None)
    """
    Branch information.
    """

    points: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number of points that will be deducted from the customer's balance when a transaction is completed. A negative value indicates deduction of points, and a positive value indicates accrual of points.
    """

    certificate_points: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="certificatePoints"),
        pydantic.Field(alias="certificatePoints", description="Number of deducted certificate points."),
    ] = None
    """
    Number of deducted certificate points.
    """

    receipt_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="receiptNumber"),
        pydantic.Field(alias="receiptNumber", description="Bill number."),
    ] = None
    """
    Bill number.
    """

    origin: typing.Optional[OperationOrigin] = pydantic.Field(default=None)
    """
    Reference to initial transaction (for transactions in state REVERSAL).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Operation_Purchase(Base):
    """
    Operation information.
    """

    action: typing.Literal["PURCHASE"] = "PURCHASE"
    total: typing.Optional[float] = None
    cash: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Operation = Operation_Purchase
