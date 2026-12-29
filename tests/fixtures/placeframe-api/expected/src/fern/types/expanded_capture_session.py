

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_session_read import CaptureSessionRead
from .expanded_reconstruction import ExpandedReconstruction


class ExpandedCaptureSession(UniversalBaseModel):
    capture_session: CaptureSessionRead
    reconstructions: typing.List[ExpandedReconstruction]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
