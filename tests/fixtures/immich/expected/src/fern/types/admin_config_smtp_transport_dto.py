

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigSmtpTransportDto(UniversalBaseModel):
    host: str = pydantic.Field()
    """
    SMTP server hostname
    """

    ignore_cert: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="ignoreCert"),
        pydantic.Field(alias="ignoreCert", description="Whether to ignore SSL certificate errors"),
    ]
    """
    Whether to ignore SSL certificate errors
    """

    password: str = pydantic.Field()
    """
    SMTP password
    """

    port: int = pydantic.Field()
    """
    SMTP server port
    """

    secure: bool = pydantic.Field()
    """
    Whether to use secure connection (TLS/SSL)
    """

    username: str = pydantic.Field()
    """
    SMTP username
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
