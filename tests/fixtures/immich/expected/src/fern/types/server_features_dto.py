

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerFeaturesDto(UniversalBaseModel):
    config_file: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="configFile"),
        pydantic.Field(alias="configFile", description="Whether config file is available"),
    ]
    """
    Whether config file is available
    """

    duplicate_detection: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="duplicateDetection"),
        pydantic.Field(alias="duplicateDetection", description="Whether duplicate detection is enabled"),
    ]
    """
    Whether duplicate detection is enabled
    """

    email: bool = pydantic.Field()
    """
    Whether email notifications are enabled
    """

    facial_recognition: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="facialRecognition"),
        pydantic.Field(alias="facialRecognition", description="Whether facial recognition is enabled"),
    ]
    """
    Whether facial recognition is enabled
    """

    import_faces: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="importFaces"),
        pydantic.Field(alias="importFaces", description="Whether face import is enabled"),
    ]
    """
    Whether face import is enabled
    """

    map_: typing_extensions.Annotated[
        bool, FieldMetadata(alias="map"), pydantic.Field(alias="map", description="Whether map feature is enabled")
    ]
    """
    Whether map feature is enabled
    """

    oauth: bool = pydantic.Field()
    """
    Whether OAuth is enabled
    """

    oauth_auto_launch: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="oauthAutoLaunch"),
        pydantic.Field(alias="oauthAutoLaunch", description="Whether OAuth auto-launch is enabled"),
    ]
    """
    Whether OAuth auto-launch is enabled
    """

    ocr: bool = pydantic.Field()
    """
    Whether OCR is enabled
    """

    password_login: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="passwordLogin"),
        pydantic.Field(alias="passwordLogin", description="Whether password login is enabled"),
    ]
    """
    Whether password login is enabled
    """

    realtime_transcoding: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="realtimeTranscoding"),
        pydantic.Field(alias="realtimeTranscoding", description="Whether real-time transcoding is enabled"),
    ]
    """
    Whether real-time transcoding is enabled
    """

    reverse_geocoding: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="reverseGeocoding"),
        pydantic.Field(alias="reverseGeocoding", description="Whether reverse geocoding is enabled"),
    ]
    """
    Whether reverse geocoding is enabled
    """

    search: bool = pydantic.Field()
    """
    Whether search is enabled
    """

    sidecar: bool = pydantic.Field()
    """
    Whether sidecar files are supported
    """

    smart_search: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="smartSearch"),
        pydantic.Field(alias="smartSearch", description="Whether smart search is enabled"),
    ]
    """
    Whether smart search is enabled
    """

    trash: bool = pydantic.Field()
    """
    Whether trash feature is enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
