

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .application_capabilities import ApplicationCapabilities
from .application_type import ApplicationType


class CompatibleApplication(UniversalBaseModel):
    application_id: str = pydantic.Field()
    """
    The catalog ID of the compatible application.
    """

    name: str = pydantic.Field()
    """
    Display name of the application.
    """

    brand: typing.Optional[str] = pydantic.Field(default=None)
    """
    Brand of the application.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the application.
    """

    logo_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the application's logo.
    """

    type: ApplicationType
    compatible_capabilities: ApplicationCapabilities

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
