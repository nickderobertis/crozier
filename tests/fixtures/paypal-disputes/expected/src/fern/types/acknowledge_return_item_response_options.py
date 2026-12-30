

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .acknowledgement_type_list import AcknowledgementTypeList


class AcknowledgeReturnItemResponseOptions(UniversalBaseModel):
    """
    The allowed response options when the seller acknowledges that the buyer has returned an item for the dispute.
    """

    acknowledgement_types: typing.Optional[AcknowledgementTypeList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
