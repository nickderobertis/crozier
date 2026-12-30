

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .associate_id_type import AssociateIdType


class AssociateId(UniversalBaseModel):
    type: typing.Optional[AssociateIdType] = None
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value for the identifier.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
