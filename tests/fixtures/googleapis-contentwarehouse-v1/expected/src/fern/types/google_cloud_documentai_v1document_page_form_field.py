

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_detected_language import (
    GoogleCloudDocumentaiV1DocumentPageDetectedLanguage,
)
from .google_cloud_documentai_v1document_page_layout import GoogleCloudDocumentaiV1DocumentPageLayout
from .google_cloud_documentai_v1document_provenance import GoogleCloudDocumentaiV1DocumentProvenance


class GoogleCloudDocumentaiV1DocumentPageFormField(UniversalBaseModel):
    """
    A form field detected on the page.
    """

    corrected_key_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="correctedKeyText"),
        pydantic.Field(
            alias="correctedKeyText",
            description="Created for Labeling UI to export key text. If corrections were made to the text identified by the `field_name.text_anchor`, this field will contain the correction.",
        ),
    ] = None
    """
    Created for Labeling UI to export key text. If corrections were made to the text identified by the `field_name.text_anchor`, this field will contain the correction.
    """

    corrected_value_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="correctedValueText"),
        pydantic.Field(
            alias="correctedValueText",
            description="Created for Labeling UI to export value text. If corrections were made to the text identified by the `field_value.text_anchor`, this field will contain the correction.",
        ),
    ] = None
    """
    Created for Labeling UI to export value text. If corrections were made to the text identified by the `field_value.text_anchor`, this field will contain the correction.
    """

    field_name: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayout],
        FieldMetadata(alias="fieldName"),
        pydantic.Field(
            alias="fieldName",
            description="Layout for the FormField name. e.g. `Address`, `Email`, `Grand total`, `Phone number`, etc.",
        ),
    ] = None
    """
    Layout for the FormField name. e.g. `Address`, `Email`, `Grand total`, `Phone number`, etc.
    """

    field_value: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayout],
        FieldMetadata(alias="fieldValue"),
        pydantic.Field(alias="fieldValue", description="Layout for the FormField value."),
    ] = None
    """
    Layout for the FormField value.
    """

    name_detected_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageDetectedLanguage]],
        FieldMetadata(alias="nameDetectedLanguages"),
        pydantic.Field(
            alias="nameDetectedLanguages", description="A list of detected languages for name together with confidence."
        ),
    ] = None
    """
    A list of detected languages for name together with confidence.
    """

    provenance: typing.Optional[GoogleCloudDocumentaiV1DocumentProvenance] = pydantic.Field(default=None)
    """
    The history of this annotation.
    """

    value_detected_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageDetectedLanguage]],
        FieldMetadata(alias="valueDetectedLanguages"),
        pydantic.Field(
            alias="valueDetectedLanguages",
            description="A list of detected languages for value together with confidence.",
        ),
    ] = None
    """
    A list of detected languages for value together with confidence.
    """

    value_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="valueType"),
        pydantic.Field(
            alias="valueType",
            description="If the value is non-textual, this field represents the type. Current valid values are: - blank (this indicates the `field_value` is normal text) - `unfilled_checkbox` - `filled_checkbox`",
        ),
    ] = None
    """
    If the value is non-textual, this field represents the type. Current valid values are: - blank (this indicates the `field_value` is normal text) - `unfilled_checkbox` - `filled_checkbox`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
