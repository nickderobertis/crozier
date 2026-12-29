

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_api_v2namespaces_namespace_variables_response_data import PostApiV2NamespacesNamespaceVariablesResponseData


class PostApiV2NamespacesNamespaceVariablesResponse(UniversalBaseModel):
    data: typing.Optional[PostApiV2NamespacesNamespaceVariablesResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
