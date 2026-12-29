

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_customer_multipart_request_memo_type import PutCustomerMultipartRequestMemoType


class PutCustomerMultipartRequest(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the customer as returned in the response of a previous PUT request.
    """

    account: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Stellar or Muxed Account authenticated with the Platform via SEP-10.
    """

    memo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The memo value identifying a customer with a shared account, where the shared account is `account`.
    """

    memo_type: typing.Optional[PutCustomerMultipartRequestMemoType] = pydantic.Field(default=None)
    """
    The type of memo used to identify a customer with a shared account.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of action the customer is being KYCd for.
    See the [Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification) documented in SEP-12 for more info.
    For SEP-31 you can define your own types in the assets configuration.
    For SEP-24 pre-defined value `sep24-customer` is used.
    """

    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    additional_name: typing.Optional[str] = None
    address_country_code: typing.Optional[str] = None
    state_or_province: typing.Optional[str] = None
    city: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    address: typing.Optional[str] = None
    mobile_number: typing.Optional[str] = None
    email_address: typing.Optional[str] = None
    birth_date: typing.Optional[dt.date] = None
    birth_place: typing.Optional[str] = None
    birth_country_code: typing.Optional[str] = None
    bank_name: typing.Optional[str] = None
    bank_account_number: typing.Optional[str] = None
    bank_account_type: typing.Optional[str] = None
    bank_number: typing.Optional[str] = None
    bank_phone_number: typing.Optional[str] = None
    bank_branch_number: typing.Optional[str] = None
    external_transfer_memo: typing.Optional[str] = None
    clabe_number: typing.Optional[str] = None
    cbu_alias: typing.Optional[str] = None
    mobile_money_number: typing.Optional[str] = None
    mobile_money_provider: typing.Optional[str] = None
    crypto_address: typing.Optional[str] = None
    crypto_memo: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deprecated. Use `external_transfer_memo` instead.
    """

    tax_id: typing.Optional[str] = None
    tax_id_name: typing.Optional[str] = None
    occupation: typing.Optional[str] = None
    employer_name: typing.Optional[str] = None
    employer_address: typing.Optional[str] = None
    language_code: typing.Optional[str] = None
    id_type: typing.Optional[str] = None
    id_country_code: typing.Optional[str] = None
    id_issue_date: typing.Optional[dt.date] = None
    id_expiration_date: typing.Optional[dt.date] = None
    id_number: typing.Optional[str] = None
    photo_id_front: typing.Optional[bytes] = None
    photo_id_back: typing.Optional[bytes] = None
    notary_approval_of_photo_id: typing.Optional[bytes] = None
    ip_address: typing.Optional[str] = None
    photo_proof_residence: typing.Optional[bytes] = None
    sex: typing.Optional[str] = None
    photo_proof_of_income: typing.Optional[bytes] = None
    proof_of_liveness: typing.Optional[bytes] = None
    referral_id: typing.Optional[str] = None
    mobile_number_verification: typing.Optional[str] = None
    email_address_verification: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
