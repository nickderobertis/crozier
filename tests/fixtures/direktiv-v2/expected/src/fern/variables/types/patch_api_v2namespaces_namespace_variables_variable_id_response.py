

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .patch_api_v2namespaces_namespace_variables_variable_id_response_data import (
    PatchApiV2NamespacesNamespaceVariablesVariableIdResponseData,
)


class PatchApiV2NamespacesNamespaceVariablesVariableIdResponse(UniversalBaseModel):
    data: typing.Optional[PatchApiV2NamespacesNamespaceVariablesVariableIdResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
