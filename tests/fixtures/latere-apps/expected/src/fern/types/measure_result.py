

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_app import AdminApp


class MeasureResult(UniversalBaseModel):
    app: AdminApp
    notice: typing.Optional[str] = pydantic.Field(default=None)
    """
    The owner's notice, `ntc_` and 26 characters, null when nothing changed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
