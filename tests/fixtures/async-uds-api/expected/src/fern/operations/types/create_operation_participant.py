

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateOperationParticipant(UniversalBaseModel):
    """
    Customer information.
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customer UID in the UDS.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customer phone number.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
