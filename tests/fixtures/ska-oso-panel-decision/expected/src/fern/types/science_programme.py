

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .data_product_sdp import DataProductSdp
from .data_product_src import DataProductSrc
from .observation_sets import ObservationSets
from .result import Result
from .target import Target


class ScienceProgramme(UniversalBaseModel):
    observation_sets: typing.Optional[typing.List[ObservationSets]] = pydantic.Field(default=None)
    """
    List of observations associated with the proposal
    """

    targets: typing.Optional[typing.List[Target]] = pydantic.Field(default=None)
    """
    List of targets associated with the proposal
    """

    data_product_sdps: typing.Optional[typing.List[DataProductSdp]] = pydantic.Field(default=None)
    """
    List of data products associated with the SDP
    """

    data_product_src_nets: typing.Optional[typing.List[DataProductSrc]] = pydantic.Field(default=None)
    """
    List of data products associated with the SRC-Net
    """

    result_details: typing.Optional[typing.List[Result]] = pydantic.Field(default=None)
    """
    List of target/observation set combinations with SensCalc results
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
