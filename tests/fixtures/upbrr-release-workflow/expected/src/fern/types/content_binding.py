

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .canonical_category import CanonicalCategory
from .provider_id_set import ProviderIdSet


class ContentBinding(UniversalBaseModel):
    category: CanonicalCategory
    provider_ids: typing_extensions.Annotated[
        ProviderIdSet, FieldMetadata(alias="providerIds"), pydantic.Field(alias="providerIds")
    ]
    source_fingerprint: typing_extensions.Annotated[
        str, FieldMetadata(alias="sourceFingerprint"), pydantic.Field(alias="sourceFingerprint")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
