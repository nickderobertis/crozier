

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_config_o_auth_dto import PublicConfigOAuthDto
from .public_config_password_login_dto import PublicConfigPasswordLoginDto
from .public_config_server_dto import PublicConfigServerDto
from .public_config_theme_dto import PublicConfigThemeDto


class PublicConfigDto(UniversalBaseModel):
    """
    Configuration properties that are visible to everyone
    """

    oauth: PublicConfigOAuthDto
    password_login: typing_extensions.Annotated[
        PublicConfigPasswordLoginDto, FieldMetadata(alias="passwordLogin"), pydantic.Field(alias="passwordLogin")
    ]
    server: PublicConfigServerDto
    theme: PublicConfigThemeDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
