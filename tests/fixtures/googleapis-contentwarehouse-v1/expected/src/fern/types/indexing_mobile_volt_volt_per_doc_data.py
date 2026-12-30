

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_mobile_volt_core_web_vitals import IndexingMobileVoltCoreWebVitals


class IndexingMobileVoltVoltPerDocData(UniversalBaseModel):
    """
    The protocol buffer stored in the legacyperdocdata muppet attachment for VOLT (go/volt). The data is used for ranking changes. Only CWV signals and secure signal are stored. MobileFriendliness is stored separately in the legacyperdocdata. Safe browsing and BAS/AER conditions are not used for ranking.
    """

    desktop_cwv: typing_extensions.Annotated[
        typing.Optional[IndexingMobileVoltCoreWebVitals],
        FieldMetadata(alias="desktopCwv"),
        pydantic.Field(
            alias="desktopCwv",
            description="Desktop Core Wev Vital metrics. NOTE(yunchengz): This field will not be populated in Muppet.",
        ),
    ] = None
    """
    Desktop Core Wev Vital metrics. NOTE(yunchengz): This field will not be populated in Muppet.
    """

    desktop_display_url_is_https: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="desktopDisplayUrlIsHttps"),
        pydantic.Field(alias="desktopDisplayUrlIsHttps"),
    ] = None
    display_url_is_https: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="displayUrlIsHttps"), pydantic.Field(alias="displayUrlIsHttps")
    ] = None
    mobile_cwv: typing_extensions.Annotated[
        typing.Optional[IndexingMobileVoltCoreWebVitals],
        FieldMetadata(alias="mobileCwv"),
        pydantic.Field(
            alias="mobileCwv",
            description="Mobile Core Web Vital metrics. NOTE(yunchengz): This field will not be populated in Muppet.",
        ),
    ] = None
    """
    Mobile Core Web Vital metrics. NOTE(yunchengz): This field will not be populated in Muppet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
