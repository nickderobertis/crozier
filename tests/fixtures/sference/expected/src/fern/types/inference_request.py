

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InferenceRequest(UniversalBaseModel):
    custom_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    User-provided identifier for correlation.
    """

    body: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    OpenAI-style request body. Must include `model`. Accepts chat completions shape (`messages`) or Responses shape (`input`); Responses fields are normalized to chat format at create, then validated before enqueue.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
