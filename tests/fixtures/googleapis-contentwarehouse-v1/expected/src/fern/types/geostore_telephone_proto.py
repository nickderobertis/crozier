

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_name_proto import GeostoreNameProto
from .geostore_price_range_proto import GeostorePriceRangeProto
from .geostore_telephone_proto_contact_category import GeostoreTelephoneProtoContactCategory
from .geostore_telephone_proto_flag_item import GeostoreTelephoneProtoFlagItem
from .geostore_telephone_proto_type import GeostoreTelephoneProtoType
from .i18n_phonenumbers_phone_number import I18NPhonenumbersPhoneNumber
from .telephone_number import TelephoneNumber


class GeostoreTelephoneProto(UniversalBaseModel):
    """
    This protocol buffer is used to represent telephone numbers and related information.
    """

    call_rate: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePriceRangeProto]],
        FieldMetadata(alias="callRate"),
        pydantic.Field(alias="callRate", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    contact_category: typing_extensions.Annotated[
        typing.Optional[GeostoreTelephoneProtoContactCategory],
        FieldMetadata(alias="contactCategory"),
        pydantic.Field(
            alias="contactCategory",
            description="Disambiguates between the types of information or service a caller might seek when contacting this phone number.",
        ),
    ] = None
    """
    Disambiguates between the types of information or service a caller might seek when contacting this phone number.
    """

    flag: typing.Optional[typing.List[GeostoreTelephoneProtoFlagItem]] = None
    is_shared_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSharedNumber"),
        pydantic.Field(
            alias="isSharedNumber",
            description="True if this phone number is not unique to this establishment and might be shared with other features. In case an establishment shares a phone number with a business chain of which it is a member, and the number canonically belongs to that chain, it should be marked as shared for the establishment but not shared for the chain.",
        ),
    ] = None
    """
    True if this phone number is not unique to this establishment and might be shared with other features. In case an establishment shares a phone number with a business chain of which it is a member, and the number canonically belongs to that chain, it should be marked as shared for the establishment but not shared for the chain.
    """

    label: typing.Optional[typing.List[GeostoreNameProto]] = pydantic.Field(default=None)
    """
    RESERVED
    """

    language: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    RESERVED
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this telephone number.
    """

    number: typing.Optional[TelephoneNumber] = pydantic.Field(default=None)
    """
    ** DEPRECATED ** This is deprecated in favor of phone_number below. An internationalized representation of a phone number. See //location/country/telephonenumber.proto
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[I18NPhonenumbersPhoneNumber],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(
            alias="phoneNumber",
            description="An internationalized representation of a phone number. See //java/com/google/i18n/phonenumbers/phonenumber.proto",
        ),
    ] = None
    """
    An internationalized representation of a phone number. See //java/com/google/i18n/phonenumbers/phonenumber.proto
    """

    service_location_feature: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="serviceLocationFeature"),
        pydantic.Field(
            alias="serviceLocationFeature",
            description="The features from which this phone number can be called from. For instance, if a phone number can only be called from Europe, this field will contain a reference to the TYPE_CONTINENT feature of Europe. This field is analogous to http://kg/schema/common/phone_number/service_location. The only valid destination feature types are TYPE_CONTINENT and TYPE_POLITICAL. If empty, this phone number can be called from anywhere in Earth (this is the case for the majority of phones).",
        ),
    ] = None
    """
    The features from which this phone number can be called from. For instance, if a phone number can only be called from Europe, this field will contain a reference to the TYPE_CONTINENT feature of Europe. This field is analogous to http://kg/schema/common/phone_number/service_location. The only valid destination feature types are TYPE_CONTINENT and TYPE_POLITICAL. If empty, this phone number can be called from anywhere in Earth (this is the case for the majority of phones).
    """

    type: typing.Optional[GeostoreTelephoneProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
