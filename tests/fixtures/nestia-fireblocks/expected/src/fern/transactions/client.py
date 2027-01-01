

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cancel_transaction_response import CancelTransactionResponse
from ..types.create_transaction_response import CreateTransactionResponse
from ..types.destination_transfer_peer_path import DestinationTransferPeerPath
from ..types.drop_transaction_response import DropTransactionResponse
from ..types.estimated_transaction_fee_response import EstimatedTransactionFeeResponse
from ..types.extra_parameters import ExtraParameters
from ..types.freeze_transaction_response import FreezeTransactionResponse
from ..types.set_confirmations_threshold_response import SetConfirmationsThresholdResponse
from ..types.transaction_operation import TransactionOperation
from ..types.transaction_request_amount import TransactionRequestAmount
from ..types.transaction_request_cpu_staking import TransactionRequestCpuStaking
from ..types.transaction_request_destination import TransactionRequestDestination
from ..types.transaction_request_fee import TransactionRequestFee
from ..types.transaction_request_fee_level import TransactionRequestFeeLevel
from ..types.transaction_request_gas_limit import TransactionRequestGasLimit
from ..types.transaction_request_gas_price import TransactionRequestGasPrice
from ..types.transaction_request_network_fee import TransactionRequestNetworkFee
from ..types.transaction_request_network_staking import TransactionRequestNetworkStaking
from ..types.transaction_request_priority_fee import TransactionRequestPriorityFee
from ..types.transaction_response import TransactionResponse
from ..types.transfer_peer_path import TransferPeerPath
from ..types.unfreeze_transaction_response import UnfreezeTransactionResponse
from .raw_client import AsyncRawTransactionsClient, RawTransactionsClient
from .types.get_transactions_request_dest_type import GetTransactionsRequestDestType
from .types.get_transactions_request_order_by import GetTransactionsRequestOrderBy
from .types.get_transactions_request_sort import GetTransactionsRequestSort
from .types.get_transactions_request_source_type import GetTransactionsRequestSourceType


OMIT = typing.cast(typing.Any, ...)


class TransactionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTransactionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTransactionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTransactionsClient
        """
        return self._raw_client

    def list_transaction_history(
        self,
        *,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        order_by: typing.Optional[GetTransactionsRequestOrderBy] = None,
        sort: typing.Optional[GetTransactionsRequestSort] = None,
        limit: typing.Optional[int] = None,
        source_type: typing.Optional[GetTransactionsRequestSourceType] = None,
        source_id: typing.Optional[str] = None,
        dest_type: typing.Optional[GetTransactionsRequestDestType] = None,
        dest_id: typing.Optional[str] = None,
        assets: typing.Optional[str] = None,
        tx_hash: typing.Optional[str] = None,
        source_wallet_id: typing.Optional[str] = None,
        dest_wallet_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TransactionResponse]:
        """
        Lists the transaction history for your workspace.

        Parameters
        ----------
        before : typing.Optional[str]
            Unix timestamp in milliseconds. Returns only transactions created before the specified date

        after : typing.Optional[str]
            Unix timestamp in milliseconds. Returns only transactions created after the specified date

        status : typing.Optional[str]
            You can filter by one of the statuses.

        order_by : typing.Optional[GetTransactionsRequestOrderBy]
            The field to order the results by

            **Note**: Ordering by a field that is not createdAt may result with transactions that receive updates as you request the next or previous pages of results, resulting with missing those transactions.

        sort : typing.Optional[GetTransactionsRequestSort]
            The direction to order the results by

        limit : typing.Optional[int]
            Limits the number of results. If not provided, a limit of 200 will be used. The maximum allowed limit is 500

        source_type : typing.Optional[GetTransactionsRequestSourceType]
            The source type of the transaction

        source_id : typing.Optional[str]
            The source ID of the transaction

        dest_type : typing.Optional[GetTransactionsRequestDestType]
            The destination type of the transaction

        dest_id : typing.Optional[str]
            The destination ID of the transaction

        assets : typing.Optional[str]
            A list of assets to filter by, seperated by commas

        tx_hash : typing.Optional[str]
            Returns only results with a specified txHash

        source_wallet_id : typing.Optional[str]
            Returns only results where the source is a specific end user wallet

        dest_wallet_id : typing.Optional[str]
            Returns only results where the destination is a specific end user wallet

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TransactionResponse]
            A list of transactions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.list_transaction_history()
        """
        _response = self._raw_client.list_transaction_history(
            before=before,
            after=after,
            status=status,
            order_by=order_by,
            sort=sort,
            limit=limit,
            source_type=source_type,
            source_id=source_id,
            dest_type=dest_type,
            dest_id=dest_id,
            assets=assets,
            tx_hash=tx_hash,
            source_wallet_id=source_wallet_id,
            dest_wallet_id=dest_wallet_id,
            request_options=request_options,
        )
        return _response.data

    def create_a_new_transaction(
        self,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        operation: typing.Optional[TransactionOperation] = OMIT,
        note: typing.Optional[str] = OMIT,
        external_tx_id: typing.Optional[str] = OMIT,
        asset_id: typing.Optional[str] = OMIT,
        source: typing.Optional[TransferPeerPath] = OMIT,
        destination: typing.Optional[DestinationTransferPeerPath] = OMIT,
        destinations: typing.Optional[typing.Sequence[TransactionRequestDestination]] = OMIT,
        amount: typing.Optional[TransactionRequestAmount] = OMIT,
        treat_as_gross_amount: typing.Optional[bool] = OMIT,
        force_sweep: typing.Optional[bool] = OMIT,
        fee_level: typing.Optional[TransactionRequestFeeLevel] = OMIT,
        fee: typing.Optional[TransactionRequestFee] = OMIT,
        priority_fee: typing.Optional[TransactionRequestPriorityFee] = OMIT,
        fail_on_low_fee: typing.Optional[bool] = OMIT,
        max_fee: typing.Optional[str] = OMIT,
        gas_limit: typing.Optional[TransactionRequestGasLimit] = OMIT,
        gas_price: typing.Optional[TransactionRequestGasPrice] = OMIT,
        network_fee: typing.Optional[TransactionRequestNetworkFee] = OMIT,
        replace_tx_by_hash: typing.Optional[str] = OMIT,
        extra_parameters: typing.Optional[ExtraParameters] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_staking: typing.Optional[bool] = OMIT,
        network_staking: typing.Optional[TransactionRequestNetworkStaking] = OMIT,
        cpu_staking: typing.Optional[TransactionRequestCpuStaking] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTransactionResponse:
        """
        Creates a new transaction.

        Parameters
        ----------
        end_user_wallet_id : typing.Optional[typing.Any]

        operation : typing.Optional[TransactionOperation]

        note : typing.Optional[str]
            Custom note, not sent to the blockchain, to describe the transaction at your Fireblocks workspace.

        external_tx_id : typing.Optional[str]
            An optional but highly recommended parameter. Fireblocks will reject future transactions with same ID.

            You should set this to a unique ID representing the transaction, to avoid submitting the same transaction twice. This helps with cases where submitting the transaction responds with an error code due to Internet interruptions, but the transaction was actually sent and processed. To validate whether a transaction has been processed, [Find a specific transaction by external transaction ID](https://developers.fireblocks.com/reference/get_transactions-external-tx-id-externaltxid).

            There is no specific format required for this parameter.

        asset_id : typing.Optional[str]
            The ID of the asset to transfer, for `TRANSFER`, `MINT` or `BURN` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)

        source : typing.Optional[TransferPeerPath]

        destination : typing.Optional[DestinationTransferPeerPath]

        destinations : typing.Optional[typing.Sequence[TransactionRequestDestination]]
            For UTXO based blockchains, you can send a single transaction to multiple destinations.

        amount : typing.Optional[TransactionRequestAmount]
            For `TRANSFER` operations, the requested amount to transfer, in the asset’s unit. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        treat_as_gross_amount : typing.Optional[bool]
            "When set to `true`, the fee will be deducted from the requested amount."

            **Note**: This parameter can only be considered if a transaction’s asset is a base asset, such as ETH or MATIC. If the asset can’t be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.

        force_sweep : typing.Optional[bool]
            For Polkadot, Kusama and Westend transactions only. When set to true, Fireblocks will empty the asset wallet.

               **Note:** If set to true when the source account is exactly 1 DOT, the transaction will fail. Any amount more or less than 1 DOT succeeds. This is a Polkadot blockchain limitation.

        fee_level : typing.Optional[TransactionRequestFeeLevel]
            For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.

        fee : typing.Optional[TransactionRequestFee]
            For UTXO-based blockchains, the fee per bytes in the asset’s smallest unit (Satoshi, Latoshi, etc.).  For Ripple, the fee for the transaction. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        priority_fee : typing.Optional[TransactionRequestPriorityFee]
            For Ethereum-based blockchains only, the fee for EIP-1559 transaction pricing mechanism. Value is in Gwei.  Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        fail_on_low_fee : typing.Optional[bool]
            When set to `true`, in case the current `MEDIUM` fee level is higher than the one specified in the transaction, the transaction will fail to avoid getting stuck with no confirmations.

        max_fee : typing.Optional[str]
            The maximum fee (gas price or fee per byte) that should be payed for the transaction.  In case the current value of the requested `feeLevel` is higher than this requested maximum fee.  Represented by a numeric string for accurate precision.

        gas_limit : typing.Optional[TransactionRequestGasLimit]
            For EVM-based blockchains only. Units of gas required to process the transaction. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        gas_price : typing.Optional[TransactionRequestGasPrice]
            For non-EIP-1559, EVM-based transactions. Price per gas unit (in Ethereum this is specified in Gwei).  Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision.  Although a number input exists, it is deprecated.

        network_fee : typing.Optional[TransactionRequestNetworkFee]
            For EVM-based blockchains only. The total transaction fee in the blockchain’s largest unit. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated. - The transaction blockchain fee.
            - For Ethereum, you can't pass gasPrice, gasLimit and networkFee all together.
            - A numeric value representation is required.

        replace_tx_by_hash : typing.Optional[str]
            For EVM-based blockchains only. In case a transaction is stuck, specify the hash of the stuck transaction to replace it by this transaction with a higher fee, or to replace it with this transaction with a zero fee and drop it from the blockchain.

        extra_parameters : typing.Optional[ExtraParameters]

        customer_ref_id : typing.Optional[str]
            The ID for AML providers to associate the owner of funds with transactions.

        auto_staking : typing.Optional[bool]
            This feature is no longer supported.

        network_staking : typing.Optional[TransactionRequestNetworkStaking]
            This feature is no longer supported.

        cpu_staking : typing.Optional[TransactionRequestCpuStaking]
            This feature is no longer supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTransactionResponse
            A transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.create_a_new_transaction()
        """
        _response = self._raw_client.create_a_new_transaction(
            end_user_wallet_id=end_user_wallet_id,
            operation=operation,
            note=note,
            external_tx_id=external_tx_id,
            asset_id=asset_id,
            source=source,
            destination=destination,
            destinations=destinations,
            amount=amount,
            treat_as_gross_amount=treat_as_gross_amount,
            force_sweep=force_sweep,
            fee_level=fee_level,
            fee=fee,
            priority_fee=priority_fee,
            fail_on_low_fee=fail_on_low_fee,
            max_fee=max_fee,
            gas_limit=gas_limit,
            gas_price=gas_price,
            network_fee=network_fee,
            replace_tx_by_hash=replace_tx_by_hash,
            extra_parameters=extra_parameters,
            customer_ref_id=customer_ref_id,
            auto_staking=auto_staking,
            network_staking=network_staking,
            cpu_staking=cpu_staking,
            request_options=request_options,
        )
        return _response.data

    def estimate_transaction_fee(
        self,
        *,
        operation: typing.Optional[TransactionOperation] = OMIT,
        note: typing.Optional[str] = OMIT,
        external_tx_id: typing.Optional[str] = OMIT,
        asset_id: typing.Optional[str] = OMIT,
        source: typing.Optional[TransferPeerPath] = OMIT,
        destination: typing.Optional[DestinationTransferPeerPath] = OMIT,
        destinations: typing.Optional[typing.Sequence[TransactionRequestDestination]] = OMIT,
        amount: typing.Optional[TransactionRequestAmount] = OMIT,
        treat_as_gross_amount: typing.Optional[bool] = OMIT,
        force_sweep: typing.Optional[bool] = OMIT,
        fee_level: typing.Optional[TransactionRequestFeeLevel] = OMIT,
        fee: typing.Optional[TransactionRequestFee] = OMIT,
        priority_fee: typing.Optional[TransactionRequestPriorityFee] = OMIT,
        fail_on_low_fee: typing.Optional[bool] = OMIT,
        max_fee: typing.Optional[str] = OMIT,
        gas_limit: typing.Optional[TransactionRequestGasLimit] = OMIT,
        gas_price: typing.Optional[TransactionRequestGasPrice] = OMIT,
        network_fee: typing.Optional[TransactionRequestNetworkFee] = OMIT,
        replace_tx_by_hash: typing.Optional[str] = OMIT,
        extra_parameters: typing.Optional[ExtraParameters] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_staking: typing.Optional[bool] = OMIT,
        network_staking: typing.Optional[TransactionRequestNetworkStaking] = OMIT,
        cpu_staking: typing.Optional[TransactionRequestCpuStaking] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EstimatedTransactionFeeResponse:
        """
        Estimates the transaction fee for a transaction request.
        * Note: Supports all Fireblocks assets except ZCash (ZEC).

        Parameters
        ----------
        operation : typing.Optional[TransactionOperation]

        note : typing.Optional[str]
            Custom note, not sent to the blockchain, to describe the transaction at your Fireblocks workspace.

        external_tx_id : typing.Optional[str]
            An optional but highly recommended parameter. Fireblocks will reject future transactions with same ID.

            You should set this to a unique ID representing the transaction, to avoid submitting the same transaction twice. This helps with cases where submitting the transaction responds with an error code due to Internet interruptions, but the transaction was actually sent and processed. To validate whether a transaction has been processed, [Find a specific transaction by external transaction ID](https://developers.fireblocks.com/reference/get_transactions-external-tx-id-externaltxid).

            There is no specific format required for this parameter.

        asset_id : typing.Optional[str]
            The ID of the asset to transfer, for `TRANSFER`, `MINT` or `BURN` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)

        source : typing.Optional[TransferPeerPath]

        destination : typing.Optional[DestinationTransferPeerPath]

        destinations : typing.Optional[typing.Sequence[TransactionRequestDestination]]
            For UTXO based blockchains, you can send a single transaction to multiple destinations.

        amount : typing.Optional[TransactionRequestAmount]
            For `TRANSFER` operations, the requested amount to transfer, in the asset’s unit. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        treat_as_gross_amount : typing.Optional[bool]
            "When set to `true`, the fee will be deducted from the requested amount."

            **Note**: This parameter can only be considered if a transaction’s asset is a base asset, such as ETH or MATIC. If the asset can’t be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.

        force_sweep : typing.Optional[bool]
            For Polkadot, Kusama and Westend transactions only. When set to true, Fireblocks will empty the asset wallet.

               **Note:** If set to true when the source account is exactly 1 DOT, the transaction will fail. Any amount more or less than 1 DOT succeeds. This is a Polkadot blockchain limitation.

        fee_level : typing.Optional[TransactionRequestFeeLevel]
            For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.

        fee : typing.Optional[TransactionRequestFee]
            For UTXO-based blockchains, the fee per bytes in the asset’s smallest unit (Satoshi, Latoshi, etc.).  For Ripple, the fee for the transaction. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        priority_fee : typing.Optional[TransactionRequestPriorityFee]
            For Ethereum-based blockchains only, the fee for EIP-1559 transaction pricing mechanism. Value is in Gwei.  Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        fail_on_low_fee : typing.Optional[bool]
            When set to `true`, in case the current `MEDIUM` fee level is higher than the one specified in the transaction, the transaction will fail to avoid getting stuck with no confirmations.

        max_fee : typing.Optional[str]
            The maximum fee (gas price or fee per byte) that should be payed for the transaction.  In case the current value of the requested `feeLevel` is higher than this requested maximum fee.  Represented by a numeric string for accurate precision.

        gas_limit : typing.Optional[TransactionRequestGasLimit]
            For EVM-based blockchains only. Units of gas required to process the transaction. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        gas_price : typing.Optional[TransactionRequestGasPrice]
            For non-EIP-1559, EVM-based transactions. Price per gas unit (in Ethereum this is specified in Gwei).  Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision.  Although a number input exists, it is deprecated.

        network_fee : typing.Optional[TransactionRequestNetworkFee]
            For EVM-based blockchains only. The total transaction fee in the blockchain’s largest unit. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated. - The transaction blockchain fee.
            - For Ethereum, you can't pass gasPrice, gasLimit and networkFee all together.
            - A numeric value representation is required.

        replace_tx_by_hash : typing.Optional[str]
            For EVM-based blockchains only. In case a transaction is stuck, specify the hash of the stuck transaction to replace it by this transaction with a higher fee, or to replace it with this transaction with a zero fee and drop it from the blockchain.

        extra_parameters : typing.Optional[ExtraParameters]

        customer_ref_id : typing.Optional[str]
            The ID for AML providers to associate the owner of funds with transactions.

        auto_staking : typing.Optional[bool]
            This feature is no longer supported.

        network_staking : typing.Optional[TransactionRequestNetworkStaking]
            This feature is no longer supported.

        cpu_staking : typing.Optional[TransactionRequestCpuStaking]
            This feature is no longer supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EstimatedTransactionFeeResponse
            Estimated fees response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.estimate_transaction_fee()
        """
        _response = self._raw_client.estimate_transaction_fee(
            operation=operation,
            note=note,
            external_tx_id=external_tx_id,
            asset_id=asset_id,
            source=source,
            destination=destination,
            destinations=destinations,
            amount=amount,
            treat_as_gross_amount=treat_as_gross_amount,
            force_sweep=force_sweep,
            fee_level=fee_level,
            fee=fee,
            priority_fee=priority_fee,
            fail_on_low_fee=fail_on_low_fee,
            max_fee=max_fee,
            gas_limit=gas_limit,
            gas_price=gas_price,
            network_fee=network_fee,
            replace_tx_by_hash=replace_tx_by_hash,
            extra_parameters=extra_parameters,
            customer_ref_id=customer_ref_id,
            auto_staking=auto_staking,
            network_staking=network_staking,
            cpu_staking=cpu_staking,
            request_options=request_options,
        )
        return _response.data

    def find_a_specific_transaction_by_fireblocks_transaction_id(
        self, tx_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionResponse:
        """
        Returns a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionResponse
            An Transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.find_a_specific_transaction_by_fireblocks_transaction_id(
            tx_id="00000000-0000-0000-0000-000000000000",
        )
        """
        _response = self._raw_client.find_a_specific_transaction_by_fireblocks_transaction_id(
            tx_id, request_options=request_options
        )
        return _response.data

    def find_a_specific_transaction_by_external_transaction_id(
        self, external_tx_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionResponse:
        """
        Returns transaction by external transaction ID.

        Parameters
        ----------
        external_tx_id : str
            The external ID of the transaction to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionResponse
            An Transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.find_a_specific_transaction_by_external_transaction_id(
            external_tx_id="00000000-0000-0000-0000-000000000000",
        )
        """
        _response = self._raw_client.find_a_specific_transaction_by_external_transaction_id(
            external_tx_id, request_options=request_options
        )
        return _response.data

    def set_confirmation_threshold_by_transaction_id(
        self,
        tx_id: str,
        *,
        num_of_confirmations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetConfirmationsThresholdResponse:
        """
        Overrides the required number of confirmations for transaction completion by transaction ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction

        num_of_confirmations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetConfirmationsThresholdResponse
            Set successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.set_confirmation_threshold_by_transaction_id(
            tx_id="txId",
        )
        """
        _response = self._raw_client.set_confirmation_threshold_by_transaction_id(
            tx_id, num_of_confirmations=num_of_confirmations, request_options=request_options
        )
        return _response.data

    def drop_eth_transaction_by_id(
        self,
        tx_id_path_param: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        tx_id: typing.Optional[str] = OMIT,
        fee_level: typing.Optional[str] = OMIT,
        gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DropTransactionResponse:
        """
        Drops a stuck ETH transaction and creates a replacement transaction.

        Parameters
        ----------
        tx_id_path_param : str
            The ID of the transaction

        end_user_wallet_id : typing.Optional[typing.Any]

        tx_id : typing.Optional[str]

        fee_level : typing.Optional[str]

        gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DropTransactionResponse
            Created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.drop_eth_transaction_by_id(
            tx_id_path_param="txId",
        )
        """
        _response = self._raw_client.drop_eth_transaction_by_id(
            tx_id_path_param,
            end_user_wallet_id=end_user_wallet_id,
            tx_id=tx_id,
            fee_level=fee_level,
            gas_price=gas_price,
            request_options=request_options,
        )
        return _response.data

    def cancel_a_transaction(
        self,
        tx_id: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CancelTransactionResponse:
        """
        Cancels a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to cancel

        end_user_wallet_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelTransactionResponse
            An Transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.cancel_a_transaction(
            tx_id="txId",
        )
        """
        _response = self._raw_client.cancel_a_transaction(
            tx_id, end_user_wallet_id=end_user_wallet_id, request_options=request_options
        )
        return _response.data

    def freeze_a_transaction(
        self,
        tx_id: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FreezeTransactionResponse:
        """
        Freezes a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to freeze

        end_user_wallet_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FreezeTransactionResponse
            freeze response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.freeze_a_transaction(
            tx_id="txId",
        )
        """
        _response = self._raw_client.freeze_a_transaction(
            tx_id, end_user_wallet_id=end_user_wallet_id, request_options=request_options
        )
        return _response.data

    def unfreeze_a_transaction(
        self,
        tx_id: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnfreezeTransactionResponse:
        """
        Unfreezes a transaction by ID and makes the transaction available again.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to unfreeze

        end_user_wallet_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnfreezeTransactionResponse
            Unfreeze response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.unfreeze_a_transaction(
            tx_id="txId",
        )
        """
        _response = self._raw_client.unfreeze_a_transaction(
            tx_id, end_user_wallet_id=end_user_wallet_id, request_options=request_options
        )
        return _response.data

    def set_confirmation_threshold_by_transaction_hash(
        self,
        tx_hash: str,
        *,
        num_of_confirmations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetConfirmationsThresholdResponse:
        """
        Overrides the required number of confirmations for transaction completion by transaction hash.

        Parameters
        ----------
        tx_hash : str
            The TxHash

        num_of_confirmations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetConfirmationsThresholdResponse
            A list of transactions affected by the change

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.transactions.set_confirmation_threshold_by_transaction_hash(
            tx_hash="txHash",
        )
        """
        _response = self._raw_client.set_confirmation_threshold_by_transaction_hash(
            tx_hash, num_of_confirmations=num_of_confirmations, request_options=request_options
        )
        return _response.data


class AsyncTransactionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTransactionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTransactionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTransactionsClient
        """
        return self._raw_client

    async def list_transaction_history(
        self,
        *,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        order_by: typing.Optional[GetTransactionsRequestOrderBy] = None,
        sort: typing.Optional[GetTransactionsRequestSort] = None,
        limit: typing.Optional[int] = None,
        source_type: typing.Optional[GetTransactionsRequestSourceType] = None,
        source_id: typing.Optional[str] = None,
        dest_type: typing.Optional[GetTransactionsRequestDestType] = None,
        dest_id: typing.Optional[str] = None,
        assets: typing.Optional[str] = None,
        tx_hash: typing.Optional[str] = None,
        source_wallet_id: typing.Optional[str] = None,
        dest_wallet_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TransactionResponse]:
        """
        Lists the transaction history for your workspace.

        Parameters
        ----------
        before : typing.Optional[str]
            Unix timestamp in milliseconds. Returns only transactions created before the specified date

        after : typing.Optional[str]
            Unix timestamp in milliseconds. Returns only transactions created after the specified date

        status : typing.Optional[str]
            You can filter by one of the statuses.

        order_by : typing.Optional[GetTransactionsRequestOrderBy]
            The field to order the results by

            **Note**: Ordering by a field that is not createdAt may result with transactions that receive updates as you request the next or previous pages of results, resulting with missing those transactions.

        sort : typing.Optional[GetTransactionsRequestSort]
            The direction to order the results by

        limit : typing.Optional[int]
            Limits the number of results. If not provided, a limit of 200 will be used. The maximum allowed limit is 500

        source_type : typing.Optional[GetTransactionsRequestSourceType]
            The source type of the transaction

        source_id : typing.Optional[str]
            The source ID of the transaction

        dest_type : typing.Optional[GetTransactionsRequestDestType]
            The destination type of the transaction

        dest_id : typing.Optional[str]
            The destination ID of the transaction

        assets : typing.Optional[str]
            A list of assets to filter by, seperated by commas

        tx_hash : typing.Optional[str]
            Returns only results with a specified txHash

        source_wallet_id : typing.Optional[str]
            Returns only results where the source is a specific end user wallet

        dest_wallet_id : typing.Optional[str]
            Returns only results where the destination is a specific end user wallet

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TransactionResponse]
            A list of transactions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.list_transaction_history()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_transaction_history(
            before=before,
            after=after,
            status=status,
            order_by=order_by,
            sort=sort,
            limit=limit,
            source_type=source_type,
            source_id=source_id,
            dest_type=dest_type,
            dest_id=dest_id,
            assets=assets,
            tx_hash=tx_hash,
            source_wallet_id=source_wallet_id,
            dest_wallet_id=dest_wallet_id,
            request_options=request_options,
        )
        return _response.data

    async def create_a_new_transaction(
        self,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        operation: typing.Optional[TransactionOperation] = OMIT,
        note: typing.Optional[str] = OMIT,
        external_tx_id: typing.Optional[str] = OMIT,
        asset_id: typing.Optional[str] = OMIT,
        source: typing.Optional[TransferPeerPath] = OMIT,
        destination: typing.Optional[DestinationTransferPeerPath] = OMIT,
        destinations: typing.Optional[typing.Sequence[TransactionRequestDestination]] = OMIT,
        amount: typing.Optional[TransactionRequestAmount] = OMIT,
        treat_as_gross_amount: typing.Optional[bool] = OMIT,
        force_sweep: typing.Optional[bool] = OMIT,
        fee_level: typing.Optional[TransactionRequestFeeLevel] = OMIT,
        fee: typing.Optional[TransactionRequestFee] = OMIT,
        priority_fee: typing.Optional[TransactionRequestPriorityFee] = OMIT,
        fail_on_low_fee: typing.Optional[bool] = OMIT,
        max_fee: typing.Optional[str] = OMIT,
        gas_limit: typing.Optional[TransactionRequestGasLimit] = OMIT,
        gas_price: typing.Optional[TransactionRequestGasPrice] = OMIT,
        network_fee: typing.Optional[TransactionRequestNetworkFee] = OMIT,
        replace_tx_by_hash: typing.Optional[str] = OMIT,
        extra_parameters: typing.Optional[ExtraParameters] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_staking: typing.Optional[bool] = OMIT,
        network_staking: typing.Optional[TransactionRequestNetworkStaking] = OMIT,
        cpu_staking: typing.Optional[TransactionRequestCpuStaking] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTransactionResponse:
        """
        Creates a new transaction.

        Parameters
        ----------
        end_user_wallet_id : typing.Optional[typing.Any]

        operation : typing.Optional[TransactionOperation]

        note : typing.Optional[str]
            Custom note, not sent to the blockchain, to describe the transaction at your Fireblocks workspace.

        external_tx_id : typing.Optional[str]
            An optional but highly recommended parameter. Fireblocks will reject future transactions with same ID.

            You should set this to a unique ID representing the transaction, to avoid submitting the same transaction twice. This helps with cases where submitting the transaction responds with an error code due to Internet interruptions, but the transaction was actually sent and processed. To validate whether a transaction has been processed, [Find a specific transaction by external transaction ID](https://developers.fireblocks.com/reference/get_transactions-external-tx-id-externaltxid).

            There is no specific format required for this parameter.

        asset_id : typing.Optional[str]
            The ID of the asset to transfer, for `TRANSFER`, `MINT` or `BURN` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)

        source : typing.Optional[TransferPeerPath]

        destination : typing.Optional[DestinationTransferPeerPath]

        destinations : typing.Optional[typing.Sequence[TransactionRequestDestination]]
            For UTXO based blockchains, you can send a single transaction to multiple destinations.

        amount : typing.Optional[TransactionRequestAmount]
            For `TRANSFER` operations, the requested amount to transfer, in the asset’s unit. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        treat_as_gross_amount : typing.Optional[bool]
            "When set to `true`, the fee will be deducted from the requested amount."

            **Note**: This parameter can only be considered if a transaction’s asset is a base asset, such as ETH or MATIC. If the asset can’t be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.

        force_sweep : typing.Optional[bool]
            For Polkadot, Kusama and Westend transactions only. When set to true, Fireblocks will empty the asset wallet.

               **Note:** If set to true when the source account is exactly 1 DOT, the transaction will fail. Any amount more or less than 1 DOT succeeds. This is a Polkadot blockchain limitation.

        fee_level : typing.Optional[TransactionRequestFeeLevel]
            For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.

        fee : typing.Optional[TransactionRequestFee]
            For UTXO-based blockchains, the fee per bytes in the asset’s smallest unit (Satoshi, Latoshi, etc.).  For Ripple, the fee for the transaction. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        priority_fee : typing.Optional[TransactionRequestPriorityFee]
            For Ethereum-based blockchains only, the fee for EIP-1559 transaction pricing mechanism. Value is in Gwei.  Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        fail_on_low_fee : typing.Optional[bool]
            When set to `true`, in case the current `MEDIUM` fee level is higher than the one specified in the transaction, the transaction will fail to avoid getting stuck with no confirmations.

        max_fee : typing.Optional[str]
            The maximum fee (gas price or fee per byte) that should be payed for the transaction.  In case the current value of the requested `feeLevel` is higher than this requested maximum fee.  Represented by a numeric string for accurate precision.

        gas_limit : typing.Optional[TransactionRequestGasLimit]
            For EVM-based blockchains only. Units of gas required to process the transaction. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        gas_price : typing.Optional[TransactionRequestGasPrice]
            For non-EIP-1559, EVM-based transactions. Price per gas unit (in Ethereum this is specified in Gwei).  Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision.  Although a number input exists, it is deprecated.

        network_fee : typing.Optional[TransactionRequestNetworkFee]
            For EVM-based blockchains only. The total transaction fee in the blockchain’s largest unit. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated. - The transaction blockchain fee.
            - For Ethereum, you can't pass gasPrice, gasLimit and networkFee all together.
            - A numeric value representation is required.

        replace_tx_by_hash : typing.Optional[str]
            For EVM-based blockchains only. In case a transaction is stuck, specify the hash of the stuck transaction to replace it by this transaction with a higher fee, or to replace it with this transaction with a zero fee and drop it from the blockchain.

        extra_parameters : typing.Optional[ExtraParameters]

        customer_ref_id : typing.Optional[str]
            The ID for AML providers to associate the owner of funds with transactions.

        auto_staking : typing.Optional[bool]
            This feature is no longer supported.

        network_staking : typing.Optional[TransactionRequestNetworkStaking]
            This feature is no longer supported.

        cpu_staking : typing.Optional[TransactionRequestCpuStaking]
            This feature is no longer supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTransactionResponse
            A transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.create_a_new_transaction()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_transaction(
            end_user_wallet_id=end_user_wallet_id,
            operation=operation,
            note=note,
            external_tx_id=external_tx_id,
            asset_id=asset_id,
            source=source,
            destination=destination,
            destinations=destinations,
            amount=amount,
            treat_as_gross_amount=treat_as_gross_amount,
            force_sweep=force_sweep,
            fee_level=fee_level,
            fee=fee,
            priority_fee=priority_fee,
            fail_on_low_fee=fail_on_low_fee,
            max_fee=max_fee,
            gas_limit=gas_limit,
            gas_price=gas_price,
            network_fee=network_fee,
            replace_tx_by_hash=replace_tx_by_hash,
            extra_parameters=extra_parameters,
            customer_ref_id=customer_ref_id,
            auto_staking=auto_staking,
            network_staking=network_staking,
            cpu_staking=cpu_staking,
            request_options=request_options,
        )
        return _response.data

    async def estimate_transaction_fee(
        self,
        *,
        operation: typing.Optional[TransactionOperation] = OMIT,
        note: typing.Optional[str] = OMIT,
        external_tx_id: typing.Optional[str] = OMIT,
        asset_id: typing.Optional[str] = OMIT,
        source: typing.Optional[TransferPeerPath] = OMIT,
        destination: typing.Optional[DestinationTransferPeerPath] = OMIT,
        destinations: typing.Optional[typing.Sequence[TransactionRequestDestination]] = OMIT,
        amount: typing.Optional[TransactionRequestAmount] = OMIT,
        treat_as_gross_amount: typing.Optional[bool] = OMIT,
        force_sweep: typing.Optional[bool] = OMIT,
        fee_level: typing.Optional[TransactionRequestFeeLevel] = OMIT,
        fee: typing.Optional[TransactionRequestFee] = OMIT,
        priority_fee: typing.Optional[TransactionRequestPriorityFee] = OMIT,
        fail_on_low_fee: typing.Optional[bool] = OMIT,
        max_fee: typing.Optional[str] = OMIT,
        gas_limit: typing.Optional[TransactionRequestGasLimit] = OMIT,
        gas_price: typing.Optional[TransactionRequestGasPrice] = OMIT,
        network_fee: typing.Optional[TransactionRequestNetworkFee] = OMIT,
        replace_tx_by_hash: typing.Optional[str] = OMIT,
        extra_parameters: typing.Optional[ExtraParameters] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_staking: typing.Optional[bool] = OMIT,
        network_staking: typing.Optional[TransactionRequestNetworkStaking] = OMIT,
        cpu_staking: typing.Optional[TransactionRequestCpuStaking] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EstimatedTransactionFeeResponse:
        """
        Estimates the transaction fee for a transaction request.
        * Note: Supports all Fireblocks assets except ZCash (ZEC).

        Parameters
        ----------
        operation : typing.Optional[TransactionOperation]

        note : typing.Optional[str]
            Custom note, not sent to the blockchain, to describe the transaction at your Fireblocks workspace.

        external_tx_id : typing.Optional[str]
            An optional but highly recommended parameter. Fireblocks will reject future transactions with same ID.

            You should set this to a unique ID representing the transaction, to avoid submitting the same transaction twice. This helps with cases where submitting the transaction responds with an error code due to Internet interruptions, but the transaction was actually sent and processed. To validate whether a transaction has been processed, [Find a specific transaction by external transaction ID](https://developers.fireblocks.com/reference/get_transactions-external-tx-id-externaltxid).

            There is no specific format required for this parameter.

        asset_id : typing.Optional[str]
            The ID of the asset to transfer, for `TRANSFER`, `MINT` or `BURN` operations. [See the list of supported assets and their IDs on Fireblocks.](https://developers.fireblocks.com/reference/get_supported-assets)

        source : typing.Optional[TransferPeerPath]

        destination : typing.Optional[DestinationTransferPeerPath]

        destinations : typing.Optional[typing.Sequence[TransactionRequestDestination]]
            For UTXO based blockchains, you can send a single transaction to multiple destinations.

        amount : typing.Optional[TransactionRequestAmount]
            For `TRANSFER` operations, the requested amount to transfer, in the asset’s unit. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        treat_as_gross_amount : typing.Optional[bool]
            "When set to `true`, the fee will be deducted from the requested amount."

            **Note**: This parameter can only be considered if a transaction’s asset is a base asset, such as ETH or MATIC. If the asset can’t be used for transaction fees, like USDC, this parameter is ignored and the fee is deducted from the relevant base asset wallet in the source account.

        force_sweep : typing.Optional[bool]
            For Polkadot, Kusama and Westend transactions only. When set to true, Fireblocks will empty the asset wallet.

               **Note:** If set to true when the source account is exactly 1 DOT, the transaction will fail. Any amount more or less than 1 DOT succeeds. This is a Polkadot blockchain limitation.

        fee_level : typing.Optional[TransactionRequestFeeLevel]
            For UTXO or EVM-based blockchains only. Defines the blockchain fee level which will be payed for the transaction. Alternatively, specific fee estimation parameters exist below.

        fee : typing.Optional[TransactionRequestFee]
            For UTXO-based blockchains, the fee per bytes in the asset’s smallest unit (Satoshi, Latoshi, etc.).  For Ripple, the fee for the transaction. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        priority_fee : typing.Optional[TransactionRequestPriorityFee]
            For Ethereum-based blockchains only, the fee for EIP-1559 transaction pricing mechanism. Value is in Gwei.  Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        fail_on_low_fee : typing.Optional[bool]
            When set to `true`, in case the current `MEDIUM` fee level is higher than the one specified in the transaction, the transaction will fail to avoid getting stuck with no confirmations.

        max_fee : typing.Optional[str]
            The maximum fee (gas price or fee per byte) that should be payed for the transaction.  In case the current value of the requested `feeLevel` is higher than this requested maximum fee.  Represented by a numeric string for accurate precision.

        gas_limit : typing.Optional[TransactionRequestGasLimit]
            For EVM-based blockchains only. Units of gas required to process the transaction. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated.

        gas_price : typing.Optional[TransactionRequestGasPrice]
            For non-EIP-1559, EVM-based transactions. Price per gas unit (in Ethereum this is specified in Gwei).  Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision.  Although a number input exists, it is deprecated.

        network_fee : typing.Optional[TransactionRequestNetworkFee]
            For EVM-based blockchains only. The total transaction fee in the blockchain’s largest unit. Note: Only two of the three arguments can be specified in a single transaction: `gasLimit`, `gasPrice` and `networkFee`. Fireblocks recommends using a numeric string for accurate precision. Although a number input exists, it is deprecated. - The transaction blockchain fee.
            - For Ethereum, you can't pass gasPrice, gasLimit and networkFee all together.
            - A numeric value representation is required.

        replace_tx_by_hash : typing.Optional[str]
            For EVM-based blockchains only. In case a transaction is stuck, specify the hash of the stuck transaction to replace it by this transaction with a higher fee, or to replace it with this transaction with a zero fee and drop it from the blockchain.

        extra_parameters : typing.Optional[ExtraParameters]

        customer_ref_id : typing.Optional[str]
            The ID for AML providers to associate the owner of funds with transactions.

        auto_staking : typing.Optional[bool]
            This feature is no longer supported.

        network_staking : typing.Optional[TransactionRequestNetworkStaking]
            This feature is no longer supported.

        cpu_staking : typing.Optional[TransactionRequestCpuStaking]
            This feature is no longer supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EstimatedTransactionFeeResponse
            Estimated fees response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.estimate_transaction_fee()


        asyncio.run(main())
        """
        _response = await self._raw_client.estimate_transaction_fee(
            operation=operation,
            note=note,
            external_tx_id=external_tx_id,
            asset_id=asset_id,
            source=source,
            destination=destination,
            destinations=destinations,
            amount=amount,
            treat_as_gross_amount=treat_as_gross_amount,
            force_sweep=force_sweep,
            fee_level=fee_level,
            fee=fee,
            priority_fee=priority_fee,
            fail_on_low_fee=fail_on_low_fee,
            max_fee=max_fee,
            gas_limit=gas_limit,
            gas_price=gas_price,
            network_fee=network_fee,
            replace_tx_by_hash=replace_tx_by_hash,
            extra_parameters=extra_parameters,
            customer_ref_id=customer_ref_id,
            auto_staking=auto_staking,
            network_staking=network_staking,
            cpu_staking=cpu_staking,
            request_options=request_options,
        )
        return _response.data

    async def find_a_specific_transaction_by_fireblocks_transaction_id(
        self, tx_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionResponse:
        """
        Returns a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionResponse
            An Transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.find_a_specific_transaction_by_fireblocks_transaction_id(
                tx_id="00000000-0000-0000-0000-000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_specific_transaction_by_fireblocks_transaction_id(
            tx_id, request_options=request_options
        )
        return _response.data

    async def find_a_specific_transaction_by_external_transaction_id(
        self, external_tx_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionResponse:
        """
        Returns transaction by external transaction ID.

        Parameters
        ----------
        external_tx_id : str
            The external ID of the transaction to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionResponse
            An Transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.find_a_specific_transaction_by_external_transaction_id(
                external_tx_id="00000000-0000-0000-0000-000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_specific_transaction_by_external_transaction_id(
            external_tx_id, request_options=request_options
        )
        return _response.data

    async def set_confirmation_threshold_by_transaction_id(
        self,
        tx_id: str,
        *,
        num_of_confirmations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetConfirmationsThresholdResponse:
        """
        Overrides the required number of confirmations for transaction completion by transaction ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction

        num_of_confirmations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetConfirmationsThresholdResponse
            Set successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.set_confirmation_threshold_by_transaction_id(
                tx_id="txId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_confirmation_threshold_by_transaction_id(
            tx_id, num_of_confirmations=num_of_confirmations, request_options=request_options
        )
        return _response.data

    async def drop_eth_transaction_by_id(
        self,
        tx_id_path_param: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        tx_id: typing.Optional[str] = OMIT,
        fee_level: typing.Optional[str] = OMIT,
        gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DropTransactionResponse:
        """
        Drops a stuck ETH transaction and creates a replacement transaction.

        Parameters
        ----------
        tx_id_path_param : str
            The ID of the transaction

        end_user_wallet_id : typing.Optional[typing.Any]

        tx_id : typing.Optional[str]

        fee_level : typing.Optional[str]

        gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DropTransactionResponse
            Created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.drop_eth_transaction_by_id(
                tx_id_path_param="txId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.drop_eth_transaction_by_id(
            tx_id_path_param,
            end_user_wallet_id=end_user_wallet_id,
            tx_id=tx_id,
            fee_level=fee_level,
            gas_price=gas_price,
            request_options=request_options,
        )
        return _response.data

    async def cancel_a_transaction(
        self,
        tx_id: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CancelTransactionResponse:
        """
        Cancels a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to cancel

        end_user_wallet_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelTransactionResponse
            An Transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.cancel_a_transaction(
                tx_id="txId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_a_transaction(
            tx_id, end_user_wallet_id=end_user_wallet_id, request_options=request_options
        )
        return _response.data

    async def freeze_a_transaction(
        self,
        tx_id: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FreezeTransactionResponse:
        """
        Freezes a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to freeze

        end_user_wallet_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FreezeTransactionResponse
            freeze response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.freeze_a_transaction(
                tx_id="txId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.freeze_a_transaction(
            tx_id, end_user_wallet_id=end_user_wallet_id, request_options=request_options
        )
        return _response.data

    async def unfreeze_a_transaction(
        self,
        tx_id: str,
        *,
        end_user_wallet_id: typing.Optional[typing.Any] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnfreezeTransactionResponse:
        """
        Unfreezes a transaction by ID and makes the transaction available again.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction to unfreeze

        end_user_wallet_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnfreezeTransactionResponse
            Unfreeze response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.unfreeze_a_transaction(
                tx_id="txId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unfreeze_a_transaction(
            tx_id, end_user_wallet_id=end_user_wallet_id, request_options=request_options
        )
        return _response.data

    async def set_confirmation_threshold_by_transaction_hash(
        self,
        tx_hash: str,
        *,
        num_of_confirmations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetConfirmationsThresholdResponse:
        """
        Overrides the required number of confirmations for transaction completion by transaction hash.

        Parameters
        ----------
        tx_hash : str
            The TxHash

        num_of_confirmations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetConfirmationsThresholdResponse
            A list of transactions affected by the change

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.set_confirmation_threshold_by_transaction_hash(
                tx_hash="txHash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_confirmation_threshold_by_transaction_hash(
            tx_hash, num_of_confirmations=num_of_confirmations, request_options=request_options
        )
        return _response.data
