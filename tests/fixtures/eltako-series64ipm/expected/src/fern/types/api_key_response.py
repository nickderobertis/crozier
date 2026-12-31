

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApiKeyResponse(UniversalBaseModel):
    """
    API key that is needed for any other endpoint authentification.
    """

    api_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiKey"), pydantic.Field(alias="apiKey", description="API key")
    ] = None
    """
    API key
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
