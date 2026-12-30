

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_meaning_component_specific_contracts_component_specific_contracts_item import (
    NlpMeaningComponentSpecificContractsComponentSpecificContractsItem,
)


class NlpMeaningComponentSpecificContracts(UniversalBaseModel):
    """
    A Component-Specific Contract is a proto message that can be placed on various elements of the MeaningCatalog (intent schemas, slots, types) that signals whether that element is part of the contract for a given component. go/contract-based-conformance
    """

    component_specific_contracts: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpMeaningComponentSpecificContractsComponentSpecificContractsItem]],
        FieldMetadata(alias="componentSpecificContracts"),
        pydantic.Field(alias="componentSpecificContracts"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
