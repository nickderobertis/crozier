

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset
from .web_application_properties import WebApplicationProperties


class WebApplicationAsset(Asset):
    web_application: typing_extensions.Annotated[
        typing.Optional[WebApplicationProperties],
        FieldMetadata(alias="webApplication"),
        pydantic.Field(alias="webApplication"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
