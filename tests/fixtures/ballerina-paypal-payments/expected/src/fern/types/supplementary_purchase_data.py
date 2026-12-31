

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SupplementaryPurchaseData(UniversalBaseModel):
    """
    The capture identification-related fields. Includes the invoice ID, custom ID, note to payer, and soft descriptor.
    """

    invoice_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.
    """

    note_to_payer: typing.Optional[str] = pydantic.Field(default=None)
    """
    An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
