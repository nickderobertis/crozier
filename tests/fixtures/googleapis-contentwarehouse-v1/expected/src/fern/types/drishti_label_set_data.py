

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_feature_extra import DrishtiFeatureExtra


class DrishtiLabelSetData(UniversalBaseModel):
    extra: typing.Optional[typing.List[DrishtiFeatureExtra]] = None
    general_extra: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureExtra], FieldMetadata(alias="generalExtra"), pydantic.Field(alias="generalExtra")
    ] = None
    target_class: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="targetClass"), pydantic.Field(alias="targetClass")
    ] = None
    target_class_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="targetClassName"),
        pydantic.Field(alias="targetClassName"),
    ] = None
    target_value: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="targetValue"), pydantic.Field(alias="targetValue")
    ] = None
    target_weight: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="targetWeight"), pydantic.Field(alias="targetWeight")
    ] = None
    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    Weight assigned to this set of labels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
