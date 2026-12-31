

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v3resource_progress_entry_status import V3ResourceProgressEntryStatus


class V3ResourceProgressEntry(UniversalBaseModel):
    lineage_id: str
    type: str
    address: str
    name: typing.Optional[str] = None
    status: V3ResourceProgressEntryStatus
    target_id: typing.Optional[str] = None
    error_message: typing.Optional[str] = None
    error_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stable machine code for a failed resource, when config-engine threw a
    typed error. Keys a translation in the Blueprints UI; `error_message`
    is the English fallback when absent or unrecognised.
    """

    error_data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Interpolation values for the translated `error_code` message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
