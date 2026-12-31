

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FinanceUpcomingRecurringTransactionsResponse(UniversalBaseModel):
    upcoming_transactions: typing_extensions.Annotated[
        typing.List[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="upcomingTransactions"),
        pydantic.Field(alias="upcomingTransactions"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
