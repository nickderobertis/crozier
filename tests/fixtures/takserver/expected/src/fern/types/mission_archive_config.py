

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MissionArchiveConfig(UniversalBaseModel):
    cron_expression: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cronExpression"), pydantic.Field(alias="cronExpression")
    ] = None
    archive_mission_by_no_content_activity: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="archiveMissionByNoContentActivity"),
        pydantic.Field(alias="archiveMissionByNoContentActivity"),
    ] = None
    archive_mission_by_no_subscription_activity: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="archiveMissionByNoSubscriptionActivity"),
        pydantic.Field(alias="archiveMissionByNoSubscriptionActivity"),
    ] = None
    time_to_archive_after_no_activity_days: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeToArchiveAfterNoActivityDays"),
        pydantic.Field(alias="timeToArchiveAfterNoActivityDays"),
    ] = None
    remove_from_archive_after_days: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="removeFromArchiveAfterDays"),
        pydantic.Field(alias="removeFromArchiveAfterDays"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
