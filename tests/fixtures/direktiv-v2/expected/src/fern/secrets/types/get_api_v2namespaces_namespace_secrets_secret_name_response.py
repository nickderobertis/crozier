

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2namespaces_namespace_secrets_secret_name_response_data import (
    GetApiV2NamespacesNamespaceSecretsSecretNameResponseData,
)


class GetApiV2NamespacesNamespaceSecretsSecretNameResponse(UniversalBaseModel):
    data: typing.Optional[GetApiV2NamespacesNamespaceSecretsSecretNameResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
