

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostImageUploadUrlResponseHeaders(UniversalBaseModel):
    """
    Array of allowed content-types.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="Content-Type"),
        pydantic.Field(alias="Content-Type", description="Array of allowed content-types"),
    ] = None
    """
    Array of allowed content-types
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
