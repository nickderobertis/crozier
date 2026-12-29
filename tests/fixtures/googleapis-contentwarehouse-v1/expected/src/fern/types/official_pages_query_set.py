

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .official_pages_official_key import OfficialPagesOfficialKey


class OfficialPagesQuerySet(UniversalBaseModel):
    queries: typing.Optional[typing.List[OfficialPagesOfficialKey]] = None
    query_country_language_fingerprints: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="queryCountryLanguageFingerprints"),
        pydantic.Field(
            alias="queryCountryLanguageFingerprints",
            description="This is the fingerprint of the OfficialKey queries in the queries field. The index of a fingerprint in this field corresponds to the index of the fingerprinted query in the queries field. The fingerprint is produced with the QueryCountryLanguageFingerprint function in external-utils.h",
        ),
    ] = None
    """
    This is the fingerprint of the OfficialKey queries in the queries field. The index of a fingerprint in this field corresponds to the index of the fingerprinted query in the queries field. The fingerprint is produced with the QueryCountryLanguageFingerprint function in external-utils.h
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
