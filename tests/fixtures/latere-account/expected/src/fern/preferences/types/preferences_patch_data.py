

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PreferencesPatchData(UniversalBaseModel):
    zero_retention: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Zero data retention: `true` sends the model requests of the person's sessions, own API keys and personal Parsing only to endpoints that keep nothing of them, and every session they hold and key they own takes it at once; `null` returns it to `false`, which releases their keys and no session that took it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
