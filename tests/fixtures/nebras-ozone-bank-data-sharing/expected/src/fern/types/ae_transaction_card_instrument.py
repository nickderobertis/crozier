

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_transaction_card_instrument_card_scheme_name import AeTransactionCardInstrumentCardSchemeName
from .ae_transaction_card_instrument_instrument_type import AeTransactionCardInstrumentInstrumentType


class AeTransactionCardInstrument(UniversalBaseModel):
    """
    Set of elements to describe the card instrument used in the transaction.
    """

    card_scheme_name: typing_extensions.Annotated[
        AeTransactionCardInstrumentCardSchemeName,
        FieldMetadata(alias="cardSchemeName"),
        pydantic.Field(alias="cardSchemeName", description="Name of the card scheme."),
    ]
    """
    Name of the card scheme.
    """

    instrument_type: typing_extensions.Annotated[
        AeTransactionCardInstrumentInstrumentType,
        FieldMetadata(alias="instrumentType"),
        pydantic.Field(alias="instrumentType", description="The card instrument type."),
    ]
    """
    The card instrument type.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the cardholder using the card instrument.
    """

    identification: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identification assigned by an institution to identify the card instrument used in the transaction. This identification is known by the account owner, and MUST be masked.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
