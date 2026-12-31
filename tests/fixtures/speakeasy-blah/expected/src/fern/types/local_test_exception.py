

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .global_test_exception import GlobalTestException


class LocalTestException(GlobalTestException):
    """
    To test specific local exceptions.
    """

    secret_message_for_endpoint: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="SecretMessageForEndpoint"),
        pydantic.Field(alias="SecretMessageForEndpoint", description="Represents the specific endpoint info"),
    ]
    """
    Represents the specific endpoint info
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
