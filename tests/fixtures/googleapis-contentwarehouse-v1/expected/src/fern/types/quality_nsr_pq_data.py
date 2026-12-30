

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_nsr_pq_data_subchunk_data import QualityNsrPqDataSubchunkData
from .quality_nsr_versioned_float_signal import QualityNsrVersionedFloatSignal


class QualityNsrPqData(UniversalBaseModel):
    """
    Next id: 18
    """

    chard: typing.Optional[int] = pydantic.Field(default=None)
    """
    URL-level chard prediction (encoded as an int).
    """

    delta_autopilot_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="deltaAutopilotScore"), pydantic.Field(alias="deltaAutopilotScore")
    ] = None
    delta_link_incoming: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="deltaLinkIncoming"), pydantic.Field(alias="deltaLinkIncoming")
    ] = None
    delta_link_outgoing: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="deltaLinkOutgoing"), pydantic.Field(alias="deltaLinkOutgoing")
    ] = None
    delta_page_quality: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deltaPageQuality"),
        pydantic.Field(alias="deltaPageQuality", description="The delta score of the URL-level quality predictor."),
    ] = None
    """
    The delta score of the URL-level quality predictor.
    """

    delta_subchunk_adjustment: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deltaSubchunkAdjustment"),
        pydantic.Field(
            alias="deltaSubchunkAdjustment",
            description="Total deltaNSR adjustment based on subchunks. This is a page-level adjustment (subchunks are retrieved based on the page classification).",
        ),
    ] = None
    """
    Total deltaNSR adjustment based on subchunks. This is a page-level adjustment (subchunks are retrieved based on the page classification).
    """

    keto: typing.Optional[typing.List[QualityNsrVersionedFloatSignal]] = pydantic.Field(default=None)
    """
    Keto score.
    """

    link_incoming: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="linkIncoming"), pydantic.Field(alias="linkIncoming")
    ] = None
    link_outgoing: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="linkOutgoing"), pydantic.Field(alias="linkOutgoing")
    ] = None
    num_offdomain_anchors: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numOffdomainAnchors"),
        pydantic.Field(
            alias="numOffdomainAnchors",
            description="The total number of offdomain anchors seen by the NSR pipeline for this page.",
        ),
    ] = None
    """
    The total number of offdomain anchors seen by the NSR pipeline for this page.
    """

    page2vec_lq: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="page2vecLq"), pydantic.Field(alias="page2vecLq")
    ] = None
    subchunk_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrPqDataSubchunkData]],
        FieldMetadata(alias="subchunkData"),
        pydantic.Field(alias="subchunkData"),
    ] = None
    tofu: typing.Optional[float] = pydantic.Field(default=None)
    """
    URL-level tofu prediction.
    """

    url_autopilot_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="urlAutopilotScore"), pydantic.Field(alias="urlAutopilotScore")
    ] = None
    vlq: typing.Optional[float] = pydantic.Field(default=None)
    """
    URL-level score of the VLQ model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
