

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .maximum_cards_exceeded_error_embedded_errors_item import MaximumCardsExceededErrorEmbeddedErrorsItem


class MaximumCardsExceededErrorEmbedded(UniversalBaseModel):
    errors: typing.List[MaximumCardsExceededErrorEmbeddedErrorsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
