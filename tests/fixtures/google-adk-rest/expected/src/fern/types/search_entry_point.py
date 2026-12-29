

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchEntryPoint(UniversalBaseModel):
    """
    The entry point used to search for grounding sources.
    """

    rendered_content: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderedContent"),
        pydantic.Field(
            alias="renderedContent",
            description="Optional. Web content snippet that can be embedded in a web page\n      or an app webview.",
        ),
    ] = None
    """
    Optional. Web content snippet that can be embedded in a web page
          or an app webview.
    """

    sdk_blob: typing_extensions.Annotated[
        typing.Optional[bytes],
        FieldMetadata(alias="sdkBlob"),
        pydantic.Field(alias="sdkBlob", description="Optional. JSON representing array of tuples."),
    ] = None
    """
    Optional. JSON representing array of tuples.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
