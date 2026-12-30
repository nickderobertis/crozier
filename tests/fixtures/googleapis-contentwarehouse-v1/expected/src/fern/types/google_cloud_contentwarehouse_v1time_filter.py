

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1time_filter_time_field import GoogleCloudContentwarehouseV1TimeFilterTimeField
from .google_type_interval import GoogleTypeInterval


class GoogleCloudContentwarehouseV1TimeFilter(UniversalBaseModel):
    """
    Filter on create timestamp or update timestamp of documents.
    """

    time_field: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1TimeFilterTimeField],
        FieldMetadata(alias="timeField"),
        pydantic.Field(
            alias="timeField",
            description="Specifies which time field to filter documents on. Defaults to TimeField.UPLOAD_TIME.",
        ),
    ] = None
    """
    Specifies which time field to filter documents on. Defaults to TimeField.UPLOAD_TIME.
    """

    time_range: typing_extensions.Annotated[
        typing.Optional[GoogleTypeInterval], FieldMetadata(alias="timeRange"), pydantic.Field(alias="timeRange")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
