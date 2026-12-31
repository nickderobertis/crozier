

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_secret_without_value_model import CustomSecretWithoutValueModel


class GetCustomSecrets(UniversalBaseModel):
    """
    Custom secrets names
    """

    custom_secrets: typing.Optional[typing.List[CustomSecretWithoutValueModel]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
