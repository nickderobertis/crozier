

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GlobalTestException(UniversalBaseModel):
    """
    To test specific global exceptions.
    """

    server_message: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="ServerMessage"),
        pydantic.Field(alias="ServerMessage", description="Represents the server's exception message"),
    ]
    """
    Represents the server's exception message
    """

    server_code: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="ServerCode"),
        pydantic.Field(alias="ServerCode", description="Represents the server's error code"),
    ]
    """
    Represents the server's error code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
