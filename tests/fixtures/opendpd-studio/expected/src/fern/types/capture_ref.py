

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CaptureRef(UniversalBaseModel):
    """
    A capture file under ``<workspace>/imports`` (an upload or a copied file); never an arbitrary path.
    """

    columns: typing.Optional[typing.List[typing.Any]] = None
    declared_output_power_dbm: typing.Optional[float] = None
    path: str
    sha256: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
