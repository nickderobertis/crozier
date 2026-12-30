

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.meta import Meta
from ...types.time_series_response import TimeSeriesResponse


class GetAnalyticsAlertsTimeSeriesResponse(UniversalBaseModel):
    meta: typing.Optional[Meta] = None
    time_series: typing_extensions.Annotated[
        typing.Optional[TimeSeriesResponse], FieldMetadata(alias="timeSeries"), pydantic.Field(alias="timeSeries")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
