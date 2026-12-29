

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunPendingPermission(UniversalBaseModel):
    """
    A permission awaiting an answer, addressed by the run that raised it.
    """

    request_id: str
    run_id: str
    description: typing.Optional[str] = None
    request_status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
