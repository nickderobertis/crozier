

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetTransactionOperation(enum.StrEnum):
    """
    * `TRANSFER` - Transfers funds from one account to another. UTXO blockchains allow multi-input and multi-output transfers. All other blockchains allow transfers with one source address and one destination address.
    * `MINT` - Mints new tokens. Supported for Stellar, Ripple and EVM-based blockchains.
    * `BURN` - Burns tokens. Supported for Stellar, Ripple and EVM-based blockchains.
    * `CONTRACT_CALL` - Calls a smart contract method for web3 operations on any EVM blockchain. The Fireblocks [development libraries](https://developers.fireblocks.com/docs/ethereum-development#convenience-libraries) are recommended for building contract call transactions.
    * `TYPED_MESSAGE` - An off-chain message in either Ethereum Personal Message or EIP712 format. Use it to sign specific readable messages that are not actual transactions. [Learn more about typed messages](https://developers.fireblocks.com/docs/typed-message-signing).
    * `RAW` - An off-chain message with no predefined format. Use it to sign any message with your private key, including protocols such as blockchains and custom transaction types that are not natively supported by Fireblocks. [Learn more about raw signing transactions.](https://developers.fireblocks.com/docs/raw-message-signing)
    * `ENABLE_ASSET` - Algorand, DigitalBits, Solana, and Stellar require an on-chain transaction to create an asset wallet and enable the deposit address. This transaction is automatically created when adding assets on these blockchains at a vault account.
    * `STAKE` - Assign assets to a staking pool managed by a staking validator. Supported for Stellar and EVM-based blockchains. This transaction is automatically created when performing staking operations.
    * `UNSTAKE` - Remove assets from a staking pool managed by a staking validator. Supported for Stellar and EVM-based blockchains. This transaction is automatically created when performing staking operations.
    * `WITHDRAW` - Transfer assets from a dedicated staking vault account to another address. Supported for Stellar and EVM-based blockchains. This transaction is automatically created when performing staking operations.

        **Note:** Fireblocks will rename this type from `WITHDRAW` to a different type name soon. There will be a 7-day notice regarding the new type name.

    * `SUPPLY_TO_COMPOUND` - Deprecated since April 1st, 2023. Older transactions may have this as their operation, in case users in the workspace have used the direct integration between Fireblocks and the Compound DeFI protocol.
    * `REDEEM_FROM_COMPOUND` - Deprecated since April 1st, 2023. Older transactions may have this as their operation, in case users in the workspace have used the direct integration between Fireblocks and the Compound DeFI protocol.
    """

    TRANSFER = "TRANSFER"
    BURN = "BURN"
    CONTRACT_CALL = "CONTRACT_CALL"
    MINT = "MINT"
    RAW = "RAW"
    TYPED_MESSAGE = "TYPED_MESSAGE"
    ENABLE_ASSET = "ENABLE_ASSET"
    STAKE = "STAKE"
    UNSTAKE = "UNSTAKE"
    WITHDRAW = "WITHDRAW"
    REDEEM_FROM_COMPOUND = "REDEEM_FROM_COMPOUND"
    SUPPLY_TO_COMPOUND = "SUPPLY_TO_COMPOUND"

    def visit(
        self,
        transfer: typing.Callable[[], T_Result],
        burn: typing.Callable[[], T_Result],
        contract_call: typing.Callable[[], T_Result],
        mint: typing.Callable[[], T_Result],
        raw: typing.Callable[[], T_Result],
        typed_message: typing.Callable[[], T_Result],
        enable_asset: typing.Callable[[], T_Result],
        stake: typing.Callable[[], T_Result],
        unstake: typing.Callable[[], T_Result],
        withdraw: typing.Callable[[], T_Result],
        redeem_from_compound: typing.Callable[[], T_Result],
        supply_to_compound: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetTransactionOperation.TRANSFER:
            return transfer()
        if self is GetTransactionOperation.BURN:
            return burn()
        if self is GetTransactionOperation.CONTRACT_CALL:
            return contract_call()
        if self is GetTransactionOperation.MINT:
            return mint()
        if self is GetTransactionOperation.RAW:
            return raw()
        if self is GetTransactionOperation.TYPED_MESSAGE:
            return typed_message()
        if self is GetTransactionOperation.ENABLE_ASSET:
            return enable_asset()
        if self is GetTransactionOperation.STAKE:
            return stake()
        if self is GetTransactionOperation.UNSTAKE:
            return unstake()
        if self is GetTransactionOperation.WITHDRAW:
            return withdraw()
        if self is GetTransactionOperation.REDEEM_FROM_COMPOUND:
            return redeem_from_compound()
        if self is GetTransactionOperation.SUPPLY_TO_COMPOUND:
            return supply_to_compound()
