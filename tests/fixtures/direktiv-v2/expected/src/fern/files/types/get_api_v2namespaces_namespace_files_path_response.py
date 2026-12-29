

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2namespaces_namespace_files_path_response_data import GetApiV2NamespacesNamespaceFilesPathResponseData


class GetApiV2NamespacesNamespaceFilesPathResponse(UniversalBaseModel):
    data: typing.Optional[GetApiV2NamespacesNamespaceFilesPathResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
