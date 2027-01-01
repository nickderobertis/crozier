

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConnectorConfigConnectionSettings(UniversalBaseModel):
    """
    The connection and throttling settings.
    """

    max_connections: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxConnections"),
        pydantic.Field(
            alias="maxConnections", description="The maximal amount of concurrent connector instances to use."
        ),
    ] = None
    """
    The maximal amount of concurrent connector instances to use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
