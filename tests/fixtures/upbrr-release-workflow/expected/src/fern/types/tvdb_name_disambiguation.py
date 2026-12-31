

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metadata_evidence_status import MetadataEvidenceStatus


class TvdbNameDisambiguation(UniversalBaseModel):
    canonical_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="CanonicalName"), pydantic.Field(alias="CanonicalName")
    ]
    include_locale: typing_extensions.Annotated[
        bool, FieldMetadata(alias="IncludeLocale"), pydantic.Field(alias="IncludeLocale")
    ]
    include_year: typing_extensions.Annotated[
        bool, FieldMetadata(alias="IncludeYear"), pydantic.Field(alias="IncludeYear")
    ]
    locale: typing_extensions.Annotated[str, FieldMetadata(alias="Locale"), pydantic.Field(alias="Locale")]
    same_name_and_year_series: typing_extensions.Annotated[
        int, FieldMetadata(alias="SameNameAndYearSeries"), pydantic.Field(alias="SameNameAndYearSeries")
    ]
    same_name_series: typing_extensions.Annotated[
        int, FieldMetadata(alias="SameNameSeries"), pydantic.Field(alias="SameNameSeries")
    ]
    series_year: typing_extensions.Annotated[int, FieldMetadata(alias="SeriesYear"), pydantic.Field(alias="SeriesYear")]
    source: typing_extensions.Annotated[str, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]
    status: typing_extensions.Annotated[
        MetadataEvidenceStatus, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
