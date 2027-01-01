

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IdentityResolutionKey(UniversalBaseModel):
    contract_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="ContractVersion"), pydantic.Field(alias="ContractVersion")
    ]
    intent_fingerprint: typing_extensions.Annotated[
        str, FieldMetadata(alias="IntentFingerprint"), pydantic.Field(alias="IntentFingerprint")
    ]
    source_fingerprint: typing_extensions.Annotated[
        str, FieldMetadata(alias="SourceFingerprint"), pydantic.Field(alias="SourceFingerprint")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
