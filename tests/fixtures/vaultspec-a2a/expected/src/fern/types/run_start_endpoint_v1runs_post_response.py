

import typing

from .run_commit_response import RunCommitResponse
from .run_prepare_response import RunPrepareResponse
from .run_release_response import RunReleaseResponse
from .run_start_response import RunStartResponse

RunStartEndpointV1RunsPostResponse = typing.Union[
    RunStartResponse, RunPrepareResponse, RunCommitResponse, RunReleaseResponse
]
