

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsCredsResponse(UniversalBaseModel):
    creds_base64: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="credsBase64"),
        pydantic.Field(alias="credsBase64", description="NATS credentials file content encoded as base64"),
    ] = None
    """
    NATS credentials file content encoded as base64
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
