

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .number_order_item import NumberOrderItem
from .number_order_status import NumberOrderStatus


class NumberOrder(UniversalBaseModel):
    """
    Represents an order created on the CallFire platform
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of an order
    """

    keywords: typing.Optional[NumberOrderItem] = None
    local_numbers: typing_extensions.Annotated[
        typing.Optional[NumberOrderItem], FieldMetadata(alias="localNumbers"), pydantic.Field(alias="localNumbers")
    ] = None
    sales_tax: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="salesTax"), pydantic.Field(alias="salesTax", description="~")
    ] = None
    """
    ~
    """

    status: typing.Optional[NumberOrderStatus] = pydantic.Field(default=None)
    """
    A current status of an order. Available values: NEW, PROCESSING, FINISHED, ERRORED, VOID, WAIT_FOR_PAYMENT, REJECTED
    """

    summary: typing.Optional[float] = pydantic.Field(default=None)
    """
    ~
    """

    toll_free_numbers: typing_extensions.Annotated[
        typing.Optional[NumberOrderItem],
        FieldMetadata(alias="tollFreeNumbers"),
        pydantic.Field(alias="tollFreeNumbers"),
    ] = None
    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    ~
    """

    total_cost: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalCost"),
        pydantic.Field(alias="totalCost", description="A total cost of an order"),
    ] = None
    """
    A total cost of an order
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
