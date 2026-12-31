

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReceiverInfo(UniversalBaseModel):
    """
    Receiver information.
    """

    receiver_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="receiverName"),
        pydantic.Field(alias="receiverName", description="Name of the customer who will pick up the order."),
    ] = None
    """
    Name of the customer who will pick up the order.
    """

    receiver_phone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="receiverPhone"),
        pydantic.Field(alias="receiverPhone", description="Phone number of the customer who will pick up the order."),
    ] = None
    """
    Phone number of the customer who will pick up the order.
    """

    user_comment: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userComment"),
        pydantic.Field(alias="userComment", description="Customer comment on the order."),
    ] = None
    """
    Customer comment on the order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
