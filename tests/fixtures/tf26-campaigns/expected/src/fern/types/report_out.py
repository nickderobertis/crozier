

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReportOut(UniversalBaseModel):
    """
    One report. `body` is markdown, rendered by the chat answer renderer.
    """

    id: str
    automation_id: typing.Optional[str] = None
    title: str
    body: str
    citations: typing.List[typing.Dict[str, typing.Any]]
    status: str
    error: str
    read_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
