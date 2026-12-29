

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cash import Cash
from .flex_currency_summary import FlexCurrencySummary
from .margin_account import MarginAccount


class Accounts(UniversalBaseModel):
    cash: typing.Optional[Cash] = None
    flex: typing.Optional[FlexCurrencySummary] = None
    additional_properties: typing_extensions.Annotated[
        typing.Optional[MarginAccount],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(alias="additionalProperties"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
