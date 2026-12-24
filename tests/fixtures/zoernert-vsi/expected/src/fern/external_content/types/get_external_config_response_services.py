

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_external_config_response_services_web_browser import GetExternalConfigResponseServicesWebBrowser
from .get_external_config_response_services_web_search import GetExternalConfigResponseServicesWebSearch


class GetExternalConfigResponseServices(UniversalBaseModel):
    web_search: typing_extensions.Annotated[
        typing.Optional[GetExternalConfigResponseServicesWebSearch],
        FieldMetadata(alias="webSearch"),
        pydantic.Field(alias="webSearch"),
    ] = None
    web_browser: typing_extensions.Annotated[
        typing.Optional[GetExternalConfigResponseServicesWebBrowser],
        FieldMetadata(alias="webBrowser"),
        pydantic.Field(alias="webBrowser"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
