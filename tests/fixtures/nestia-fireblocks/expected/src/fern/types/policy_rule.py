

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_rule_action import PolicyRuleAction
from .policy_rule_amount_aggregation import PolicyRuleAmountAggregation
from .policy_rule_amount_currency import PolicyRuleAmountCurrency
from .policy_rule_amount_scope import PolicyRuleAmountScope
from .policy_rule_authorization_groups import PolicyRuleAuthorizationGroups
from .policy_rule_designated_signers import PolicyRuleDesignatedSigners
from .policy_rule_dst import PolicyRuleDst
from .policy_rule_dst_address_type import PolicyRuleDstAddressType
from .policy_rule_operators import PolicyRuleOperators
from .policy_rule_raw_message_signing import PolicyRuleRawMessageSigning
from .policy_rule_src import PolicyRuleSrc
from .policy_rule_transaction_type import PolicyRuleTransactionType
from .policy_rule_type import PolicyRuleType
from .policy_src_or_dest_id import PolicySrcOrDestId
from .policy_src_or_dest_sub_type import PolicySrcOrDestSubType
from .policy_src_or_dest_type import PolicySrcOrDestType


class PolicyRule(UniversalBaseModel):
    """
    Policy rule which is enforced on transactions
    """

    operator: typing.Optional[str] = pydantic.Field(default=None)
    """
    (deprecated - replaced by "operators")  | Defines users who can initiate the type of transaction to which the rule applies. options are * "*" - All users are allowed * Specific User id
    """

    operators: typing.Optional[PolicyRuleOperators] = pydantic.Field(default=None)
    """
    Defines users/groups who can initiate the type of transaction to which the rule applies.
    """

    transaction_type: typing_extensions.Annotated[
        typing.Optional[PolicyRuleTransactionType],
        FieldMetadata(alias="transactionType"),
        pydantic.Field(
            alias="transactionType",
            description="Defines the type of transaction to which the rule applies.\n  * TRANSFER - Default. Transfers funds from one account to another\n  * CONTRACT_CALL - Calls a smart contract, mainly for DeFi operations.\n  * APPROVE - Allows a smart contract to withdraw from a designated wallet.\n  * MINT - Perform a mint operation (increase supply) on a supported token\n  * BURN - Perform a burn operation (reduce supply) on a supported token\n  * SUPPLY - Use for DeFi to lend assets\n  * REDEEM - Use for DeFi to get lending back\n  * STAKE - Allows you to allocate and lock certain assets for earning staking rewards.\n  * RAW - An off-chain message with no predefined format, use it to sign any message with your private key.\n  * TYPED_MESSAGE - An off-chain message type that follows a predefined format, used to sign specific messages that are not actual transactions.",
        ),
    ] = None
    """
    Defines the type of transaction to which the rule applies.
      * TRANSFER - Default. Transfers funds from one account to another
      * CONTRACT_CALL - Calls a smart contract, mainly for DeFi operations.
      * APPROVE - Allows a smart contract to withdraw from a designated wallet.
      * MINT - Perform a mint operation (increase supply) on a supported token
      * BURN - Perform a burn operation (reduce supply) on a supported token
      * SUPPLY - Use for DeFi to lend assets
      * REDEEM - Use for DeFi to get lending back
      * STAKE - Allows you to allocate and lock certain assets for earning staking rewards.
      * RAW - An off-chain message with no predefined format, use it to sign any message with your private key.
      * TYPED_MESSAGE - An off-chain message type that follows a predefined format, used to sign specific messages that are not actual transactions.
    """

    designated_signer: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="designatedSigner"),
        pydantic.Field(
            alias="designatedSigner",
            description='(deprecated - replaced by "designatedSigners") Id representing the user who signs transactions that match a specific rule',
        ),
    ] = None
    """
    (deprecated - replaced by "designatedSigners") Id representing the user who signs transactions that match a specific rule
    """

    designated_signers: typing_extensions.Annotated[
        typing.Optional[PolicyRuleDesignatedSigners],
        FieldMetadata(alias="designatedSigners"),
        pydantic.Field(
            alias="designatedSigners",
            description="Set of ids representing the users who signs transactions that match a specific rule",
        ),
    ] = None
    """
    Set of ids representing the users who signs transactions that match a specific rule
    """

    type: PolicyRuleType = pydantic.Field()
    """
    Policy rule type
    """

    action: PolicyRuleAction = pydantic.Field()
    """
    Defines what occurs when a transaction meets the rule's criteria
    * ALLOW - The transaction goes through and can be signed without requiring additional approvals
    * BLOCK - The transaction is automatically blocked
    * 2-TIER - Only these users or user groups can approve 
               If any of them reject the transaction before the required approval threshold is met, the transaction doesn't go through
               The list of entities are set is "authorizationGroups" field
    """

    asset: str = pydantic.Field()
    """
    Defines the type of asset being transacted, options are
    * "*" - All assets
    * Specific asset
    """

    src_type: typing_extensions.Annotated[
        typing.Optional[PolicySrcOrDestType],
        FieldMetadata(alias="srcType"),
        pydantic.Field(alias="srcType", description='(deprecated - replaced by "src") source account type'),
    ] = None
    """
    (deprecated - replaced by "src") source account type
    """

    src_sub_type: typing_extensions.Annotated[
        typing.Optional[PolicySrcOrDestSubType],
        FieldMetadata(alias="srcSubType"),
        pydantic.Field(alias="srcSubType", description='(deprecated - replaced by "src") source sub account type'),
    ] = None
    """
    (deprecated - replaced by "src") source sub account type
    """

    src_id: typing_extensions.Annotated[
        typing.Optional[PolicySrcOrDestId],
        FieldMetadata(alias="srcId"),
        pydantic.Field(alias="srcId", description='(deprecated - replaced by "src") source account id'),
    ] = None
    """
    (deprecated - replaced by "src") source account id
    """

    src: typing.Optional[PolicyRuleSrc] = pydantic.Field(default=None)
    """
    Defines source accounts the rule allows transfers to originate from
    """

    dst_type: typing_extensions.Annotated[
        typing.Optional[PolicySrcOrDestType],
        FieldMetadata(alias="dstType"),
        pydantic.Field(alias="dstType", description='(deprecated - replaced by "dst") destination account type'),
    ] = None
    """
    (deprecated - replaced by "dst") destination account type
    """

    dst_sub_type: typing_extensions.Annotated[
        typing.Optional[PolicySrcOrDestSubType],
        FieldMetadata(alias="dstSubType"),
        pydantic.Field(alias="dstSubType", description='(deprecated - replaced by "dst") destination sub account type'),
    ] = None
    """
    (deprecated - replaced by "dst") destination sub account type
    """

    dst_id: typing_extensions.Annotated[
        typing.Optional[PolicySrcOrDestId],
        FieldMetadata(alias="dstId"),
        pydantic.Field(alias="dstId", description='(deprecated - replaced by "dst") destination account id'),
    ] = None
    """
    (deprecated - replaced by "dst") destination account id
    """

    dst: typing.Optional[PolicyRuleDst] = pydantic.Field(default=None)
    """
    Defines the destination accounts the rule allows transfers to
    """

    dst_address_type: typing_extensions.Annotated[
        typing.Optional[PolicyRuleDstAddressType],
        FieldMetadata(alias="dstAddressType"),
        pydantic.Field(
            alias="dstAddressType",
            description='Defines whether the destination to which you are sending funds must be whitelisted, to allow one-time transfers to non-whitelisted external addresses, or both.\nBy default, you can only transfer to an external address after it’s whitelisted.\n  * WHITELISTED - Can only be sent to whitelisted addresses.\n  * ONE_TIME - Can only be sent to non-whitelisted external addresses.\n  * "*" - can be sent to whitelisted addresses or non-whitelisted external',
        ),
    ] = None
    """
    Defines whether the destination to which you are sending funds must be whitelisted, to allow one-time transfers to non-whitelisted external addresses, or both.
    By default, you can only transfer to an external address after it’s whitelisted.
      * WHITELISTED - Can only be sent to whitelisted addresses.
      * ONE_TIME - Can only be sent to non-whitelisted external addresses.
      * "*" - can be sent to whitelisted addresses or non-whitelisted external
    """

    amount_currency: typing_extensions.Annotated[
        PolicyRuleAmountCurrency,
        FieldMetadata(alias="amountCurrency"),
        pydantic.Field(
            alias="amountCurrency",
            description="* USD - Limits the amount of any asset users can transfer based on the USD equivalent of the asset.\n* EUR - Limits the amount of any asset users can transfer based on the EURO equivalent of the asset.\n* NATIVE - Limits the amount of an asset a user can transfer when using a specific asset.",
        ),
    ]
    """
    * USD - Limits the amount of any asset users can transfer based on the USD equivalent of the asset.
    * EUR - Limits the amount of any asset users can transfer based on the EURO equivalent of the asset.
    * NATIVE - Limits the amount of an asset a user can transfer when using a specific asset.
    """

    amount_scope: typing_extensions.Annotated[
        PolicyRuleAmountScope,
        FieldMetadata(alias="amountScope"),
        pydantic.Field(
            alias="amountScope",
            description="* SINGLE_TX - limit applies to a single transaction\n* TIMEFRAME - limit applies to all transactions within the defined time period",
        ),
    ]
    """
    * SINGLE_TX - limit applies to a single transaction
    * TIMEFRAME - limit applies to all transactions within the defined time period
    """

    amount: float = pydantic.Field()
    """
    Defines the value a transaction must exceed for the rule to apply to it (according to the amountCurrency field)
    """

    period_sec: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="periodSec"),
        pydantic.Field(
            alias="periodSec",
            description="Time period in seconds applied by the amountScope field to accumulate transferred amounts in transactions that match the rule, until the total exceeds the value you specify under Minimum.\nWhen the specified amount is reached within that period, whether by one or many transactions, further transactions in that period either fail or require more approvals.",
        ),
    ]
    """
    Time period in seconds applied by the amountScope field to accumulate transferred amounts in transactions that match the rule, until the total exceeds the value you specify under Minimum.
    When the specified amount is reached within that period, whether by one or many transactions, further transactions in that period either fail or require more approvals.
    """

    authorizers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    (deprecated - replaced by "authorizationGroups") Allowed entities which can approves a transaction
    """

    authorizers_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="authorizersCount"),
        pydantic.Field(
            alias="authorizersCount",
            description='(deprecated - replaced by "authorizationGroups") Min amount of entities which are needed to approve a transaction',
        ),
    ] = None
    """
    (deprecated - replaced by "authorizationGroups") Min amount of entities which are needed to approve a transaction
    """

    authorization_groups: typing_extensions.Annotated[
        typing.Optional[PolicyRuleAuthorizationGroups],
        FieldMetadata(alias="authorizationGroups"),
        pydantic.Field(alias="authorizationGroups", description="Defines the transaction approval terms"),
    ] = None
    """
    Defines the transaction approval terms
    """

    amount_aggregation: typing_extensions.Annotated[
        typing.Optional[PolicyRuleAmountAggregation],
        FieldMetadata(alias="amountAggregation"),
        pydantic.Field(
            alias="amountAggregation",
            description="Defines the method by which the Policy Engine calculates accumulation.\nIt uses the Initiator, Source, and Destination to calculate accumulation toward the value under Minimum, for the time under Time Period.",
        ),
    ] = None
    """
    Defines the method by which the Policy Engine calculates accumulation.
    It uses the Initiator, Source, and Destination to calculate accumulation toward the value under Minimum, for the time under Time Period.
    """

    raw_message_signing: typing_extensions.Annotated[
        typing.Optional[PolicyRuleRawMessageSigning],
        FieldMetadata(alias="rawMessageSigning"),
        pydantic.Field(alias="rawMessageSigning", description="Raw message signing configuration"),
    ] = None
    """
    Raw message signing configuration
    """

    apply_for_approve: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="applyForApprove"),
        pydantic.Field(
            alias="applyForApprove",
            description="Applying this rule over APPROVE type transactions (can only be enabled when rule's transaction type is TRANSFER)",
        ),
    ] = None
    """
    Applying this rule over APPROVE type transactions (can only be enabled when rule's transaction type is TRANSFER)
    """

    apply_for_typed_message: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="applyForTypedMessage"),
        pydantic.Field(
            alias="applyForTypedMessage",
            description="Applying this rule over TYPED_MESSAGE type transactions (can only be enabled when rule's transaction type is CONTRACT_CALL)",
        ),
    ] = None
    """
    Applying this rule over TYPED_MESSAGE type transactions (can only be enabled when rule's transaction type is CONTRACT_CALL)
    """

    external_descriptor: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="externalDescriptor"),
        pydantic.Field(alias="externalDescriptor", description="A unique id identifying the rule"),
    ]
    """
    A unique id identifying the rule
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
