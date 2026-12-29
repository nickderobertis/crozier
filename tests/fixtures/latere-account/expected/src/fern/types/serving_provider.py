

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .serving_provider_retention import ServingProviderRetention


class ServingProvider(UniversalBaseModel):
    countries: typing.List[str] = pydantic.Field()
    """
    The countries the provider states it runs in, as ISO 3166-1 alpha-2 codes. Empty when it states none.
    """

    provider: str = pydantic.Field()
    """
    The provider's name.
    """

    retention: ServingProviderRetention = pydantic.Field()
    """
    `none` when every endpoint of this provider for the model keeps nothing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
