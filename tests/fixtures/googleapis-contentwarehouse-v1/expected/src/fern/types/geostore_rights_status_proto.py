

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_field_with_rights_proto import GeostoreFieldWithRightsProto


class GeostoreRightsStatusProto(UniversalBaseModel):
    """
    Proto used to represent rights for FeatureProto. See go/geo-rights for more details. NOTE: Use google3/geostore/provenance/public/rights.h or google3/java/com/google/geostore/provenance/rights/Rights.java instead of accessing this proto directly.
    """

    field_with_rights: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFieldWithRightsProto]],
        FieldMetadata(alias="fieldWithRights"),
        pydantic.Field(alias="fieldWithRights"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
