

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelOut(UniversalBaseModel):
    """
    One model the user can pick.
    """

    key: str = pydantic.Field()
    """
    The value to send back on AskRequest.model: "gemma" | "qwen" | "gpt".
    """

    model_id: str = pydantic.Field()
    """
    What vLLM serves it as, e.g. google/gemma-4-31B-it.
    """

    notes: str = pydantic.Field()
    """
    Measured behaviour, shown as the row's one-line description.
    """

    context_window: int = pydantic.Field()
    """
    Tokens the model accepts. Currently the value measured into MODELS; it becomes the number vLLM reports once /v1/models is probed.
    """

    supports_thinking: bool = pydantic.Field()
    """
    Whether the thinking switch does anything for this model. False for models that ignore enable_thinking, or whose output is unusable with it on -- the UI disables the switch and says why rather than offering a toggle that changes nothing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
