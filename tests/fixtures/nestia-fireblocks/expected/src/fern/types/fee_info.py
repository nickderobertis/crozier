

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FeeInfo(UniversalBaseModel):
    """
    Details of the transaction's fee.
    """

    network_fee: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="networkFee"),
        pydantic.Field(alias="networkFee", description="The fee paid to the network"),
    ] = None
    """
    The fee paid to the network
    """

    service_fee: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceFee"),
        pydantic.Field(
            alias="serviceFee",
            description="The total fee deducted by the exchange from the actual requested amount (serviceFee = amount - netAmount)",
        ),
    ] = None
    """
    The total fee deducted by the exchange from the actual requested amount (serviceFee = amount - netAmount)
    """

    gas_price: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gasPrice"), pydantic.Field(alias="gasPrice")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
