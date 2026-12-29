

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_capture_sessions400response_extra import GetCaptureSessions400ResponseExtra


class GetCaptureSessions400Response(UniversalBaseModel):
    """
    Validation Exception
    """

    status_code: int
    detail: str
    extra: typing.Optional[GetCaptureSessions400ResponseExtra] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
