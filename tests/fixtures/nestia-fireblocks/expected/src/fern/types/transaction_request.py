

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .destination_transfer_peer_path import DestinationTransferPeerPath
from .extra_parameters import ExtraParameters
from .transaction_operation import TransactionOperation
from .transaction_request_amount import TransactionRequestAmount
from .transaction_request_cpu_staking import TransactionRequestCpuStaking
from .transaction_request_destination import TransactionRequestDestination
from .transaction_request_fee import TransactionRequestFee
from .transaction_request_fee_level import TransactionRequestFeeLevel
from .transaction_request_gas_limit import TransactionRequestGasLimit
from .transaction_request_gas_price import TransactionRequestGasPrice
from .transaction_request_network_fee import TransactionRequestNetworkFee
from .transaction_request_network_staking import TransactionRequestNetworkStaking
from .transaction_request_priority_fee import TransactionRequestPriorityFee
from .transfer_peer_path import TransferPeerPath


class TransactionRequest(UniversalBaseModel):
    operation: typing.Optional[TransactionOperation] = None
    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom note, not sent to the blockchain, to describe the transaction at your Fireblocks workspace.
    """

    external_tx_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalTxId"),
        pydantic.Field(
            alias="externalTxId",
            description="An optional but highly recommended parameter. Fireblocks will reject future transactions with same ID. \n \nYou should set this to a unique ID representing the transaction, to avoid submitting the same transaction twice. This helps with cases where submitting the transaction responds with an error code due to Internet interruptions, but the transaction was actually sent and processed. To validate whether a transaction has been processed, [Find a specific transaction by external transaction ID](https://developers.fireblocks.com/reference/get_transactions-external-tx-id-externaltxid).\n \nThere is no specific format required for this parameter.",
        ),
    ] = None
    """
    An optional but highly recommended parameter. Fireblocks will reject future transactions with same ID. 
     
    You should set this to a unique ID representing the transaction, to avoid submitting the same transaction twice. This helps with cases where submitting the transaction responds with an error code due to Internet interruptions, but the transaction was actually sent and processed. To validate whether a transaction has been processed, [Find a specific transaction by external transaction ID](https://developers.fireblocks.com/reference/get_transactions-external-tx-id-externaltxid).
     
    There is no specific format required for this parameter.
    """

    asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assetId"),
        pydantic.Field(
            alias="assetId",
            description="The ID of the asset to transfer, for `TRANSFER`, `MINT` or `BURN` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)",
        ),
    ] = None
    """
    The ID of the asset to transfer, for `TRANSFER`, `MINT` or `BURN` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)
    """

    source: typing.Optional[TransferPeerPath] = None
    destination: typing.Optional[DestinationTransferPeerPath] = None
    destinations: typing.Optional[typing.List[TransactionRequestDestination]] = pydantic.Field(default=None)
    """
    For UTXO based blockchains, you can send a single transaction to multiple destinations.
    """

    amount: typing.Optional[TransactionRequestAmount] = pydantic.Field(default=None)
    """
    For `TRANSFER` operations, the requested amount to transfer, in the asset’s unit. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.
    """

    treat_as_gross_amount: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="treatAsGrossAmount"),
        pydantic.Field(
            alias="treatAsGrossAmount",
            description='"When set to `true`, the fee will be deducted from the requested amount."\n\n**Note**: This parameter can only be considered if a transaction’s asset is a base asset, such as ETH or MATIC. If the asset can’t be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.',
        ),
    ] = None
    """
    "When set to `true`, the fee will be deducted from the requested amount."
    
    **Note**: This parameter can only be considered if a transaction’s asset is a base asset, such as ETH or MATIC. If the asset can’t be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.
    """

    force_sweep: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="forceSweep"),
        pydantic.Field(
            alias="forceSweep",
            description="For Polkadot, Kusama and Westend transactions only. When set to true, Fireblocks will empty the asset wallet.\n\n   **Note:** If set to true when the source account is exactly 1 DOT, the transaction will fail. Any amount more or less than 1 DOT succeeds. This is a Polkadot blockchain limitation.",
        ),
    ] = None
    """
    For Polkadot, Kusama and Westend transactions only. When set to true, Fireblocks will empty the asset wallet.
    
       **Note:** If set to true when the source account is exactly 1 DOT, the transaction will fail. Any amount more or less than 1 DOT succeeds. This is a Polkadot blockchain limitation.
    """

    fee_level: typing_extensions.Annotated[
        typing.Optional[TransactionRequestFeeLevel],
        FieldMetadata(alias="feeLevel"),
        pydantic.Field(
            alias="feeLevel",
            description="For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.",
        ),
    ] = None
    """
    For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.
    """

    fee: typing.Optional[TransactionRequestFee] = pydantic.Field(default=None)
    """
    For UTXO-based blockchains, the fee per bytes in the asset’s smallest unit (Satoshi, Latoshi, etc.).  For Ripple, the fee for the transaction. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.
    """

    priority_fee: typing_extensions.Annotated[
        typing.Optional[TransactionRequestPriorityFee],
        FieldMetadata(alias="priorityFee"),
        pydantic.Field(
            alias="priorityFee",
            description="For Ethereum-based blockchains only, the fee for EIP-1559 transaction pricing mechanism. Value is in Gwei.  Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.",
        ),
    ] = None
    """
    For Ethereum-based blockchains only, the fee for EIP-1559 transaction pricing mechanism. Value is in Gwei.  Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.
    """

    fail_on_low_fee: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="failOnLowFee"),
        pydantic.Field(
            alias="failOnLowFee",
            description="When set to `true`, in case the current `MEDIUM` fee level is higher than the one specified in the transaction, the transaction will fail to avoid getting stuck with no confirmations.",
        ),
    ] = None
    """
    When set to `true`, in case the current `MEDIUM` fee level is higher than the one specified in the transaction, the transaction will fail to avoid getting stuck with no confirmations.
    """

    max_fee: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxFee"),
        pydantic.Field(
            alias="maxFee",
            description="The maximum fee (gas price or fee per byte) that should be payed for the transaction.  In case the current value of the requested `feeLevel` is higher than this requested maximum fee.  Represented by a numeric string for accurate precision.",
        ),
    ] = None
    """
    The maximum fee (gas price or fee per byte) that should be payed for the transaction.  In case the current value of the requested `feeLevel` is higher than this requested maximum fee.  Represented by a numeric string for accurate precision.
    """

    gas_limit: typing_extensions.Annotated[
        typing.Optional[TransactionRequestGasLimit],
        FieldMetadata(alias="gasLimit"),
        pydantic.Field(
            alias="gasLimit",
            description="For EVM-based blockchains only. Units of gas required to process the transaction. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.",
        ),
    ] = None
    """
    For EVM-based blockchains only. Units of gas required to process the transaction. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.
    """

    gas_price: typing_extensions.Annotated[
        typing.Optional[TransactionRequestGasPrice],
        FieldMetadata(alias="gasPrice"),
        pydantic.Field(
            alias="gasPrice",
            description="For non-EIP-1559, EVM-based transactions. Price per gas unit (in Ethereum this is specified in Gwei).  Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision.  Although a number input exists, it is deprecated.",
        ),
    ] = None
    """
    For non-EIP-1559, EVM-based transactions. Price per gas unit (in Ethereum this is specified in Gwei).  Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision.  Although a number input exists, it is deprecated.
    """

    network_fee: typing_extensions.Annotated[
        typing.Optional[TransactionRequestNetworkFee],
        FieldMetadata(alias="networkFee"),
        pydantic.Field(
            alias="networkFee",
            description="For EVM-based blockchains only. The total transaction fee in the blockchain’s largest unit. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated. - The transaction blockchain fee.\n- For Ethereum, you can't pass gasPrice, gasLimit and networkFee all together.\n- A numeric value representation is required.",
        ),
    ] = None
    """
    For EVM-based blockchains only. The total transaction fee in the blockchain’s largest unit. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated. - The transaction blockchain fee.
    - For Ethereum, you can't pass gasPrice, gasLimit and networkFee all together.
    - A numeric value representation is required.
    """

    replace_tx_by_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="replaceTxByHash"),
        pydantic.Field(
            alias="replaceTxByHash",
            description="For EVM-based blockchains only. In case a transaction is stuck, specify the hash of the stuck transaction to replace it by this transaction with a higher fee, or to replace it with this transaction with a zero fee and drop it from the blockchain.",
        ),
    ] = None
    """
    For EVM-based blockchains only. In case a transaction is stuck, specify the hash of the stuck transaction to replace it by this transaction with a higher fee, or to replace it with this transaction with a zero fee and drop it from the blockchain.
    """

    extra_parameters: typing_extensions.Annotated[
        typing.Optional[ExtraParameters],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters"),
    ] = None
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

    auto_staking: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoStaking"),
        pydantic.Field(alias="autoStaking", description="This feature is no longer supported."),
    ] = None
    """
    This feature is no longer supported.
    """

    network_staking: typing_extensions.Annotated[
        typing.Optional[TransactionRequestNetworkStaking],
        FieldMetadata(alias="networkStaking"),
        pydantic.Field(alias="networkStaking", description="This feature is no longer supported."),
    ] = None
    """
    This feature is no longer supported.
    """

    cpu_staking: typing_extensions.Annotated[
        typing.Optional[TransactionRequestCpuStaking],
        FieldMetadata(alias="cpuStaking"),
        pydantic.Field(alias="cpuStaking", description="This feature is no longer supported."),
    ] = None
    """
    This feature is no longer supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
