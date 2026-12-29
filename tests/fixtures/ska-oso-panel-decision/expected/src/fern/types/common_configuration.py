

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CommonConfiguration(UniversalBaseModel):
    """
    Class to hold the CSP sub-elements.

    :param subarray_id: an ID of sub-array device (optional)
    :param band_5_tuning: list of integer (optional)
    """

    subarray_id: typing.Optional[int] = None
    band5tuning: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="band_5_tuning"), pydantic.Field(alias="band_5_tuning")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
