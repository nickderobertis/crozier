

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PublicConfigOAuthDto(UniversalBaseModel):
    auto_launch: typing_extensions.Annotated[
        bool, FieldMetadata(alias="autoLaunch"), pydantic.Field(alias="autoLaunch", description="Auto launch")
    ]
    """
    Auto launch
    """

    button_text: typing_extensions.Annotated[
        str, FieldMetadata(alias="buttonText"), pydantic.Field(alias="buttonText", description="Button text")
    ]
    """
    Button text
    """

    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
