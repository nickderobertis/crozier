

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GenerateTitleRequest(UniversalBaseModel):
    """
    Generate title request.

    Parameters are optional - if not provided, the backend will read
    from wire.jsonl automatically.
    """

    user_message: typing.Optional[str] = None
    assistant_response: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
