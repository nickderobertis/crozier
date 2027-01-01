

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RuntimeCreateDealRequestProvider(UniversalBaseModel):
    """
    Provider reference. Supply at least one of `provider_id` or `provider_url`.
    """

    provider_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provider node ID. Required if `provider_url` is omitted.
    """

    provider_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Direct URL of the provider's provider-port API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
