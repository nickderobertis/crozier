

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_providers_response_providers_item_models_value_capabilities_interleaved_field_field import (
    ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedFieldField,
)


class ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedField(UniversalBaseModel):
    field: ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedFieldField

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
