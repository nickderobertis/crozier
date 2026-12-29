

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchApiV2NamespacesNamespaceSecretsSecretNameResponseData(UniversalBaseModel):
    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    base64 encoded string of the secret's data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
