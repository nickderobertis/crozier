

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_payment_pii_initiation import AePaymentPiiInitiation
from .ae_risk import AeRisk


class AePaymentPii(UniversalBaseModel):
    """
    Elements of Personal Identifiable Information data
    """

    initiation: typing_extensions.Annotated[
        typing.Optional[AePaymentPiiInitiation],
        FieldMetadata(alias="Initiation"),
        pydantic.Field(
            alias="Initiation",
            description="The Initiation payload is sent by the initiating party to the LFI. It is used to request movement of funds from the debtor account to a creditor.",
        ),
    ] = None
    """
    The Initiation payload is sent by the initiating party to the LFI. It is used to request movement of funds from the debtor account to a creditor.
    """

    risk: typing_extensions.Annotated[
        typing.Optional[AeRisk], FieldMetadata(alias="Risk"), pydantic.Field(alias="Risk")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
