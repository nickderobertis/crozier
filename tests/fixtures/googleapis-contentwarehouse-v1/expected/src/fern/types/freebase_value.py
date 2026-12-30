

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .freebase_citation import FreebaseCitation
from .freebase_id import FreebaseId
from .freebase_lat_long import FreebaseLatLong
from .freebase_measurement import FreebaseMeasurement
from .freebase_value_type import FreebaseValueType
from .storage_graph_bfg_triple_provenance import StorageGraphBfgTripleProvenance


class FreebaseValue(UniversalBaseModel):
    """
    Values are effectively a union of several possible Knowledge Graph types: simple primitive datatypes such as booleans, integers and floats, references to other Knowledge Graph topics (by id), or "compound values" which are expressed as embedded topics with associated properties and values. Values occur in indexed order (if any).
    """

    bool_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boolValue"),
        pydantic.Field(alias="boolValue", description="key, uri, or datetime. Present when value is bool."),
    ] = None
    """
    key, uri, or datetime. Present when value is bool.
    """

    citation: typing.Optional[FreebaseCitation] = pydantic.Field(default=None)
    """
    Citation data for this value. See: http://go/kg-clap
    """

    compound_value: typing_extensions.Annotated[
        typing.Optional["FreebaseTopic"],
        FieldMetadata(alias="compoundValue"),
        pydantic.Field(
            alias="compoundValue",
            description='Compound values are those that contain either a number of simple valued facets (such as a latitude/longitude pair), or "mediator" topics representing multi-dimensional relationships between topics. In both cases we represent them here with an embedded topic, although the topic\'s identity is somewhat secondary to the property/value pairs it contains. (The identity is still made available so that it can be used to perform updates to that mediator on the Knowledge Graph.)',
        ),
    ] = None
    """
    Compound values are those that contain either a number of simple valued facets (such as a latitude/longitude pair), or "mediator" topics representing multi-dimensional relationships between topics. In both cases we represent them here with an embedded topic, although the topic's identity is somewhat secondary to the property/value pairs it contains. (The identity is still made available so that it can be used to perform updates to that mediator on the Knowledge Graph.)
    """

    deletion_provenance: typing_extensions.Annotated[
        typing.Optional[typing.List[StorageGraphBfgTripleProvenance]],
        FieldMetadata(alias="deletionProvenance"),
        pydantic.Field(alias="deletionProvenance", description="Deletion provenance for this value."),
    ] = None
    """
    Deletion provenance for this value.
    """

    display_lang: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayLang"),
        pydantic.Field(alias="displayLang", description="The lang of the display_value field."),
    ] = None
    """
    The lang of the display_value field.
    """

    display_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayValue"),
        pydantic.Field(
            alias="displayValue",
            description="The display value of this value. This is a i18n-aware formatted value if present.",
        ),
    ] = None
    """
    The display value of this value. This is a i18n-aware formatted value if present.
    """

    expected_proto: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expectedProto"),
        pydantic.Field(alias="expectedProto", description="An optional name for a proto field."),
    ] = None
    """
    An optional name for a proto field.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="floatValue"),
        pydantic.Field(alias="floatValue", description="Present when value is float."),
    ] = None
    """
    Present when value is float.
    """

    id_value: typing_extensions.Annotated[
        typing.Optional[FreebaseId],
        FieldMetadata(alias="idValue"),
        pydantic.Field(alias="idValue", description="Present when value is an id."),
    ] = None
    """
    Present when value is an id.
    """

    index: typing.Optional[str] = pydantic.Field(default=None)
    """
    Index of the value relative to the containing property (if any). Knowledge Graph supports a loose notion of indexing: some non-unique properties may have indices, while others may not. Furthermore, for a single property, some values may have indices (such as the top 5 actors in a film), while others may not (the film's supporting cast). Un-indexed values will appear at the end of the repeated value list. This field contains the index value only when is present in the Knowledge Graph.
    """

    int_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intValue"),
        pydantic.Field(alias="intValue", description="Present when value is int."),
    ] = None
    """
    Present when value is int.
    """

    lang: typing.Optional[str] = pydantic.Field(default=None)
    """
    Whenever the value is text with TYPE_TEXT, the lang field is populated with the III LanguageCode associated with the string_value field.
    """

    lat_long_value: typing_extensions.Annotated[
        typing.Optional[FreebaseLatLong], FieldMetadata(alias="latLongValue"), pydantic.Field(alias="latLongValue")
    ] = None
    measurement_value: typing_extensions.Annotated[
        typing.Optional[FreebaseMeasurement],
        FieldMetadata(alias="measurementValue"),
        pydantic.Field(alias="measurementValue"),
    ] = None
    nested_struct: typing_extensions.Annotated[
        typing.Optional["FreebaseNestedStruct"],
        FieldMetadata(alias="nestedStruct"),
        pydantic.Field(
            alias="nestedStruct",
            description="Populated if this value holds NestedStruct. 'type' field needs to be set to TYPE_NESTED_STRUCT.",
        ),
    ] = None
    """
    Populated if this value holds NestedStruct. 'type' field needs to be set to TYPE_NESTED_STRUCT.
    """

    provenance: typing.Optional[typing.List[StorageGraphBfgTripleProvenance]] = pydantic.Field(default=None)
    """
    Provenance for this value.
    """

    raw_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawValue"),
        pydantic.Field(alias="rawValue", description="Similar to string_value/etc but contains raw bytes."),
    ] = None
    """
    Similar to string_value/etc but contains raw bytes.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Present when value is text, enum,"),
    ] = None
    """
    Present when value is text, enum,
    """

    subgraph_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="subgraphId"), pydantic.Field(alias="subgraphId")
    ] = None
    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ISO-8601 timestamp corresponding to when this value was created (when it was written to the Knowledge Graph). Deprecated in favor of timestamp_usec.
    """

    timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampUsec"),
        pydantic.Field(
            alias="timestampUsec", description="The microsecond timestamp corresponding to when this value was created."
        ),
    ] = None
    """
    The microsecond timestamp corresponding to when this value was created.
    """

    type: typing.Optional[FreebaseValueType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_property_value import FreebasePropertyValue
from .freebase_topic import FreebaseTopic

update_forward_refs(
    FreebaseValue,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseTopic=FreebaseTopic,
)
