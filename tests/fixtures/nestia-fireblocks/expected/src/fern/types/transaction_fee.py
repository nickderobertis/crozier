

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TransactionFee(UniversalBaseModel):
    fee_per_byte: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="feePerByte"), pydantic.Field(alias="feePerByte")
    ] = None
    gas_price: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gasPrice"), pydantic.Field(alias="gasPrice")
    ] = None
    gas_limit: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gasLimit"), pydantic.Field(alias="gasLimit")
    ] = None
    network_fee: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="networkFee"), pydantic.Field(alias="networkFee")
    ] = None
    base_fee: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="baseFee"),
        pydantic.Field(alias="baseFee", description="(optional) Base Fee according to EIP-1559 (ETH assets)"),
    ] = None
    """
    (optional) Base Fee according to EIP-1559 (ETH assets)
    """

    priority_fee: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="priorityFee"),
        pydantic.Field(alias="priorityFee", description="(optional) Priority Fee according to EIP-1559 (ETH assets)"),
    ] = None
    """
    (optional) Priority Fee according to EIP-1559 (ETH assets)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
