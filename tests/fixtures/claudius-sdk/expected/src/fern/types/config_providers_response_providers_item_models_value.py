

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_providers_response_providers_item_models_value_capabilities import (
    ConfigProvidersResponseProvidersItemModelsValueCapabilities,
)
from .config_providers_response_providers_item_models_value_cost import (
    ConfigProvidersResponseProvidersItemModelsValueCost,
)
from .config_providers_response_providers_item_models_value_limit import (
    ConfigProvidersResponseProvidersItemModelsValueLimit,
)
from .config_providers_response_providers_item_models_value_status import (
    ConfigProvidersResponseProvidersItemModelsValueStatus,
)


class ConfigProvidersResponseProvidersItemModelsValue(UniversalBaseModel):
    id: str
    provider_id: typing_extensions.Annotated[str, FieldMetadata(alias="providerID"), pydantic.Field(alias="providerID")]
    name: str
    description: typing.Optional[str] = None
    family: typing.Optional[str] = None
    capabilities: ConfigProvidersResponseProvidersItemModelsValueCapabilities
    cost: ConfigProvidersResponseProvidersItemModelsValueCost
    limit: ConfigProvidersResponseProvidersItemModelsValueLimit
    status: ConfigProvidersResponseProvidersItemModelsValueStatus
    options: typing.Dict[str, typing.Any]
    headers: typing.Dict[str, str]
    release_date: str
    variants: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
