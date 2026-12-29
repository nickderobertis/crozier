

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_attribute_id_proto_type import GeostoreAttributeIdProtoType


class GeostoreAttributeIdProto(UniversalBaseModel):
    """
    Used to represent the unique id of an attribute.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the attribute. Stored as a stripped format of the gcid (e.g. "foo" instead of "gcid:att_foo").
    """

    provider_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerId"),
        pydantic.Field(
            alias="providerId",
            description='Set because it\'s required, but not really meaningful in geostore (always set to "Geo").',
        ),
    ] = None
    """
    Set because it's required, but not really meaningful in geostore (always set to "Geo").
    """

    type: typing.Optional[GeostoreAttributeIdProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
