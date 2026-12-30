

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_provenance import GoogleCloudDocumentaiV1DocumentProvenance
from .google_cloud_documentai_v1document_text_anchor import GoogleCloudDocumentaiV1DocumentTextAnchor


class GoogleCloudDocumentaiV1DocumentTextChange(UniversalBaseModel):
    """
    This message is used for text changes aka. OCR corrections.
    """

    changed_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="changedText"),
        pydantic.Field(
            alias="changedText", description="The text that replaces the text identified in the `text_anchor`."
        ),
    ] = None
    """
    The text that replaces the text identified in the `text_anchor`.
    """

    provenance: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentProvenance]] = pydantic.Field(default=None)
    """
    The history of this annotation.
    """

    text_anchor: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentTextAnchor],
        FieldMetadata(alias="textAnchor"),
        pydantic.Field(
            alias="textAnchor",
            description="Provenance of the correction. Text anchor indexing into the Document.text. There can only be a single `TextAnchor.text_segments` element. If the start and end index of the text segment are the same, the text change is inserted before that index.",
        ),
    ] = None
    """
    Provenance of the correction. Text anchor indexing into the Document.text. There can only be a single `TextAnchor.text_segments` element. If the start and end index of the text segment are the same, the text change is inserted before that index.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
