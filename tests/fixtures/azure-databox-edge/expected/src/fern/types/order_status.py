

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .order_status_status import OrderStatusStatus


class OrderStatus(UniversalBaseModel):
    """
    Represents a single status change.
    """

    comments: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comments related to this status change.
    """

    status: OrderStatusStatus = pydantic.Field()
    """
    Status of the order as per the allowed status types.
    """

    update_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updateDateTime"),
        pydantic.Field(alias="updateDateTime", description="Time of status update."),
    ] = None
    """
    Time of status update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
