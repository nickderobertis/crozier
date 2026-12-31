

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .eth_txn_response_signature import EthTxnResponseSignature


class EthTxnResponse(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_type"),
        pydantic.Field(alias="_type", description="Type of the transaction receipt"),
    ] = None
    """
    Type of the transaction receipt
    """

    access_list: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]],
        FieldMetadata(alias="accessList"),
        pydantic.Field(alias="accessList", description="List of access lists"),
    ] = None
    """
    List of access lists
    """

    block_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="blockNumber"),
        pydantic.Field(alias="blockNumber", description="The block number"),
    ] = None
    """
    The block number
    """

    block_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="blockHash"),
        pydantic.Field(alias="blockHash", description="The block hash"),
    ] = None
    """
    The block hash
    """

    chain_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chainId"),
        pydantic.Field(alias="chainId", description="The chain ID"),
    ] = None
    """
    The chain ID
    """

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    The transaction data
    """

    from_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="from"),
        pydantic.Field(alias="from", description="The sender address"),
    ] = None
    """
    The sender address
    """

    gas_limit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gasLimit"),
        pydantic.Field(alias="gasLimit", description="The gas limit"),
    ] = None
    """
    The gas limit
    """

    gas_price: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gasPrice"),
        pydantic.Field(alias="gasPrice", description="The gas price"),
    ] = None
    """
    The gas price
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    The transaction hash
    """

    max_fee_per_gas: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxFeePerGas"),
        pydantic.Field(alias="maxFeePerGas", description="The maximum fee per gas"),
    ] = None
    """
    The maximum fee per gas
    """

    max_priority_fee_per_gas: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxPriorityFeePerGas"),
        pydantic.Field(alias="maxPriorityFeePerGas", description="The maximum priority fee per gas"),
    ] = None
    """
    The maximum priority fee per gas
    """

    nonce: typing.Optional[int] = pydantic.Field(default=None)
    """
    The nonce
    """

    signature: typing.Optional[EthTxnResponseSignature] = pydantic.Field(default=None)
    """
    The transaction signature
    """

    to: typing.Optional[str] = pydantic.Field(default=None)
    """
    The recipient address
    """

    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    The transaction type
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The transaction value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
