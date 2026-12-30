

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AeRiskDestinationDeliveryAddressRecipientName(UniversalBaseModel):
    """
    The name of the recipient of the goods, whether an individual or a corporation.
    """

    en: typing.Optional[str] = pydantic.Field(default=None)
    """
    English value of the string
    """

    ar: typing.Optional[str] = pydantic.Field(default=None)
    """
    Arabic value of the string
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
