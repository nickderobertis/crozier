

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .request_modification_base_model import RequestModificationBaseModel


class CancelChangeModificationModel(RequestModificationBaseModel):
    policy_document: typing.Optional[typing.Dict[str, typing.Any]] = None
    change_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
