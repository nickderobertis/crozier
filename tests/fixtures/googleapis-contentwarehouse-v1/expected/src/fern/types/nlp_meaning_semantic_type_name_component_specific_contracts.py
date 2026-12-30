

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts


class NlpMeaningSemanticTypeNameComponentSpecificContracts(UniversalBaseModel):
    """
    Component-Specific Contract for SemanticTypes, which are atomic string values (and thus can't have a ComponentSpecificContracts message attached to them). go/contract-based-conformance
    """

    component_specific_contracts: typing_extensions.Annotated[
        typing.Optional[NlpMeaningComponentSpecificContracts],
        FieldMetadata(alias="componentSpecificContracts"),
        pydantic.Field(alias="componentSpecificContracts"),
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Semantic type name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
