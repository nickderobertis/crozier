

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fine_tune_dpo_method import FineTuneDpoMethod
from .fine_tune_method_type import FineTuneMethodType
from .fine_tune_supervised_method import FineTuneSupervisedMethod


class FineTuneMethod(UniversalBaseModel):
    """
    The method used for fine-tuning.
    """

    type: typing.Optional[FineTuneMethodType] = pydantic.Field(default=None)
    """
    The type of method. Is either `supervised` or `dpo`.
    """

    supervised: typing.Optional[FineTuneSupervisedMethod] = None
    dpo: typing.Optional[FineTuneDpoMethod] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
