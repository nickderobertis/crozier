

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigMapDto(UniversalBaseModel):
    dark_style: typing_extensions.Annotated[
        str, FieldMetadata(alias="darkStyle"), pydantic.Field(alias="darkStyle", description="Dark map style URL")
    ]
    """
    Dark map style URL
    """

    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    light_style: typing_extensions.Annotated[
        str, FieldMetadata(alias="lightStyle"), pydantic.Field(alias="lightStyle", description="Light map style URL")
    ]
    """
    Light map style URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
