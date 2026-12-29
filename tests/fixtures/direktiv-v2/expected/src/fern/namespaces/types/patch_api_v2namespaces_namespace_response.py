

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .patch_api_v2namespaces_namespace_response_data import PatchApiV2NamespacesNamespaceResponseData


class PatchApiV2NamespacesNamespaceResponse(UniversalBaseModel):
    data: typing.Optional[PatchApiV2NamespacesNamespaceResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
