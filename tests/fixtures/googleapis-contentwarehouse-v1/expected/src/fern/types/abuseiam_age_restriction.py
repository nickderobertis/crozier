

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AbuseiamAgeRestriction(UniversalBaseModel):
    age_years: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ageYears"),
        pydantic.Field(
            alias="ageYears",
            description="This restriction applies if the user is between [min_age_years, age_years) years old.",
        ),
    ] = None
    """
    This restriction applies if the user is between [min_age_years, age_years) years old.
    """

    min_age_years: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minAgeYears"), pydantic.Field(alias="minAgeYears")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
