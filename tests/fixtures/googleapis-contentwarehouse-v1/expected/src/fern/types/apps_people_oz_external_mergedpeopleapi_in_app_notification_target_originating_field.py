

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_in_app_notification_target_originating_field_field_type import (
    AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingFieldFieldType,
)


class AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingField(UniversalBaseModel):
    """
    Info for identifying the specific field in this person that lets the requester send them notifications. These are typically fields added to a contact (e.g., email). There will not always be in originating field, typically in the case that whatever permits the requester to see this target info is not something that can be used on its own for contacting this person.
    """

    field_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fieldIndex"),
        pydantic.Field(alias="fieldIndex", description="The index of the relevant field in the merged person"),
    ] = None
    """
    The index of the relevant field in the merged person
    """

    field_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetOriginatingFieldFieldType],
        FieldMetadata(alias="fieldType"),
        pydantic.Field(alias="fieldType"),
    ] = None
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value of the origin field
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
