

import typing

from ...types.folder_read_with_flows_output import FolderReadWithFlowsOutput
from ...types.folder_with_paginated_flows_output import FolderWithPaginatedFlowsOutput

ReadFolderRedirectApiV1FoldersFolderIdGetResponse = typing.Union[
    FolderWithPaginatedFlowsOutput, FolderReadWithFlowsOutput
]
