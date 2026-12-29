

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_service_constraint_service_type import (
    NlpSemanticParsingLocalServiceConstraintServiceType,
)


class NlpSemanticParsingLocalServiceConstraint(UniversalBaseModel):
    service_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalServiceConstraintServiceType],
        FieldMetadata(alias="serviceType"),
        pydantic.Field(alias="serviceType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
