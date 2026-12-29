

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deposits_delete_response_message import DepositsDeleteResponseMessage


class DepositsDeleteResponse(UniversalBaseModel):
    success: bool = pydantic.Field()
    """
    Always true on success
    """

    message: DepositsDeleteResponseMessage = pydantic.Field()
    """
    `Deleted` when removed; `Archived` when soft-deleted instead
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
