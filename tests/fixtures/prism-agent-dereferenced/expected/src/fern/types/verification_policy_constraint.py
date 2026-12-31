

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VerificationPolicyConstraint(UniversalBaseModel):
    schema_id: typing_extensions.Annotated[str, FieldMetadata(alias="schemaId"), pydantic.Field(alias="schemaId")]
    trusted_issuers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="trustedIssuers"), pydantic.Field(alias="trustedIssuers")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
