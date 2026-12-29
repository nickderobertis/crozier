

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.file_node_without_data import FileNodeWithoutData


class PostApiV2NamespacesNamespaceFilesPathResponse(UniversalBaseModel):
    data: typing.Optional[FileNodeWithoutData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
