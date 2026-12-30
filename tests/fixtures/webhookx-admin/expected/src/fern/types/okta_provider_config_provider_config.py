

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OktaProviderConfigProviderConfig(UniversalBaseModel):
    authentication_field: str = pydantic.Field()
    """
    Okta Event Hooks authentication field.
    """

    authentication_secret: str = pydantic.Field()
    """
    Okta Event Hooks authentication secret.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
