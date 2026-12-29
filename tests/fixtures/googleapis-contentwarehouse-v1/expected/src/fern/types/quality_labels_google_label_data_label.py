

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_labels_google_label_data_label_provider import QualityLabelsGoogleLabelDataLabelProvider


class QualityLabelsGoogleLabelDataLabel(UniversalBaseModel):
    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    If global_label_value is present, confidence is ignored. confidence is DEPRECATED.
    """

    global_label_bucket: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="globalLabelBucket"),
        pydantic.Field(
            alias="globalLabelBucket",
            description="A byte-size value representing 64 * (1 + global_label_value). Use this instead of global_label_value to save on label storage. See quality_prose::LabelValueToBucket() for more info.",
        ),
    ] = None
    """
    A byte-size value representing 64 * (1 + global_label_value). Use this instead of global_label_value to save on label storage. See quality_prose::LabelValueToBucket() for more info.
    """

    global_label_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="globalLabelValue"), pydantic.Field(alias="globalLabelValue")
    ] = None
    label_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="labelId"),
        pydantic.Field(alias="labelId", description="At least one of label_id and label_name must be filled in"),
    ] = None
    """
    At least one of label_id and label_name must be filled in
    """

    label_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labelName"), pydantic.Field(alias="labelName")
    ] = None
    provider: typing.Optional[typing.List[QualityLabelsGoogleLabelDataLabelProvider]] = None
    provider_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="providerId"), pydantic.Field(alias="providerId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
