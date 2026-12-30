

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .nlp_semantic_parsing_models_media_cast_device_annotation_cast_device_source import (
    NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceSource,
)
from .nlp_semantic_parsing_models_media_cast_device_annotation_cast_device_type import (
    NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType,
)
from .nlp_semantic_parsing_models_media_quantification import NlpSemanticParsingModelsMediaQuantification


class NlpSemanticParsingModelsMediaCastDeviceAnnotation(UniversalBaseModel):
    """
    Media device. Like, Chromecast, TV or Chirp. When emitted from the cast_device domain, you should expect it to be one of 3 different forms: 1) Personal Device: The annotation comes from a device we found in the user's home. device_id and name should be set, cast_device_type is set if device type is mentioned in query. e.g. "Dima's Pineapple Chirp" device_id: FOOBAR name: "Dima's Pineapple" cast_device_type: CHIRP 2) Common Device Name: The annotation comes from a model of the common names of user's device. name and cast_device_type should be set but device_id will not be. cast_device_type can be UNKNOWN. e.g. "John's Living Room" name: "John's Living Room" cast_device_type: UNKNOWN 3) Device Type: The annotation comes from a model of common cast device types. Only cast_device_type will be set. e.g. "TV" or "chromecast" cast_device_type: CHROMECAST Next ID: 9
    """

    cast_device_source: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceSource],
        FieldMetadata(alias="castDeviceSource"),
        pydantic.Field(alias="castDeviceSource"),
    ] = None
    cast_device_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType],
        FieldMetadata(alias="castDeviceType"),
        pydantic.Field(
            alias="castDeviceType",
            description="This field is populated when the user says [play X on $cast_device] and we know the type of $cast_device but cannot identify the exact device.",
        ),
    ] = None
    """
    This field is populated when the user says [play X on $cast_device] and we know the type of $cast_device but cannot identify the exact device.
    """

    creation_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creationTimestampMs"),
        pydantic.Field(
            alias="creationTimestampMs",
            description="The timestamp that the device is linked with the user in milliseconds. This is inherited from the corresponding assistant DeviceSettings as is.",
        ),
    ] = None
    """
    The timestamp that the device is linked with the user in milliseconds. This is inherited from the corresponding assistant DeviceSettings as is.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="DEPRECATED: Please use device_identifier instead."),
    ] = None
    """
    DEPRECATED: Please use device_identifier instead.
    """

    device_identifier: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceIdentifier"),
        pydantic.Field(
            alias="deviceIdentifier",
            description="The identification of the device. This field is populated when the user says [play X on $device_name] and $device_name matches one of the devices linked to user's account. } oneof Media Device",
        ),
    ] = None
    """
    The identification of the device. This field is populated when the user says [play X on $device_name] and $device_name matches one of the devices linked to user's account. } oneof Media Device
    """

    name: typing.Optional[str] = None
    quantification: typing.Optional[NlpSemanticParsingModelsMediaQuantification] = pydantic.Field(default=None)
    """
    This field is populated when the user metioned quantification in the query. E.g., "2" or "all".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
