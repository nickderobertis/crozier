

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SessionMetadata(UniversalBaseModel):
    app_url: typing_extensions.Annotated[str, FieldMetadata(alias="appUrl"), pydantic.Field(alias="appUrl")]
    app_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appName"), pydantic.Field(alias="appName")
    ] = None
    app_description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appDescription"), pydantic.Field(alias="appDescription")
    ] = None
    app_icon: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appIcon"), pydantic.Field(alias="appIcon")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
