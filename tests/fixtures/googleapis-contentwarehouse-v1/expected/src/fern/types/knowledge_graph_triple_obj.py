

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_graph_date_time_proto import KnowledgeGraphDateTimeProto
from .knowledge_graph_triple_obj_proto import KnowledgeGraphTripleObjProto


class KnowledgeGraphTripleObj(UniversalBaseModel):
    bool_value: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="boolValue"), pydantic.Field(alias="boolValue")
    ] = None
    datetime_value: typing_extensions.Annotated[
        typing.Optional[KnowledgeGraphDateTimeProto],
        FieldMetadata(alias="datetimeValue"),
        pydantic.Field(alias="datetimeValue"),
    ] = None
    double_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="doubleValue"), pydantic.Field(alias="doubleValue")
    ] = None
    duration_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="durationValue"),
        pydantic.Field(alias="durationValue", description="seconds"),
    ] = None
    """
    seconds
    """

    id_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="idValue"),
        pydantic.Field(alias="idValue", description="An id representing an entity (mid or hrid)"),
    ] = None
    """
    An id representing an entity (mid or hrid)
    """

    int64value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="int64Value"), pydantic.Field(alias="int64Value")
    ] = None
    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language code for the object value. It must be a BCP 47-compliant language tag (b/10005172). See also go/kg-data-l10n.
    """

    nested_struct_value: typing_extensions.Annotated[
        typing.Optional["KnowledgeGraphNestedStruct"],
        FieldMetadata(alias="nestedStructValue"),
        pydantic.Field(alias="nestedStructValue"),
    ] = None
    proto_value: typing_extensions.Annotated[
        typing.Optional[KnowledgeGraphTripleObjProto],
        FieldMetadata(alias="protoValue"),
        pydantic.Field(alias="protoValue"),
    ] = None
    s2cell_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="s2cellId"), pydantic.Field(alias="s2cellId")
    ] = None
    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(
            alias="stringValue",
            description="A UTF-8 string value to be used for the following expected schema types: - /type/rawstring - /type/text - /type/key",
        ),
    ] = None
    """
    A UTF-8 string value to be used for the following expected schema types: - /type/rawstring - /type/text - /type/key
    """

    uint64value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uint64Value"), pydantic.Field(alias="uint64Value")
    ] = None
    uri_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="uriValue"),
        pydantic.Field(
            alias="uriValue", description="A UTF-8 string value to be used for expected type /type/uri - b/68760994."
        ),
    ] = None
    """
    A UTF-8 string value to be used for expected type /type/uri - b/68760994.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_graph_nested_struct import KnowledgeGraphNestedStruct
from .knowledge_graph_nested_struct_predicate_objs import KnowledgeGraphNestedStructPredicateObjs

update_forward_refs(
    KnowledgeGraphTripleObj,
    KnowledgeGraphNestedStruct=KnowledgeGraphNestedStruct,
    KnowledgeGraphNestedStructPredicateObjs=KnowledgeGraphNestedStructPredicateObjs,
)
