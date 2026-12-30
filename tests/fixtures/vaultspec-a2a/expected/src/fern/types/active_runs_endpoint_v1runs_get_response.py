

import typing

from .active_runs_response import ActiveRunsResponse
from .run_summaries_response import RunSummariesResponse

ActiveRunsEndpointV1RunsGetResponse = typing.Union[ActiveRunsResponse, RunSummariesResponse]
