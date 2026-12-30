

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_api_v2namespaces_namespace_secrets_response_data import PostApiV2NamespacesNamespaceSecretsResponseData


class PostApiV2NamespacesNamespaceSecretsResponse(UniversalBaseModel):
    data: typing.Optional[PostApiV2NamespacesNamespaceSecretsResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
