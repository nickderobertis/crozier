

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_secrets_output_provider_tokens_value_value import UserSecretsOutputProviderTokensValueValue


class UserSecretsOutput(UniversalBaseModel):
    provider_tokens: typing.Optional[typing.Dict[str, typing.Dict[str, UserSecretsOutputProviderTokensValueValue]]] = (
        None
    )
    custom_secrets: typing.Optional[typing.Dict[str, str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
