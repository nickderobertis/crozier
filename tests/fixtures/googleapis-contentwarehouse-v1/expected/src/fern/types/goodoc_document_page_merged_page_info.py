

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocDocumentPageMergedPageInfo(UniversalBaseModel):
    """
    If we have merged text from another goodoc into this one (for example, from a PDF text layer goodoc into an OCR'd goodoc), we record some source goodoc info here.
    """

    ocr_engine_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OcrEngineId"), pydantic.Field(alias="OcrEngineId")
    ] = None
    ocr_engine_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OcrEngineVersion"), pydantic.Field(alias="OcrEngineVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
