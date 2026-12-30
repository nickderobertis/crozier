

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyze_options_meta_fields import AnalyzeOptionsMetaFields


class AnalyzeOptions(UniversalBaseModel):
    dsp: typing.Optional[bool] = None
    fingerprint: typing.Optional[bool] = None
    stems: typing.Optional[bool] = None
    stems_model: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stemsModel"), pydantic.Field(alias="stemsModel")
    ] = None
    metadata: typing.Optional[bool] = None
    meta_fields: typing_extensions.Annotated[
        typing.Optional[AnalyzeOptionsMetaFields], FieldMetadata(alias="metaFields"), pydantic.Field(alias="metaFields")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
