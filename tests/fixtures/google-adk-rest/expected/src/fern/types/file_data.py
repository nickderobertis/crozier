

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FileData(UniversalBaseModel):
    """
    URI-based data.

    A FileData message contains a URI pointing to data of a specific media type.
    It is used to represent images, audio, and video stored in Google Cloud
    Storage.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="Optional. The display name of the file. Used to provide a label or filename to distinguish files. This field is only returned in `PromptMessage` for prompt management. It is used in the Gemini calls only when server side tools (`code_execution`, `google_search`, and `url_context`) are enabled. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. The display name of the file. Used to provide a label or filename to distinguish files. This field is only returned in `PromptMessage` for prompt management. It is used in the Gemini calls only when server side tools (`code_execution`, `google_search`, and `url_context`) are enabled. This field is not supported in Gemini API.
    """

    file_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileUri"),
        pydantic.Field(alias="fileUri", description="Required. The URI of the file in Google Cloud Storage."),
    ] = None
    """
    Required. The URI of the file in Google Cloud Storage.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="Required. The IANA standard MIME type of the source data."),
    ] = None
    """
    Required. The IANA standard MIME type of the source data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
