

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DidResolutionMetadata(UniversalBaseModel):
    """
    [DID resolution metadata](https://www.w3.org/TR/did-core/#did-resolution-metadata)
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resolution error constant according to [DID spec registries](https://www.w3.org/TR/did-spec-registries/#error)
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(alias="errorMessage", description="Resolution error message"),
    ] = None
    """
    Resolution error message
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="The media type of the returned DID document"),
    ] = None
    """
    The media type of the returned DID document
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
