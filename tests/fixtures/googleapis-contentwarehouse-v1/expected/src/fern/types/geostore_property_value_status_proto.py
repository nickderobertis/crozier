

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_property_id_proto import GeostoreFeaturePropertyIdProto
from .geostore_property_value_status_proto_value_status import GeostorePropertyValueStatusProtoValueStatus


class GeostorePropertyValueStatusProto(UniversalBaseModel):
    """
    PropertyValueStatusProto specifies what we know about a field corresponding to FeaturePropertyId's value in the absence of any specific value. For now, it just indicates when we know that there is no value. Eventually it might also indicate that we know it has value, just not what it is, etc.
    """

    property_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeaturePropertyIdProto],
        FieldMetadata(alias="propertyId"),
        pydantic.Field(alias="propertyId", description="The property ID whose value status is defined by this proto."),
    ] = None
    """
    The property ID whose value status is defined by this proto.
    """

    value_status: typing_extensions.Annotated[
        typing.Optional[GeostorePropertyValueStatusProtoValueStatus],
        FieldMetadata(alias="valueStatus"),
        pydantic.Field(
            alias="valueStatus",
            description="`value_status` specifies whether the feature has a value for the property. This should always be set to something other than the default value (`PROPERTY_VALUE_STATUS_UNSPECIFIED`).",
        ),
    ] = None
    """
    `value_status` specifies whether the feature has a value for the property. This should always be set to something other than the default value (`PROPERTY_VALUE_STATUS_UNSPECIFIED`).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
