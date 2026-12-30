

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_feature_extra import DrishtiFeatureExtra


class DrishtiIndexedFeatureData(UniversalBaseModel):
    extra: typing.Optional[typing.List[DrishtiFeatureExtra]] = pydantic.Field(default=None)
    """
    If extra is present it must be of the same length as index and value.
    """

    general_extra: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureExtra], FieldMetadata(alias="generalExtra"), pydantic.Field(alias="generalExtra")
    ] = None
    index: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Indexed data. index and value must be of the same length.
    """

    value: typing.Optional[typing.List[float]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
