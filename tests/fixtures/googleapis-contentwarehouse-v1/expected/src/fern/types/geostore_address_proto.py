

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_address_component_proto import GeostoreAddressComponentProto
from .geostore_address_lines_proto import GeostoreAddressLinesProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreAddressProto(UniversalBaseModel):
    """
    This class represents an address, partial address, or address range. It is intended to be attached to features to identify their address(es). Some important points about addresses: - The addresses in the Geo Schema do *not* include a component for the name of the feature, i.e. they are not self-referential. For example, the name of a feature might be "Zack's Pizza" and its address would be "123 Main Street". Similarly, streets, cities, and counties do not include themselves as part of their address. The address of "Seattle" is "King County, Washington, USA". If want to construct an address that *does* include the feature name, you can simply prepend it to the other address components. - Lakes, mountains, and other natural features do not normally have addresses. Countries also do not have addresses because they are at the top of the political hierarchy. - Address components in the Geo Schema are listed in a particular order, independent of the conventions used by the country in which they occur. The basic order is "smallest to largest" starting with street numbers and routes, then political features, and ending with postal features. The exact rules are defined by the implementation of the AddressComponentOrdering::IsLessThan() function. - Some types of address components may occur more than once in an address. For example, a UK address with a "dependent thoroughfare" would have two components of TYPE_ROUTE (i.e. street names). These are listed in the order they are normally written.
    """

    address_lines: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAddressLinesProto]],
        FieldMetadata(alias="addressLines"),
        pydantic.Field(
            alias="addressLines",
            description="The unparsed portion (lines) of the address. An address can have multiple unparsed portions. Multiple unparsed portions sharing the same language should be modeled as one address_lines instance having multiple lines. Historically, we also supported unparsed portions in different languages, but we no longer do. Consequently, only one value is allowed for this field despite the fact that it is repeated. See go/address-lines-multi-language for information about why we made this change. If any components are filled in, this is supplemental to (i.e. disjoint from) them. Furthermore, this must be the most specific portion of the address (except for the portion, if any, stored in the name field of feature.proto). Unparsed lines are always formatted together in a block. Other address components are never formatted between the address lines. This doesn't imply that the address lines are always either the first or the last part of the formatted output.",
        ),
    ] = None
    """
    The unparsed portion (lines) of the address. An address can have multiple unparsed portions. Multiple unparsed portions sharing the same language should be modeled as one address_lines instance having multiple lines. Historically, we also supported unparsed portions in different languages, but we no longer do. Consequently, only one value is allowed for this field despite the fact that it is repeated. See go/address-lines-multi-language for information about why we made this change. If any components are filled in, this is supplemental to (i.e. disjoint from) them. Furthermore, this must be the most specific portion of the address (except for the portion, if any, stored in the name field of feature.proto). Unparsed lines are always formatted together in a block. Other address components are never formatted between the address lines. This doesn't imply that the address lines are always either the first or the last part of the formatted output.
    """

    component: typing.Optional[typing.List[GeostoreAddressComponentProto]] = pydantic.Field(default=None)
    """
    A list of parsed address components, e.g. the street, city, etc. An address range is one type of component.
    """

    cross_street: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAddressComponentProto]],
        FieldMetadata(alias="crossStreet"),
        pydantic.Field(
            alias="crossStreet",
            description="** DEPRECATED ** This field is now deprecated (see b/33268032). If you want to store cross street information as part of an address, use the address_lines field.",
        ),
    ] = None
    """
    ** DEPRECATED ** This field is now deprecated (see b/33268032). If you want to store cross street information as part of an address, use the address_lines field.
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this address.
    """

    partial_denormalization: typing_extensions.Annotated[
        typing.Optional["GeostoreAddressProto"],
        FieldMetadata(alias="partialDenormalization"),
        pydantic.Field(alias="partialDenormalization", description="reserved"),
    ] = None
    """
    reserved
    """

    template_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="templateId"),
        pydantic.Field(
            alias="templateId",
            description="The opaque ID of the address template that contains rules for structuring this address. The id of the address template can be retrieved using google3/geostore/address_templates/public/address_templates.h",
        ),
    ] = None
    """
    The opaque ID of the address template that contains rules for structuring this address. The id of the address template can be retrieved using google3/geostore/address_templates/public/address_templates.h
    """

    temporary_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="temporaryData"),
        pydantic.Field(
            alias="temporaryData",
            description="A place for clients to attach arbitrary data to an address. Never set in MapFacts.",
        ),
    ] = None
    """
    A place for clients to attach arbitrary data to an address. Never set in MapFacts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GeostoreAddressProto)
