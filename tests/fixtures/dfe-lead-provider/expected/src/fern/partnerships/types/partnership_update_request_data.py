

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .partnership_update_request_data_attributes import PartnershipUpdateRequestDataAttributes
from .partnership_update_request_data_type import PartnershipUpdateRequestDataType


class PartnershipUpdateRequestData(UniversalBaseModel):
    """
    A partnership update
    """

    type: PartnershipUpdateRequestDataType
    attributes: PartnershipUpdateRequestDataAttributes = pydantic.Field()
    """
    A partnership update request attributes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
