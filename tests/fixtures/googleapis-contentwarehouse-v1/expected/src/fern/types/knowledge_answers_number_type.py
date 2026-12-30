

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_number_type_sub_type_item import KnowledgeAnswersNumberTypeSubTypeItem
from .knowledge_answers_range_constraint import KnowledgeAnswersRangeConstraint
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class KnowledgeAnswersNumberType(UniversalBaseModel):
    """
    A NumberType configures a value whose type is intended to be numeric.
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

    keep_as_string: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="keepAsString"),
        pydantic.Field(
            alias="keepAsString",
            description='If true, the semantics of the NumberType argument are retained as a string, rather than being converted to a float-type object. This option is particularly useful in cases where leading 0s in the user input are meaningful, e.g. for zip codes or sports jersey numbers. For the user- specified value "01", for instance, the PathQuery semantics will be: def $Slot "01"',
        ),
    ] = None
    """
    If true, the semantics of the NumberType argument are retained as a string, rather than being converted to a float-type object. This option is particularly useful in cases where leading 0s in the user input are meaningful, e.g. for zip codes or sports jersey numbers. For the user- specified value "01", for instance, the PathQuery semantics will be: def $Slot "01"
    """

    range_constraint: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersRangeConstraint],
        FieldMetadata(alias="rangeConstraint"),
        pydantic.Field(
            alias="rangeConstraint",
            description="Range constraint limits the set of numbers accepted by this type. The constraint applies to all subtypes. Currently, this constraint is only enforced in Loose Parser.",
        ),
    ] = None
    """
    Range constraint limits the set of numbers accepted by this type. The constraint applies to all subtypes. Currently, this constraint is only enforced in Loose Parser.
    """

    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = pydantic.Field(default=None)
    """
    Contains data about current schema remodelings at this ValueType level. For more information see go/meaning-remodeling-framework.
    """

    sub_type: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersNumberTypeSubTypeItem]],
        FieldMetadata(alias="subType"),
        pydantic.Field(
            alias="subType",
            description="sub_type is a list of the NumberSubTypes which are accepted. If the list is empty, that means all numeric or ordinal values are accepted. If multiple values are specified, then this value accepts any of the sub_types in the list.",
        ),
    ] = None
    """
    sub_type is a list of the NumberSubTypes which are accepted. If the list is empty, that means all numeric or ordinal values are accepted. If multiple values are specified, then this value accepts any of the sub_types in the list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
