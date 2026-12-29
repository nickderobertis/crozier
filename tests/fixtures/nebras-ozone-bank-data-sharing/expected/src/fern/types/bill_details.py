

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bill_details_bill_payment_type import BillDetailsBillPaymentType


class BillDetails(UniversalBaseModel):
    """
    Bill Details
    """

    biller_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BillerID"),
        pydantic.Field(
            alias="BillerID",
            description="This should be 'BillerCode' as per SP-SADAD specifications. It is a\nunique biller identifier within SADAD that could be used by the\nend-user to refer to a specific SADAD biller (e.g. STC biller code\nis 001, water services biller code is 015, etc.)",
        ),
    ] = None
    """
    This should be 'BillerCode' as per SP-SADAD specifications. It is a
    unique biller identifier within SADAD that could be used by the
    end-user to refer to a specific SADAD biller (e.g. STC biller code
    is 001, water services biller code is 015, etc.)
    """

    bill_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BillNumber"),
        pydantic.Field(alias="BillNumber", description="Unique bill identifier within the account."),
    ] = None
    """
    Unique bill identifier within the account.
    """

    bill_payment_type: typing_extensions.Annotated[
        typing.Optional[BillDetailsBillPaymentType],
        FieldMetadata(alias="BillPaymentType"),
        pydantic.Field(
            alias="BillPaymentType",
            description="Indicates whether the bill could be a One-off payment, Recurring\npayment, Postpaid, Pre-paid, etc",
        ),
    ] = None
    """
    Indicates whether the bill could be a One-off payment, Recurring
    payment, Postpaid, Pre-paid, etc
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
