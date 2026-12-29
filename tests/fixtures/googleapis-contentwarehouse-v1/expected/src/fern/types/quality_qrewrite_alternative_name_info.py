

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_common_contact_match_signal import AssistantVerticalsCommonContactMatchSignal
from .quality_qrewrite_alternative_name_info_source import QualityQrewriteAlternativeNameInfoSource


class QualityQrewriteAlternativeNameInfo(UniversalBaseModel):
    """
    Alternative names with info like RecognitionAlternateSource indicating where is it from.
    """

    match_signal: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsCommonContactMatchSignal],
        FieldMetadata(alias="matchSignal"),
        pydantic.Field(alias="matchSignal"),
    ] = None
    name: typing.Optional[str] = None
    source: typing.Optional[QualityQrewriteAlternativeNameInfoSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
