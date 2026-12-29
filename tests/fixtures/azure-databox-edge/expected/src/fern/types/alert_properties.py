

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_error_details import AlertErrorDetails
from .alert_properties_severity import AlertPropertiesSeverity


class AlertProperties(UniversalBaseModel):
    """
    Properties of alert.
    """

    alert_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="alertType"),
        pydantic.Field(alias="alertType", description="Alert type."),
    ] = None
    """
    Alert type.
    """

    appeared_at_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="appearedAtDateTime"),
        pydantic.Field(alias="appearedAtDateTime", description="UTC time when the alert appeared."),
    ] = None
    """
    UTC time when the alert appeared.
    """

    detailed_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="detailedInformation"),
        pydantic.Field(alias="detailedInformation", description="Alert details."),
    ] = None
    """
    Alert details.
    """

    error_details: typing_extensions.Annotated[
        typing.Optional[AlertErrorDetails], FieldMetadata(alias="errorDetails"), pydantic.Field(alias="errorDetails")
    ] = None
    recommendation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Alert recommendation.
    """

    severity: typing.Optional[AlertPropertiesSeverity] = pydantic.Field(default=None)
    """
    Severity of the alert.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Alert title.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
