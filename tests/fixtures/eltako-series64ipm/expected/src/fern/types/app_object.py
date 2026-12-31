

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .app_link_object import AppLinkObject


class AppObject(UniversalBaseModel):
    """
    Preferred app to use this device with
    """

    download_urls: typing_extensions.Annotated[
        typing.Optional[AppLinkObject], FieldMetadata(alias="downloadUrls"), pydantic.Field(alias="downloadUrls")
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the app
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
