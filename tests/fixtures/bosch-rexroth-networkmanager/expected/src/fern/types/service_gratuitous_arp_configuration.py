

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServiceGratuitousArpConfiguration(UniversalBaseModel):
    interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Gratuitous arp message interval in seconds
    """

    on_startup: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="onStartup"),
        pydantic.Field(alias="onStartup", description="Send gratuitous arp messages on startup"),
    ] = None
    """
    Send gratuitous arp messages on startup
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of gratuitous arp messages, only positive values are valid, otherwide default is used
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
