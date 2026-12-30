

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_overview_started_status import TableOverviewStartedStatus


class TableOverviewStarted(UniversalBaseModel):
    """
    The answer to "please write one": it is being written.
    """

    status: TableOverviewStartedStatus = pydantic.Field()
    """
    `already_running` means another reader asked first and the same row will answer both. Either way the client polls the GET.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
