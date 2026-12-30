

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .copley_source_type_list import CopleySourceTypeList
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .quality_actions_reminder_location_category_info import QualityActionsReminderLocationCategoryInfo
from .quality_actions_reminder_location_chain_info import QualityActionsReminderLocationChainInfo
from .quality_actions_reminder_location_custom_location_type import QualityActionsReminderLocationCustomLocationType
from .quality_actions_reminder_location_location_type import QualityActionsReminderLocationLocationType


class QualityActionsReminderLocation(UniversalBaseModel):
    """
    A representation of reminder-triggering locations. They may be specific, resolved locations, non-specific location groups, or personal aliases. Next id: 12
    """

    category_info: typing_extensions.Annotated[
        typing.Optional[QualityActionsReminderLocationCategoryInfo],
        FieldMetadata(alias="categoryInfo"),
        pydantic.Field(alias="categoryInfo"),
    ] = None
    chain_info: typing_extensions.Annotated[
        typing.Optional[QualityActionsReminderLocationChainInfo],
        FieldMetadata(alias="chainInfo"),
        pydantic.Field(alias="chainInfo"),
    ] = None
    custom_location_type: typing_extensions.Annotated[
        typing.Optional[QualityActionsReminderLocationCustomLocationType],
        FieldMetadata(alias="customLocationType"),
        pydantic.Field(
            alias="customLocationType",
            description="Optional additional information about the types of the custom location. This field is not stored in backend, and is only used to plumb NLP information to fulfillment UI.",
        ),
    ] = None
    """
    Optional additional information about the types of the custom location. This field is not stored in backend, and is only used to plumb NLP information to fulfillment UI.
    """

    display_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayAddress"),
        pydantic.Field(
            alias="displayAddress",
            description='An address string that is suitable for displaying to the user in an application interface. It can be detailed, or brief. e.g. "80 Absolute Ave, Unit 1708, Mississauga, ON" e.g. "151 Charles Street West"',
        ),
    ] = None
    """
    An address string that is suitable for displaying to the user in an application interface. It can be detailed, or brief. e.g. "80 Absolute Ave, Unit 1708, Mississauga, ON" e.g. "151 Charles Street West"
    """

    geo_feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="geoFeatureId"),
        pydantic.Field(
            alias="geoFeatureId",
            description="Filled if location_type is CUSTOM and this is a resolved instance of a business (not for specific address locations).",
        ),
    ] = None
    """
    Filled if location_type is CUSTOM and this is a resolved instance of a business (not for specific address locations).
    """

    lat: typing.Optional[float] = None
    lng: typing.Optional[float] = None
    location_type: typing_extensions.Annotated[
        typing.Optional[QualityActionsReminderLocationLocationType],
        FieldMetadata(alias="locationType"),
        pydantic.Field(alias="locationType"),
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive name, e.g. "43rd st new york", a user-edited place name (e.g. "Gym"), or a reverse geocoded business name. This can be any string.
    """

    personal_location_metadata: typing_extensions.Annotated[
        typing.Optional[CopleySourceTypeList],
        FieldMetadata(alias="personalLocationMetadata"),
        pydantic.Field(
            alias="personalLocationMetadata", description="Deprecated in favor of Reminder.personal_reference_metadata."
        ),
    ] = None
    """
    Deprecated in favor of Reminder.personal_reference_metadata.
    """

    tts_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ttsAddress"),
        pydantic.Field(
            alias="ttsAddress",
            description="A localized, shortened version of the address, suitable for TTS. This originates in the LocationFrame.",
        ),
    ] = None
    """
    A localized, shortened version of the address, suitable for TTS. This originates in the LocationFrame.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
