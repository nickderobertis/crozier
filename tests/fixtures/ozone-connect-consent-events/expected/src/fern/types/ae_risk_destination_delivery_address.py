

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_address import AeAddress
from .ae_risk_destination_delivery_address_recipient_name import AeRiskDestinationDeliveryAddressRecipientName
from .ae_risk_destination_delivery_address_recipient_type import AeRiskDestinationDeliveryAddressRecipientType


class AeRiskDestinationDeliveryAddress(UniversalBaseModel):
    """
    Destination Delivery Address
    """

    recipient_type: typing_extensions.Annotated[
        typing.Optional[AeRiskDestinationDeliveryAddressRecipientType],
        FieldMetadata(alias="RecipientType"),
        pydantic.Field(
            alias="RecipientType", description="The recipient of the goods whether an individual or a corporation."
        ),
    ] = None
    """
    The recipient of the goods whether an individual or a corporation.
    """

    recipient_name: typing_extensions.Annotated[
        typing.Optional[AeRiskDestinationDeliveryAddressRecipientName],
        FieldMetadata(alias="RecipientName"),
        pydantic.Field(
            alias="RecipientName",
            description="The name of the recipient of the goods, whether an individual or a corporation.",
        ),
    ] = None
    """
    The name of the recipient of the goods, whether an individual or a corporation.
    """

    national_address: typing_extensions.Annotated[
        typing.Optional[AeAddress], FieldMetadata(alias="NationalAddress"), pydantic.Field(alias="NationalAddress")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
