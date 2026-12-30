

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreFeatureReplacementInfoProto(UniversalBaseModel):
    """
    Metadata to track feature derivations and replacements. This is used to track feature provenance (particularly for road segments).
    """

    derived_from: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="derivedFrom"),
        pydantic.Field(
            alias="derivedFrom",
            description="This feature was created to replace other features that are referenced by this field.",
        ),
    ] = None
    """
    This feature was created to replace other features that are referenced by this field.
    """

    replaced_by: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="replacedBy"),
        pydantic.Field(
            alias="replacedBy",
            description="This feature was replaced by other features that are referenced by this this field.",
        ),
    ] = None
    """
    This feature was replaced by other features that are referenced by this this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
