

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .partnership_create_request_data_attributes import PartnershipCreateRequestDataAttributes
from .partnership_create_request_data_type import PartnershipCreateRequestDataType


class PartnershipCreateRequestData(UniversalBaseModel):
    """
    A partnership
    """

    type: PartnershipCreateRequestDataType
    attributes: PartnershipCreateRequestDataAttributes = pydantic.Field()
    """
    A partnership request attributes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
