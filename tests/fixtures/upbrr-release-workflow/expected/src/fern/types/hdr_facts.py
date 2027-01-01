

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hdr_evidence_origin import HdrEvidenceOrigin
from .hdr_evidence_status import HdrEvidenceStatus
from .hdr_format import HdrFormat


class HdrFacts(UniversalBaseModel):
    contradictions: typing.Optional[typing.List[str]] = None
    dolby_vision_profile: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dolbyVisionProfile"), pydantic.Field(alias="dolbyVisionProfile")
    ] = None
    fallback_formats: typing_extensions.Annotated[
        typing.Optional[typing.List[HdrFormat]],
        FieldMetadata(alias="fallbackFormats"),
        pydantic.Field(alias="fallbackFormats"),
    ] = None
    formats: typing.Optional[typing.List[HdrFormat]] = None
    origin: HdrEvidenceOrigin
    source_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="sourceFields"), pydantic.Field(alias="sourceFields")
    ] = None
    status: HdrEvidenceStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
