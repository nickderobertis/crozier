

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_time_series_query_dimension import AlertTimeSeriesQueryDimension
from .alert_time_series_query_time_unit import AlertTimeSeriesQueryTimeUnit


class AlertTimeSeriesQuery(UniversalBaseModel):
    dimension: typing.Optional[AlertTimeSeriesQueryDimension] = pydantic.Field(default=None)
    """
    The dimension to group by
    """

    time_unit: typing_extensions.Annotated[
        typing.Optional[AlertTimeSeriesQueryTimeUnit],
        FieldMetadata(alias="timeUnit"),
        pydantic.Field(alias="timeUnit", description="The time unit to group by"),
    ] = None
    """
    The time unit to group by
    """

    policy_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="policyId"),
        pydantic.Field(alias="policyId", description="Filter by policy ID"),
    ] = None
    """
    Filter by policy ID
    """

    filter_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="filterName"),
        pydantic.Field(alias="filterName", description="Filter by filter name"),
    ] = None
    """
    Filter by filter name
    """

    seen: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Filter by seen status
    """

    severity: typing.Optional[int] = pydantic.Field(default=None)
    """
    Filter by policy severity
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Filter alerts created after this time"),
    ] = None
    """
    Filter alerts created after this time
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="Filter alerts created before this time"),
    ] = None
    """
    Filter alerts created before this time
    """

    server_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="serverId"),
        pydantic.Field(alias="serverId", description="Filter by server ID"),
    ] = None
    """
    Filter by server ID
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="Filter by client ID"),
    ] = None
    """
    Filter by client ID
    """

    client_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientType"),
        pydantic.Field(alias="clientType", description="Filter by client type"),
    ] = None
    """
    Filter by client type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
