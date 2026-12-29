

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReportSummary(UniversalBaseModel):
    """
    A report without its body, for the list and the notification menu.

    The body is the whole point of a report and also all of its weight -- a
    gold-price report with ten citations is several kilobytes of markdown. The
    notification menu polls on a timer and shows five lines; sending it every
    body would make the badge the most expensive request in the app.
    """

    id: str
    automation_id: typing.Optional[str] = None
    title: str
    status: str
    read_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
