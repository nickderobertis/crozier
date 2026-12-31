

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExportsCreateRequestFilters(UniversalBaseModel):
    """
    Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id.
    """

    user_id: typing.Optional[str] = None
    agent_id: typing.Optional[str] = None
    app_id: typing.Optional[str] = None
    run_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
