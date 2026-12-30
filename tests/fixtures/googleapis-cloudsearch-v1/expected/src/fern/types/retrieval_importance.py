

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .retrieval_importance_importance import RetrievalImportanceImportance


class RetrievalImportance(UniversalBaseModel):
    importance: typing.Optional[RetrievalImportanceImportance] = pydantic.Field(default=None)
    """
    Indicates the ranking importance given to property when it is matched during retrieval. Once set, the token importance of a property cannot be changed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
