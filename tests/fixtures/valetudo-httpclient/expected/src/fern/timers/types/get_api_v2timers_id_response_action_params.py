

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2TimersIdResponseActionParams(UniversalBaseModel):
    """
    These vary depending on the Timer Type.
    """

    zone_id: typing.Optional[str] = None
    segment_ids: typing.Optional[typing.List[str]] = None
    goto_id: typing.Optional[str] = None
    iterations: typing.Optional[int] = None
    custom_order: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
