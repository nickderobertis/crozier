

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_override_border_status_proto_status import GeostoreOverrideBorderStatusProtoStatus


class GeostoreOverrideBorderStatusProto(UniversalBaseModel):
    """
    This message captures a border status override. For instance, if the TYPE_BORDER feature between China and Hong Kong must be hidden on ditu.google.cn (the Chinese domain for Google Maps) but may be displayed on other domains, we will have a country override border status for "CN" set to STATUS_NEVER_DISPLAY. At least one override restriction must be defined. Currently the only supported restriction is by country code.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description="The two-letter ISO 3166-1 country code corresponding to the domain this status override applies to, when rendering the border polyline.",
        ),
    ] = None
    """
    The two-letter ISO 3166-1 country code corresponding to the domain this status override applies to, when rendering the border polyline.
    """

    status: typing.Optional[GeostoreOverrideBorderStatusProtoStatus] = pydantic.Field(default=None)
    """
    The override status, from the BorderStatus enumeration. The value here must be different from the main status (otherwise there's no point in providing the override).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
