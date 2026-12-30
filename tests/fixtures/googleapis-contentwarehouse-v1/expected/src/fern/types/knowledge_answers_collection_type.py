

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class KnowledgeAnswersCollectionType(UniversalBaseModel):
    """
    A CollectionType configures a value whose type is intended to be a collection.
    """

    collection: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The collection this value is filled with must be one of these collections (denoted by a /collection/* id). If no collections are specified, this value can be filled with any collection.
    """

    component_specific_contracts: typing_extensions.Annotated[
        typing.Optional[NlpMeaningComponentSpecificContracts],
        FieldMetadata(alias="componentSpecificContracts"),
        pydantic.Field(
            alias="componentSpecificContracts",
            description="Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.",
        ),
    ] = None
    """
    Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.
    """

    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = pydantic.Field(default=None)
    """
    Contains data about current schema remodelings at this ValueType level. For more information see go/meaning-remodeling-framework.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
