

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drive_follow_up_restrict import DriveFollowUpRestrict
from .drive_location_restrict import DriveLocationRestrict
from .drive_mime_type_restrict import DriveMimeTypeRestrict
from .drive_time_span_restrict import DriveTimeSpanRestrict


class RestrictItem(UniversalBaseModel):
    """
    Information relevant only to a restrict entry. NextId: 12
    """

    drive_follow_up_restrict: typing_extensions.Annotated[
        typing.Optional[DriveFollowUpRestrict],
        FieldMetadata(alias="driveFollowUpRestrict"),
        pydantic.Field(alias="driveFollowUpRestrict"),
    ] = None
    drive_location_restrict: typing_extensions.Annotated[
        typing.Optional[DriveLocationRestrict],
        FieldMetadata(alias="driveLocationRestrict"),
        pydantic.Field(alias="driveLocationRestrict"),
    ] = None
    drive_mime_type_restrict: typing_extensions.Annotated[
        typing.Optional[DriveMimeTypeRestrict],
        FieldMetadata(alias="driveMimeTypeRestrict"),
        pydantic.Field(alias="driveMimeTypeRestrict", description="Drive Types."),
    ] = None
    """
    Drive Types.
    """

    drive_time_span_restrict: typing_extensions.Annotated[
        typing.Optional[DriveTimeSpanRestrict],
        FieldMetadata(alias="driveTimeSpanRestrict"),
        pydantic.Field(alias="driveTimeSpanRestrict"),
    ] = None
    search_operator: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchOperator"),
        pydantic.Field(
            alias="searchOperator", description='The search restrict (e.g. "after:2017-09-11 before:2017-09-12").'
        ),
    ] = None
    """
    The search restrict (e.g. "after:2017-09-11 before:2017-09-12").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
