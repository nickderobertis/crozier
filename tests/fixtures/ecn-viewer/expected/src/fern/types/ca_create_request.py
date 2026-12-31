

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ca_create_request_type import CaCreateRequestType


class CaCreateRequest(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Name of the CA
    """

    subject: str = pydantic.Field()
    """
    Subject of the CA (CN)
    """

    expiration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Expiration time in milliseconds
    """

    type: CaCreateRequestType = pydantic.Field()
    """
    Type of CA
    """

    secret_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secretName"),
        pydantic.Field(alias="secretName", description="Name of the secret (required for direct type)"),
    ] = None
    """
    Name of the secret (required for direct type)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
