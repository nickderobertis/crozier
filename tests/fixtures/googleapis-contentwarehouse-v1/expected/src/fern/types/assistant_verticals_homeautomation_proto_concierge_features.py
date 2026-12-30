

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_concierge_features_concierge_product_features_item import (
    AssistantVerticalsHomeautomationProtoConciergeFeaturesConciergeProductFeaturesItem,
)


class AssistantVerticalsHomeautomationProtoConciergeFeatures(UniversalBaseModel):
    """
    The Concierge features a structure is eligible for. See {@link home.graph.common.ConciergeFeatures}.
    """

    concierge_product_features: typing_extensions.Annotated[
        typing.Optional[
            typing.List[AssistantVerticalsHomeautomationProtoConciergeFeaturesConciergeProductFeaturesItem]
        ],
        FieldMetadata(alias="conciergeProductFeatures"),
        pydantic.Field(alias="conciergeProductFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
