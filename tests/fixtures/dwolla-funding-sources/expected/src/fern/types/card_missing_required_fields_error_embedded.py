

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .card_missing_required_fields_error_embedded_errors_item import CardMissingRequiredFieldsErrorEmbeddedErrorsItem


class CardMissingRequiredFieldsErrorEmbedded(UniversalBaseModel):
    errors: typing.List[CardMissingRequiredFieldsErrorEmbeddedErrorsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
