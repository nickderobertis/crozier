

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .monitoring_request_source import MonitoringRequestSource


class MonitoringRequest(UniversalBaseModel):
    """
    Request to create or replace a financial assistance monitoring on an errand.
    """

    source: typing.Optional[MonitoringRequestSource] = pydantic.Field(default=None)
    """
    Provenance, defaults to CASEWORKER when omitted. RPA POSTs LIFECARE (with lifecareId) to surface a monitoring read out of Lifecare onto the errand.
    """

    lifecare_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lifecareId"),
        pydantic.Field(
            alias="lifecareId",
            description="The monitoring's id in Lifecare. Set by RPA when surfacing a LIFECARE-sourced monitoring (the idempotency key) or when stamping back the id of a mirrored caseworker monitoring.",
        ),
    ] = None
    """
    The monitoring's id in Lifecare. Set by RPA when surfacing a LIFECARE-sourced monitoring (the idempotency key) or when stamping back the id of a mirrored caseworker monitoring.
    """

    title: str = pydantic.Field()
    """
    Short headline for the monitoring
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text details of what to watch for
    """

    start_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="startDate"),
        pydantic.Field(alias="startDate", description="When the watch becomes relevant (monitoringsdatum)"),
    ]
    """
    When the watch becomes relevant (monitoringsdatum)
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="endDate"),
        pydantic.Field(
            alias="endDate",
            description="When the watch ends — open-ended when omitted. Must not be before the start date.",
        ),
    ] = None
    """
    When the watch ends — open-ended when omitted. Must not be before the start date.
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="The caseworker who created the monitoring"),
    ] = None
    """
    The caseworker who created the monitoring
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
