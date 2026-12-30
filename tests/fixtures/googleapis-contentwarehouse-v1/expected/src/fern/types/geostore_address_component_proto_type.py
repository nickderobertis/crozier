

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreAddressComponentProtoType(enum.StrEnum):
    """
    Every address component has a type. Most address components correspond to one of the feature types defined in FeatureProto, so rather than defining a separate category system here, instead we mark them as TYPE_FEATURE and store the FeatureProto type in the feature_type() field. This is how we handle countries, cities, streets, etc. However, there are a few types of address components that do not have a corresponding feature type (e.g. PO boxes). These components have their type defined here. An address component of TYPE_STREET_NUMBER may correspond to a physical entity that defines a street number, such as a geocoded address or a land parcel. In this case, the address component may have a link to the corresponding feature. A good reference for what types of address components are possible is the xAL standard, which is a published XML schema: http://www.oasis-open.org/committees/ciq/download.shtml. This standard is the basis of the PostalAddress protocol message.
    """

    TYPE_FEATURE = "TYPE_FEATURE"
    TYPE_POSTAL_CODE_SUFFIX = "TYPE_POSTAL_CODE_SUFFIX"
    TYPE_POST_BOX = "TYPE_POST_BOX"
    TYPE_STREET_NUMBER = "TYPE_STREET_NUMBER"
    TYPE_FLOOR = "TYPE_FLOOR"
    TYPE_ROOM = "TYPE_ROOM"
    TYPE_HOUSE_ID = "TYPE_HOUSE_ID"
    TYPE_DISTANCE_MARKER = "TYPE_DISTANCE_MARKER"
    TYPE_LANDMARK = "TYPE_LANDMARK"
    TYPE_PLUS_CODE = "TYPE_PLUS_CODE"

    def visit(
        self,
        type_feature: typing.Callable[[], T_Result],
        type_postal_code_suffix: typing.Callable[[], T_Result],
        type_post_box: typing.Callable[[], T_Result],
        type_street_number: typing.Callable[[], T_Result],
        type_floor: typing.Callable[[], T_Result],
        type_room: typing.Callable[[], T_Result],
        type_house_id: typing.Callable[[], T_Result],
        type_distance_marker: typing.Callable[[], T_Result],
        type_landmark: typing.Callable[[], T_Result],
        type_plus_code: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreAddressComponentProtoType.TYPE_FEATURE:
            return type_feature()
        if self is GeostoreAddressComponentProtoType.TYPE_POSTAL_CODE_SUFFIX:
            return type_postal_code_suffix()
        if self is GeostoreAddressComponentProtoType.TYPE_POST_BOX:
            return type_post_box()
        if self is GeostoreAddressComponentProtoType.TYPE_STREET_NUMBER:
            return type_street_number()
        if self is GeostoreAddressComponentProtoType.TYPE_FLOOR:
            return type_floor()
        if self is GeostoreAddressComponentProtoType.TYPE_ROOM:
            return type_room()
        if self is GeostoreAddressComponentProtoType.TYPE_HOUSE_ID:
            return type_house_id()
        if self is GeostoreAddressComponentProtoType.TYPE_DISTANCE_MARKER:
            return type_distance_marker()
        if self is GeostoreAddressComponentProtoType.TYPE_LANDMARK:
            return type_landmark()
        if self is GeostoreAddressComponentProtoType.TYPE_PLUS_CODE:
            return type_plus_code()
