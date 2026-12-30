

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigTemplateEmailsDto(UniversalBaseModel):
    album_invite_template: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="albumInviteTemplate"),
        pydantic.Field(alias="albumInviteTemplate", description="Album invite template"),
    ]
    """
    Album invite template
    """

    album_update_template: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="albumUpdateTemplate"),
        pydantic.Field(alias="albumUpdateTemplate", description="Album update template"),
    ]
    """
    Album update template
    """

    welcome_template: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="welcomeTemplate"),
        pydantic.Field(alias="welcomeTemplate", description="Welcome template"),
    ]
    """
    Welcome template
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
