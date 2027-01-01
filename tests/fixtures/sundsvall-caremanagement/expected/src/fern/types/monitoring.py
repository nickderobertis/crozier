

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .monitoring_source import MonitoringSource


class Monitoring(UniversalBaseModel):
    """
    A financial assistance monitoring (date-bound watch/reminder) on an errand.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The monitoring id
    """

    source: typing.Optional[MonitoringSource] = pydantic.Field(default=None)
    """
    Provenance: CASEWORKER for one authored in Draken (RPA mirrors it onto the person in Lifecare), LIFECARE for one read out of Lifecare by RPA and surfaced here on the errand.
    """

    lifecare_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lifecareId"),
        pydantic.Field(
            alias="lifecareId",
            description="The monitoring's id in Lifecare once it exists there — null until RPA has mirrored a caseworker-authored monitoring; always set for a LIFECARE-sourced one.",
        ),
    ] = None
    """
    The monitoring's id in Lifecare once it exists there — null until RPA has mirrored a caseworker-authored monitoring; always set for a LIFECARE-sourced one.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short headline for the monitoring
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text details of what to watch for
    """

    start_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="startDate"),
        pydantic.Field(alias="startDate", description="When the watch becomes relevant (monitoringsdatum)"),
    ] = None
    """
    When the watch becomes relevant (monitoringsdatum)
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="endDate"),
        pydantic.Field(alias="endDate", description="When the watch ends — open-ended when omitted"),
    ] = None
    """
    When the watch ends — open-ended when omitted
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="The caseworker who created the monitoring"),
    ] = None
    """
    The caseworker who created the monitoring
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the monitoring was created
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the monitoring was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
