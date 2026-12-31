

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApplicationKeyReGenerateResponse(UniversalBaseModel):
    consumer_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="consumerKey"),
        pydantic.Field(
            alias="consumerKey",
            description="The consumer key associated with the application, used to indetify the client",
        ),
    ] = None
    """
    The consumer key associated with the application, used to indetify the client
    """

    consumer_secret: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="consumerSecret"),
        pydantic.Field(
            alias="consumerSecret",
            description="The client secret that is used to authenticate the client with the authentication server",
        ),
    ] = None
    """
    The client secret that is used to authenticate the client with the authentication server
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
