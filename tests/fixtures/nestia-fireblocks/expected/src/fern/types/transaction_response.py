

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aml_screening_result import AmlScreeningResult
from .amount_info import AmountInfo
from .authorization_info import AuthorizationInfo
from .block_info import BlockInfo
from .destination_transfer_peer_path_response import DestinationTransferPeerPathResponse
from .extra_parameters import ExtraParameters
from .fee_info import FeeInfo
from .get_transaction_operation import GetTransactionOperation
from .network_record import NetworkRecord
from .reward_info import RewardInfo
from .signed_message import SignedMessage
from .source_transfer_peer_path_response import SourceTransferPeerPathResponse
from .system_message_info import SystemMessageInfo
from .transaction_response_address_type import TransactionResponseAddressType
from .transaction_response_contract_call_decoded_data import TransactionResponseContractCallDecodedData
from .transaction_response_destination import TransactionResponseDestination


class TransactionResponse(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the transaction.
    """

    external_tx_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalTxId"),
        pydantic.Field(
            alias="externalTxId",
            description="Unique transaction ID provided by the user. Fireblocks highly recommends setting an `externalTxId` for every transaction created, to avoid submitting the same transaction twice.",
        ),
    ] = None
    """
    Unique transaction ID provided by the user. Fireblocks highly recommends setting an `externalTxId` for every transaction created, to avoid submitting the same transaction twice.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The primary status of the transaction. For details, see [Primary transaction statuses](https://developers.fireblocks.com/reference/primary-transaction-statuses).
    """

    sub_status: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subStatus"),
        pydantic.Field(
            alias="subStatus",
            description="See [Transaction substatuses](https://developers.fireblocks.com/reference/transaction-substatuses) for the list of transaction sub statuses.",
        ),
    ] = None
    """
    See [Transaction substatuses](https://developers.fireblocks.com/reference/transaction-substatuses) for the list of transaction sub statuses.
    """

    tx_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="txHash"),
        pydantic.Field(
            alias="txHash",
            description="The hash of the transaction on the blockchain.\n * This parameter exists if at least one of the following conditions is met:\n\n     1. The transaction’s source type is `UNKNOWN`, `WHITELISTED_ADDRESS`, `NETWORK_CONNECTION`, `ONE_TIME_ADDRESS`, `FIAT_ACCOUNT` or `GAS_STATION`.\n\n     2. The transaction’s source type is `VAULT` and the status is either: `CONFIRMING`, `COMPLETED`, or was in any of these statuses prior to changing to `FAILED` or `REJECTED`. In some instances, transactions in status `BROADCASTING` will include the txHash as well.\n\n     3. The transaction’s source type is `EXCHANGE_ACCOUNT` and the transaction’s destination type is `VAULT`, and the status is either: `CONFIRMING`, `COMPLETED`, or was in any of these status prior to changing to `FAILED`.\n  \n\n* In addition, the following conditions must be met:\n\n    1. The asset is a crypto asset (not fiat).\n\n    2. The transaction operation is not RAW or `TYPED_MESSAGE`.",
        ),
    ] = None
    """
    The hash of the transaction on the blockchain.
     * This parameter exists if at least one of the following conditions is met:
    
         1. The transaction’s source type is `UNKNOWN`, `WHITELISTED_ADDRESS`, `NETWORK_CONNECTION`, `ONE_TIME_ADDRESS`, `FIAT_ACCOUNT` or `GAS_STATION`.
    
         2. The transaction’s source type is `VAULT` and the status is either: `CONFIRMING`, `COMPLETED`, or was in any of these statuses prior to changing to `FAILED` or `REJECTED`. In some instances, transactions in status `BROADCASTING` will include the txHash as well.
    
         3. The transaction’s source type is `EXCHANGE_ACCOUNT` and the transaction’s destination type is `VAULT`, and the status is either: `CONFIRMING`, `COMPLETED`, or was in any of these status prior to changing to `FAILED`.
      
    
    * In addition, the following conditions must be met:
    
        1. The asset is a crypto asset (not fiat).
    
        2. The transaction operation is not RAW or `TYPED_MESSAGE`.
    """

    operation: typing.Optional[GetTransactionOperation] = None
    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom note, not sent to the blockchain, that describes the transaction at your Fireblocks workspace.
    """

    asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assetId"),
        pydantic.Field(
            alias="assetId",
            description="The ID of the asset to transfer, for `TRANSFER`, `MINT`, `BURN`, `ENABLE_ASSET`,`STAKE` ,`UNSTAKE` or `WITHDRAW` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)",
        ),
    ] = None
    """
    The ID of the asset to transfer, for `TRANSFER`, `MINT`, `BURN`, `ENABLE_ASSET`,`STAKE` ,`UNSTAKE` or `WITHDRAW` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)
    """

    source: typing.Optional[SourceTransferPeerPathResponse] = None
    source_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceAddress"),
        pydantic.Field(
            alias="sourceAddress",
            description="For account based assets only, the source address of the transaction.\n**Note:** If the status is `CONFIRMING`, `COMPLETED`, or has been `CONFIRMING`; then moved forward to `FAILED` or `REJECTED`, then this parameter will contain the source address. In any other case, this parameter will be empty.",
        ),
    ] = None
    """
    For account based assets only, the source address of the transaction.
    **Note:** If the status is `CONFIRMING`, `COMPLETED`, or has been `CONFIRMING`; then moved forward to `FAILED` or `REJECTED`, then this parameter will contain the source address. In any other case, this parameter will be empty.
    """

    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source address tag for XRP, used as memo for EOS/XLM, or Bank Transfer Description for the fiat provider BLINC (by BCB Group).
    """

    destination: typing.Optional[DestinationTransferPeerPathResponse] = None
    destinations: typing.Optional[typing.List[TransactionResponseDestination]] = pydantic.Field(default=None)
    """
    The transaction’s destinations.
    **Note:** In case the transaction is sent to a single destination, the `destination` parameter is used instead of this.
    """

    destination_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="destinationAddress"),
        pydantic.Field(
            alias="destinationAddress",
            description="Address where the asset were transferred.\nNotes:\n  - For [Multi destination transactions](https://support.fireblocks.io/hc/en-us/articles/360018447980-Multi-destination-transactions), this parameter will be empty. In this case, you should refer to the destinations field.\n  - If the status is `CONFIRMING`, `COMPLETED`, or has been `CONFIRMING`; then moved forward to `FAILED` or `REJECTED`, then this parameter will contain the destination address. In any other case, this parameter will be empty.",
        ),
    ] = None
    """
    Address where the asset were transferred.
    Notes:
      - For [Multi destination transactions](https://support.fireblocks.io/hc/en-us/articles/360018447980-Multi-destination-transactions), this parameter will be empty. In this case, you should refer to the destinations field.
      - If the status is `CONFIRMING`, `COMPLETED`, or has been `CONFIRMING`; then moved forward to `FAILED` or `REJECTED`, then this parameter will contain the destination address. In any other case, this parameter will be empty.
    """

    destination_address_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="destinationAddressDescription"),
        pydantic.Field(alias="destinationAddressDescription", description="Description of the address."),
    ] = None
    """
    Description of the address.
    """

    destination_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="destinationTag"),
        pydantic.Field(
            alias="destinationTag",
            description="Destination address tag for XRP, used as memo for EOS/XLM, or Bank Transfer Description for the fiat provider BLINC (by BCB Group).",
        ),
    ] = None
    """
    Destination address tag for XRP, used as memo for EOS/XLM, or Bank Transfer Description for the fiat provider BLINC (by BCB Group).
    """

    contract_call_decoded_data: typing_extensions.Annotated[
        typing.Optional[TransactionResponseContractCallDecodedData],
        FieldMetadata(alias="contractCallDecodedData"),
        pydantic.Field(
            alias="contractCallDecodedData",
            description="Decoded data for `CONTRACT_CALL` operations. The Fireblocks [development libraries](https://developers.fireblocks.com/docs/ethereum-development#convenience-libraries) are recommended for setting this parameter's value.",
        ),
    ] = None
    """
    Decoded data for `CONTRACT_CALL` operations. The Fireblocks [development libraries](https://developers.fireblocks.com/docs/ethereum-development#convenience-libraries) are recommended for setting this parameter's value.
    """

    amount_info: typing_extensions.Annotated[
        typing.Optional[AmountInfo], FieldMetadata(alias="amountInfo"), pydantic.Field(alias="amountInfo")
    ] = None
    treat_as_gross_amount: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="treatAsGrossAmount"),
        pydantic.Field(
            alias="treatAsGrossAmount",
            description="For transactions initiated via this Fireblocks workspace, when set to `true`, the fee is deducted from the requested amount.\n\n**Note**: This parameter can only be considered if a transaction's asset is a base asset, such as ETH or MATIC. If the asset can't be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.",
        ),
    ] = None
    """
    For transactions initiated via this Fireblocks workspace, when set to `true`, the fee is deducted from the requested amount.
    
    **Note**: This parameter can only be considered if a transaction's asset is a base asset, such as ETH or MATIC. If the asset can't be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.
    """

    fee_info: typing_extensions.Annotated[
        typing.Optional[FeeInfo], FieldMetadata(alias="feeInfo"), pydantic.Field(alias="feeInfo")
    ] = None
    fee_currency: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="feeCurrency"),
        pydantic.Field(
            alias="feeCurrency",
            description="The asset which was withdrawn to pay the transaction fee, for example ETH for EVM-based blockchains, BTC for Tether Omni.",
        ),
    ] = None
    """
    The asset which was withdrawn to pay the transaction fee, for example ETH for EVM-based blockchains, BTC for Tether Omni.
    """

    network_records: typing_extensions.Annotated[
        typing.Optional[typing.List[NetworkRecord]],
        FieldMetadata(alias="networkRecords"),
        pydantic.Field(
            alias="networkRecords",
            description="In case a single transaction resulted with multiple transfers, for example a result of a contract call, then this parameter specifies each transfer that took place on the blockchain. In case of a single transfer transaction, this parameter is empty.",
        ),
    ] = None
    """
    In case a single transaction resulted with multiple transfers, for example a result of a contract call, then this parameter specifies each transfer that took place on the blockchain. In case of a single transfer transaction, this parameter is empty.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The transaction’s creation date and time, in unix timestamp."),
    ] = None
    """
    The transaction’s creation date and time, in unix timestamp.
    """

    last_updated: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lastUpdated"),
        pydantic.Field(
            alias="lastUpdated", description="The transaction’s last update date and time, in unix timestamp."
        ),
    ] = None
    """
    The transaction’s last update date and time, in unix timestamp.
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="User ID of the initiator of the transaction."),
    ] = None
    """
    User ID of the initiator of the transaction.
    """

    signed_by: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="signedBy"),
        pydantic.Field(alias="signedBy", description="User ID’s of the signers of the transaction."),
    ] = None
    """
    User ID’s of the signers of the transaction.
    """

    rejected_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rejectedBy"),
        pydantic.Field(
            alias="rejectedBy",
            description="User ID of the user that rejected the transaction (in case it was rejected).",
        ),
    ] = None
    """
    User ID of the user that rejected the transaction (in case it was rejected).
    """

    authorization_info: typing_extensions.Annotated[
        typing.Optional[AuthorizationInfo],
        FieldMetadata(alias="authorizationInfo"),
        pydantic.Field(alias="authorizationInfo"),
    ] = None
    exchange_tx_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="exchangeTxId"),
        pydantic.Field(
            alias="exchangeTxId",
            description="If the transaction originated from an exchange, this is the ID of this transaction at the exchange.",
        ),
    ] = None
    """
    If the transaction originated from an exchange, this is the ID of this transaction at the exchange.
    """

    customer_ref_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customerRefId"),
        pydantic.Field(
            alias="customerRefId",
            description="The ID for AML providers to associate the owner of funds with transactions.",
        ),
    ] = None
    """
    The ID for AML providers to associate the owner of funds with transactions.
    """

    aml_screening_result: typing_extensions.Annotated[
        typing.Optional[AmlScreeningResult],
        FieldMetadata(alias="amlScreeningResult"),
        pydantic.Field(alias="amlScreeningResult"),
    ] = None
    extra_parameters: typing_extensions.Annotated[
        typing.Optional[ExtraParameters],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters"),
    ] = None
    signed_messages: typing_extensions.Annotated[
        typing.Optional[SignedMessage], FieldMetadata(alias="signedMessages"), pydantic.Field(alias="signedMessages")
    ] = None
    num_of_confirmations: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numOfConfirmations"),
        pydantic.Field(
            alias="numOfConfirmations",
            description="The number of confirmations of the transaction. The number will increase until the transaction will be considered completed according to the confirmation policy.",
        ),
    ] = None
    """
    The number of confirmations of the transaction. The number will increase until the transaction will be considered completed according to the confirmation policy.
    """

    block_info: typing_extensions.Annotated[
        typing.Optional[BlockInfo], FieldMetadata(alias="blockInfo"), pydantic.Field(alias="blockInfo")
    ] = None
    index: typing.Optional[float] = pydantic.Field(default=None)
    """
    For UTXO based assets this is the vOut, for Ethereum based, this is the index of the event of the contract call.
     **Note:** This field is not returned if a transaction uses the `destinations` object with more than one value.
    """

    reward_info: typing_extensions.Annotated[
        typing.Optional[RewardInfo], FieldMetadata(alias="rewardInfo"), pydantic.Field(alias="rewardInfo")
    ] = None
    system_messages: typing_extensions.Annotated[
        typing.Optional[SystemMessageInfo],
        FieldMetadata(alias="systemMessages"),
        pydantic.Field(alias="systemMessages"),
    ] = None
    address_type: typing_extensions.Annotated[
        typing.Optional[TransactionResponseAddressType],
        FieldMetadata(alias="addressType"),
        pydantic.Field(alias="addressType"),
    ] = None
    requested_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="requestedAmount"),
        pydantic.Field(
            alias="requestedAmount",
            description="The amount requested by the user. Deprecated - please use the `amountInfo` field for accuracy.",
        ),
    ] = None
    """
    The amount requested by the user. Deprecated - please use the `amountInfo` field for accuracy.
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    If the transfer is a withdrawal from an exchange, the actual amount that was requested to be transferred. Otherwise, the requested amount. Deprecated - please use the `amountInfo` field for accuracy.
    """

    net_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="netAmount"),
        pydantic.Field(
            alias="netAmount",
            description="The net amount of the transaction, after fee deduction. Deprecated - please use the `amountInfo` field for accuracy.",
        ),
    ] = None
    """
    The net amount of the transaction, after fee deduction. Deprecated - please use the `amountInfo` field for accuracy.
    """

    amount_usd: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="amountUSD"),
        pydantic.Field(
            alias="amountUSD",
            description="The USD value of the requested amount. Deprecated - please use the `amountInfo` field for accuracy.",
        ),
    ] = None
    """
    The USD value of the requested amount. Deprecated - please use the `amountInfo` field for accuracy.
    """

    service_fee: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="serviceFee"),
        pydantic.Field(
            alias="serviceFee",
            description="The total fee deducted by the exchange from the actual requested amount (`serviceFee` = `amount` - `netAmount`). Deprecated - please use the `feeInfo` field for accuracy.",
        ),
    ] = None
    """
    The total fee deducted by the exchange from the actual requested amount (`serviceFee` = `amount` - `netAmount`). Deprecated - please use the `feeInfo` field for accuracy.
    """

    fee: typing.Optional[float] = pydantic.Field(default=None)
    """
    Deprecated - please use the `feeInfo` field for accuracy.
    """

    network_fee: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="networkFee"),
        pydantic.Field(
            alias="networkFee",
            description="The fee paid to the network. Deprecated - please use the `feeInfo` field for accuracy.",
        ),
    ] = None
    """
    The fee paid to the network. Deprecated - please use the `feeInfo` field for accuracy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
