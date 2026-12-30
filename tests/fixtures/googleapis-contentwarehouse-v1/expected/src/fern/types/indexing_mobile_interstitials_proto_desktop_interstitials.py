

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_mobile_interstitials_proto_desktop_interstitials_details import (
    IndexingMobileInterstitialsProtoDesktopInterstitialsDetails,
)
from .indexing_url_pattern_url_tree_url_tree import IndexingUrlPatternUrlTreeUrlTree


class IndexingMobileInterstitialsProtoDesktopInterstitials(UniversalBaseModel):
    """
    Desktop interstitials signal. The message contains both fields for site-level signal lookup in Index Signals (go/index-signals) and fields for final attachment in DocJoin.
    """

    details: typing.Optional[typing.List[IndexingMobileInterstitialsProtoDesktopInterstitialsDetails]] = None
    pipeline_epoch: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pipelineEpoch"),
        pydantic.Field(
            alias="pipelineEpoch", description="Epoch of the interstitial offline pipeline generating this signal."
        ),
    ] = None
    """
    Epoch of the interstitial offline pipeline generating this signal.
    """

    pipeline_pattern: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pipelinePattern"),
        pydantic.Field(
            alias="pipelinePattern",
            description="If present, pipeline_pattern identifies the cluster of URLs for which the signal value was smeared.",
        ),
    ] = None
    """
    If present, pipeline_pattern identifies the cluster of URLs for which the signal value was smeared.
    """

    url_tree: typing_extensions.Annotated[
        typing.Optional[IndexingUrlPatternUrlTreeUrlTree],
        FieldMetadata(alias="urlTree"),
        pydantic.Field(
            alias="urlTree",
            description="URL tree of interstitial patterns belong to the host, to be used as site-level signal in Index Signals. A pattern may contain a payload InterstitialPatternPayload, which will indicate the violated interstitial types of this pattern.",
        ),
    ] = None
    """
    URL tree of interstitial patterns belong to the host, to be used as site-level signal in Index Signals. A pattern may contain a payload InterstitialPatternPayload, which will indicate the violated interstitial types of this pattern.
    """

    violates_desktop_interstitial_policy: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="violatesDesktopInterstitialPolicy"),
        pydantic.Field(
            alias="violatesDesktopInterstitialPolicy",
            description="Overall policy violation status. If this is true, at least one of the InterstitialSignal below indicates a violation.",
        ),
    ] = None
    """
    Overall policy violation status. If this is true, at least one of the InterstitialSignal below indicates a violation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
