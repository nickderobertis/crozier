

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HomeGraphCommonTraitRoutingHints(UniversalBaseModel):
    """
    LINT.IfChange go/shed-per-trait-routing. Making it object to allow for extendible design, where we can add attributes in future.
    """

    cloud_fulfillment_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="cloudFulfillmentOnly"),
        pydantic.Field(alias="cloudFulfillmentOnly", description="Set to true for a non-local trait."),
    ] = None
    """
    Set to true for a non-local trait.
    """

    trait: typing.Optional[str] = pydantic.Field(default=None)
    """
    Trait name, e.g., "action.devices.traits.MediaInitiation". See [device traits](https://developers.home.google.com/cloud-to-cloud/traits). See java/com/google/home/graph/common/devices/config/protoconf.pi for the exhaustive list of trait-strings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
