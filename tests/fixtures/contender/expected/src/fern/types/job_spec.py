

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .seniority import Seniority
from .tone import Tone


class JobSpec(UniversalBaseModel):
    """
    The wire + persisted posting: parsed fields PLUS owner-supplied additions. `postingUrl` is
    owner-supplied (the new-application modal) — NOT on `ParsedJobSpec`, so the Parser can't produce
    it. Optional + defaulted so legacy `cv_job_specs` blobs (pre-field) still validate.
    """

    ats_keywords: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="atsKeywords"), pydantic.Field(alias="atsKeywords")
    ] = None
    company: typing.Optional[str] = None
    must_haves: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="mustHaves"), pydantic.Field(alias="mustHaves")
    ] = None
    nice_to_haves: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="niceToHaves"), pydantic.Field(alias="niceToHaves")
    ] = None
    posting_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postingUrl"), pydantic.Field(alias="postingUrl")
    ] = None
    raw_text: typing_extensions.Annotated[str, FieldMetadata(alias="rawText"), pydantic.Field(alias="rawText")]
    red_flags: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="redFlags"), pydantic.Field(alias="redFlags")
    ] = None
    seniority: Seniority
    title: str
    tone: Tone

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
