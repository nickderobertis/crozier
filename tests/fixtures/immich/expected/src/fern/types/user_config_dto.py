

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_config_f_fmpeg_dto import UserConfigFFmpegDto
from .user_config_image_dto import UserConfigImageDto
from .user_config_machine_learning_dto import UserConfigMachineLearningDto
from .user_config_map_dto import UserConfigMapDto
from .user_config_o_auth_dto import UserConfigOAuthDto
from .user_config_password_login_dto import UserConfigPasswordLoginDto
from .user_config_reverse_geocoding_dto import UserConfigReverseGeocodingDto
from .user_config_server_dto import UserConfigServerDto
from .user_config_theme_dto import UserConfigThemeDto
from .user_config_trash_dto import UserConfigTrashDto
from .user_config_user_dto import UserConfigUserDto


class UserConfigDto(UniversalBaseModel):
    """
    Configuration properties that are visible to a logged user
    """

    ffmpeg: UserConfigFFmpegDto
    image: UserConfigImageDto
    machine_learning: typing_extensions.Annotated[
        UserConfigMachineLearningDto, FieldMetadata(alias="machineLearning"), pydantic.Field(alias="machineLearning")
    ]
    map_: typing_extensions.Annotated[UserConfigMapDto, FieldMetadata(alias="map"), pydantic.Field(alias="map")]
    oauth: UserConfigOAuthDto
    password_login: typing_extensions.Annotated[
        UserConfigPasswordLoginDto, FieldMetadata(alias="passwordLogin"), pydantic.Field(alias="passwordLogin")
    ]
    reverse_geocoding: typing_extensions.Annotated[
        UserConfigReverseGeocodingDto, FieldMetadata(alias="reverseGeocoding"), pydantic.Field(alias="reverseGeocoding")
    ]
    server: UserConfigServerDto
    theme: UserConfigThemeDto
    trash: UserConfigTrashDto
    user: UserConfigUserDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
