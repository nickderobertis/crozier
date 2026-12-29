

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PublicConfigServerDto(UniversalBaseModel):
    login_page_message: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="loginPageMessage"),
        pydantic.Field(alias="loginPageMessage", description="Login page message"),
    ]
    """
    Login page message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
