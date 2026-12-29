

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_authentication_possession_factor_type import (
    AeDebtorIndicatorsAuthenticationPossessionFactorType,
)


class AeDebtorIndicatorsAuthenticationPossessionFactor(UniversalBaseModel):
    """
    The User's possession, that only the User possesses
    """

    is_used: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsUsed"), pydantic.Field(alias="IsUsed")
    ] = None
    type: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationPossessionFactorType],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
