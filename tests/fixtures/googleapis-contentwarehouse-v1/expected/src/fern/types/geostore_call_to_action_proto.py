

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_call_to_action_proto_cta_type import GeostoreCallToActionProtoCtaType
from .geostore_url_proto import GeostoreUrlProto


class GeostoreCallToActionProto(UniversalBaseModel):
    """
    Message containing calls to action specified by the business owner.
    """

    cta_type: typing_extensions.Annotated[
        typing.Optional[GeostoreCallToActionProtoCtaType],
        FieldMetadata(alias="ctaType"),
        pydantic.Field(alias="ctaType", description="Required."),
    ] = None
    """
    Required.
    """

    url: typing.Optional[GeostoreUrlProto] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
