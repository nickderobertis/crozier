

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_proto_actions_on_google_slot_value import NlpSemanticParsingProtoActionsOnGoogleSlotValue


class NlpSemanticParsingProtoActionsOnGoogleAogSlot(UniversalBaseModel):
    """
    In simple cases, each NLU slot will contain one or multiple possible values. But in the case of a composite entity - slots can have a complex tree structure. Each slot can represent a List parameter. List parameters are only allowed at the top level, i.e. lists can't ne nested in maps. Next Id: 9 LINT.IfChange
    """

    entity_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityId"),
        pydantic.Field(alias="entityId", description="ID of the entity of this slot."),
    ] = None
    """
    ID of the entity of this slot.
    """

    num_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numBytes"),
        pydantic.Field(alias="numBytes", description="Number of bytes of this slot in resolved query."),
    ] = None
    """
    Number of bytes of this slot in resolved query.
    """

    original: typing.Optional[str] = pydantic.Field(default=None)
    """
    Part of input text, matched by that slot. In the case of composite slots, each slot should have its own original.
    """

    parameter_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parameterName"),
        pydantic.Field(alias="parameterName", description="Name of parameter of this slot."),
    ] = None
    """
    Name of parameter of this slot.
    """

    slot_list: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingProtoActionsOnGoogleSlotList"],
        FieldMetadata(alias="slotList"),
        pydantic.Field(
            alias="slotList",
            description='Represents a "list parameter". Each parameter may be declared as a list and have multiple slot values, referenced by a single alias. Each slot value in a list may contain multiple possible values. For example: aqua return 3 dates if the year is not specified in a query - one for the current year, one for the past year, and one for the following year. If user defines a list parameter with type @sys.date, and the query contains multiple dates - we should return a list of possible values for each date from the query, i.e. it will be a list of list of dates.',
        ),
    ] = None
    """
    Represents a "list parameter". Each parameter may be declared as a list and have multiple slot values, referenced by a single alias. Each slot value in a list may contain multiple possible values. For example: aqua return 3 dates if the year is not specified in a query - one for the current year, one for the past year, and one for the following year. If user defines a list parameter with type @sys.date, and the query contains multiple dates - we should return a list of possible values for each date from the query, i.e. it will be a list of list of dates.
    """

    slot_map: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingProtoActionsOnGoogleSlotMap"],
        FieldMetadata(alias="slotMap"),
        pydantic.Field(
            alias="slotMap",
            description="Represents a structured value. Used in composite entities. Composite entities can have arbitrary structure.",
        ),
    ] = None
    """
    Represents a structured value. Used in composite entities. Composite entities can have arbitrary structure.
    """

    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(alias="startByte", description="Start byte position of this slot in resolved query."),
    ] = None
    """
    Start byte position of this slot in resolved query.
    """

    value: typing.Optional[NlpSemanticParsingProtoActionsOnGoogleSlotValue] = pydantic.Field(default=None)
    """
    One or more possible values. This field does not represent a list parameter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_proto_actions_on_google_slot_list import NlpSemanticParsingProtoActionsOnGoogleSlotList
from .nlp_semantic_parsing_proto_actions_on_google_slot_map import NlpSemanticParsingProtoActionsOnGoogleSlotMap

update_forward_refs(
    NlpSemanticParsingProtoActionsOnGoogleAogSlot,
    NlpSemanticParsingProtoActionsOnGoogleSlotList=NlpSemanticParsingProtoActionsOnGoogleSlotList,
    NlpSemanticParsingProtoActionsOnGoogleSlotMap=NlpSemanticParsingProtoActionsOnGoogleSlotMap,
)
