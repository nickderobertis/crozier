

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity


class DataProductSdp(UniversalBaseModel):
    data_products_sdp_id: str = pydantic.Field()
    """
    Unique identifier for the Data Products SDP class
    """

    options: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Observatory options
    """

    observation_set_refs: typing.List[str] = pydantic.Field()
    """
    Observation
    """

    image_size: Quantity = pydantic.Field()
    """
    Image Size
    """

    pixel_size: Quantity = pydantic.Field()
    """
    Pixel Size
    """

    weighting: str = pydantic.Field()
    """
    Weighting
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
