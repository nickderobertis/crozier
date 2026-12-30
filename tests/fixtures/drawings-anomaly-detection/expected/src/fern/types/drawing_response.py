

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DrawingResponse(UniversalBaseModel):
    """
    Response model for drawing information.
    """

    age_years: float
    drawing_tool: typing.Optional[str] = None
    expert_label: typing.Optional[str] = None
    filename: str
    id: int
    prompt: typing.Optional[str] = None
    subject: typing.Optional[str] = None
    upload_timestamp: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
