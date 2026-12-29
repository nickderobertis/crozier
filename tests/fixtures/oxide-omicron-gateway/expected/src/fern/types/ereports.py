

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ereport import Ereport
from .ereporter_restart_uuid import EreporterRestartUuid


class Ereports(UniversalBaseModel):
    """
    A tranche of ereports received from a reporter.
    """

    items: typing.List[Ereport] = pydantic.Field()
    """
    list of items on this page of results
    """

    next_page: typing.Optional[str] = pydantic.Field(default=None)
    """
    token used to fetch the next page of results (if any)
    """

    restart_id: EreporterRestartUuid = pydantic.Field()
    """
    The reporter's current restart ID.
    
    If this is not equal to the current known restart ID, then the reporter has restarted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
