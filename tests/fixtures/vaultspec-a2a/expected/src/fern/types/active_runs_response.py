

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .active_run_record import ActiveRunRecord
from .active_runs_response_api_version import ActiveRunsResponseApiVersion
from .active_runs_response_state import ActiveRunsResponseState


class ActiveRunsResponse(UniversalBaseModel):
    """
    Bounded, non-authoritative run listing.

    ``state`` distinguishes the two readings deliberately. The default is the
    capped discovery projection of non-terminal runs - what the engine contract
    certified, unchanged. ``all`` is the history read over the paginated store,
    which is the only mode that can report a ``total``: discovery caps its answer
    by design and has no honest total to give.
    """

    api_version: typing.Optional[ActiveRunsResponseApiVersion] = None
    state: typing.Optional[ActiveRunsResponseState] = None
    runs: typing.Optional[typing.List[ActiveRunRecord]] = None
    truncated: typing.Optional[bool] = None
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
