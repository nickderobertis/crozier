

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_release_response_api_version import RunReleaseResponseApiVersion
from .run_release_response_stage import RunReleaseResponseStage


class RunReleaseResponse(UniversalBaseModel):
    """
    Acknowledge explicit release of an uncommitted reservation.
    """

    api_version: typing.Optional[RunReleaseResponseApiVersion] = None
    stage: typing.Optional[RunReleaseResponseStage] = None
    reservation_id: str
    released: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
