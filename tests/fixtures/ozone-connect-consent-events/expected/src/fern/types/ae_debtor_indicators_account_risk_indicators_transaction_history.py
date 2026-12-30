

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsAccountRiskIndicatorsTransactionHistory(UniversalBaseModel):
    last_day: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="LastDay"),
        pydantic.Field(alias="LastDay", description="Total transactions made by the account in the last 24 hours"),
    ] = None
    """
    Total transactions made by the account in the last 24 hours
    """

    last_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="LastYear"),
        pydantic.Field(alias="LastYear", description="Total transactions made by the account in the past year"),
    ] = None
    """
    Total transactions made by the account in the past year
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
