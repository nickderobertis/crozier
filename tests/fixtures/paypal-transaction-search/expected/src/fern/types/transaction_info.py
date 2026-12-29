

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .money import Money
from .percentage import Percentage
from .transaction_info_paypal_reference_id_type import TransactionInfoPaypalReferenceIdType


class TransactionInfo(UniversalBaseModel):
    """
    The transaction information.
    """

    paypal_account_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the PayPal account of the counterparty.
    """

    transaction_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal-generated transaction ID.
    """

    paypal_reference_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal-generated base ID. PayPal exclusive. Cannot be altered. Defined as a related, pre-existing transaction or event.
    """

    paypal_reference_id_type: typing.Optional[TransactionInfoPaypalReferenceIdType] = pydantic.Field(default=None)
    """
    The PayPal reference ID type.
    """

    transaction_event_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    A five-digit transaction event code that classifies the transaction type based on money movement and debit or credit. For example, <code>T0001</code>. See [Transaction event codes](/docs/integration/direct/transaction-search/transaction-event-codes/).
    """

    transaction_initiation_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when work on a transaction began in the PayPal system, as expressed in the time zone of the account on this side of the payment. Specify the value in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    transaction_updated_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the transaction was last changed, as expressed in the time zone of the account on this side of the payment. Specify the value in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    transaction_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The all-inclusive gross transaction amount that was transferred between the sender and receiver through PayPal.
    """

    fee_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The PayPal fee amount. All transaction fees are included in this amount, which is the record of fee associated with the transaction.<blockquote><strong>Note:</strong> This field contains a value only when a transaction fee is applied and processed for this transaction.</blockquote>
    """

    discount_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The reduction in price offered for goods or services purchased.<blockquote><strong>Note:</strong> This discount is for a price reduction that is offered for other than that at a individual item level.</blockquote>
    """

    insurance_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    An insurance charge. Guarantees the quality or delivery of a product.
    """

    sales_tax_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The PayPal- or merchant-reported sales tax amount for the transaction.
    """

    shipping_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The PayPal- or merchant-reported shipping amount for the transaction.
    """

    shipping_discount_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The discount on the shipping amount.
    """

    shipping_tax_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The tax on the shipping service.
    """

    other_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The special amount that is added to the transaction.
    """

    tip_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The tip.
    """

    transaction_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    A code that indicates the transaction status. Value is:<table><thead><tr><th>Status&nbsp;code</th><th>Description</th></tr></thead><tbody><tr><td><code>D</code></td><td>PayPal or merchant rules denied the transaction.</td></tr><tr><td><code>P</code></td><td>The transaction is pending. The transaction was created but waits for another payment process to complete, such as an ACH transaction, before the status changes to <code>S</code>.</td></tr><tr><td><code>S</code></td><td>The transaction successfully completed without a denial and after any pending statuses.</td></tr><tr><td><code>V</code></td><td>A successful transaction was fully reversed and funds were refunded to the original sender.</td></tr></tbody></table>
    """

    transaction_subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject of payment. The payer passes this value to the payee. The payer controls this data through the interface through which he or she sends the data.
    """

    transaction_note: typing.Optional[str] = pydantic.Field(default=None)
    """
    A special note that the payer passes to the payee. Might contain special customer requests, such as shipping instructions.
    """

    payment_tracking_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The payment tracking ID, which is a unique ID that partners specify to either get information about a payment or request a refund.
    """

    bank_reference_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The bank reference ID. The bank provides this value for an ACH transaction.
    """

    ending_balance: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The ending balance.<blockquote><strong>Note:</strong> If you specify one or more optional query parameters, the <code>ending_balance</code> response field is empty.</blockquote>
    """

    available_balance: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The available amount of transaction currency during the completion of this transaction.
    """

    invoice_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The invoice ID that is sent by the merchant with the transaction.<blockquote><strong>Note:</strong> If an invoice ID was sent with the capture request, the value is reported. Otherwise, the invoice ID of the authorizing transaction is reported.</blockquote>
    """

    custom_field: typing.Optional[str] = pydantic.Field(default=None)
    """
    The merchant-provided custom text.<blockquote><strong>Note:</strong> Usually, this field includes the unique ID for payments made with MassPay type transaction.</blockquote>
    """

    protection_eligibility: typing.Optional[str] = pydantic.Field(default=None)
    """
    Indicates whether the transaction is eligible for protection. Value is:<ul><li><code>01</code>. Eligible.</li><li><code>02</code>. Not eligible</li><li><code>03</code>. Partially eligible.</li></ul>
    """

    credit_term: typing.Optional[str] = pydantic.Field(default=None)
    """
    The credit term. The time span covered by the installment payments as expressed in the term length plus the length time unit code.
    """

    credit_transactional_fee: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The overall amount of the credit transaction fee.
    """

    credit_promotional_fee: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The overall amount of the credit promotional fee.
    """

    annual_percentage_rate: typing.Optional[Percentage] = pydantic.Field(default=None)
    """
    The annual percentage rate (APR). Determines the amount of interest a consumer pays to finance a purchase at a merchant.
    """

    payment_method_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The payment method that was used for a transaction. Value is <code>PUI</code>, <code>installment</code>, or <code>mEFT</code>.<blockquote><strong>Note:</strong> Appears only for pay upon invoice (PUI), installment, and mEFT transactions. Merchants and partners in the EMEA region can use this attribute to note transactions that attract turn-over tax.</blockquote>
    """

    instrument_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    A high-level classification of the type of financial instrument that was used to fund a payment. The pattern is not provided because the value is defined by an external party. E.g. PAYPAL, CREDIT_CARD, DEBIT_CARD, APPLE_PAY, BANK , VENMO ,Pay Upon Invoice, Pay Later  or <a href="https://developer.paypal.com/docs/checkout/integration-features/alternative-payment-methods/" title="Link to available APM list">Alternative Payment Methods (APM)</a>.
    """

    instrument_sub_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    A finer-grained classification of the financial instrument that was used to fund a payment. For example, `Visa card` or a `Mastercard` for a credit card, BANKCARD ,DISCOVER etc. The pattern is not provided because the value is defined by an external party.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
