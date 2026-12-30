

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency


class AeServiceInitiationSingleInstantPayment(UniversalBaseModel):
    """
    A single immediate payment consent that MUST be used for a single payment which will be initiated immediately after User authorization at the LFI.
    """

    amount: typing_extensions.Annotated[
        AeAmountAndCurrency, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
