

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bandwidth_schedule import BandwidthSchedule


class BandwidthSchedulesList(UniversalBaseModel):
    """
    The collection of bandwidth schedules.
    """

    next_link: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextLink"),
        pydantic.Field(alias="nextLink", description="Link to the next set of results."),
    ] = None
    """
    Link to the next set of results.
    """

    value: typing.Optional[typing.List[BandwidthSchedule]] = pydantic.Field(default=None)
    """
    The list of bandwidth schedules.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
