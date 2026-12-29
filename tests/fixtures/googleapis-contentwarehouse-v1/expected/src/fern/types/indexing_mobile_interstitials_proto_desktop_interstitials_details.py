

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_mobile_interstitials_proto_interstitial_basic_info import (
    IndexingMobileInterstitialsProtoInterstitialBasicInfo,
)


class IndexingMobileInterstitialsProtoDesktopInterstitialsDetails(UniversalBaseModel):
    """
    An optional message that may contain details of the signals computation.
    """

    basic_info: typing_extensions.Annotated[
        typing.Optional[IndexingMobileInterstitialsProtoInterstitialBasicInfo],
        FieldMetadata(alias="basicInfo"),
        pydantic.Field(alias="basicInfo"),
    ] = None
    is_smeared_signal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSmearedSignal"),
        pydantic.Field(
            alias="isSmearedSignal",
            description='Indicates whether the signal value is "smeared", e.g. extrapolated from other URLs.',
        ),
    ] = None
    """
    Indicates whether the signal value is "smeared", e.g. extrapolated from other URLs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
