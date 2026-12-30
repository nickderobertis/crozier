

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.file_node_without_data import FileNodeWithoutData


class GetApiV2NamespacesNamespaceFilesPathResponseData(FileNodeWithoutData):
    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    (only with type != directory) base64 encoded string of the file content
    """

    children: typing.Optional[typing.List[FileNodeWithoutData]] = pydantic.Field(default=None)
    """
    list of files child nodes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
