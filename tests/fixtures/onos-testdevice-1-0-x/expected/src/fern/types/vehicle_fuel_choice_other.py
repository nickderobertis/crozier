

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VehicleFuelChoiceOther(UniversalBaseModel):
    """
    Other fuel
    """

    other_fuel_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="other-fuel-name"),
        pydantic.Field(
            alias="other-fuel-name",
            description="Other fuel type e.g. Hydrogen.\nIt is best practice to give a name that shows the case that's been\nchosen. Using a simply 'name' here would not give an intuitive hint\nof which case was being selected, since choice and case are omitted\nfrom the output",
        ),
    ] = None
    """
    Other fuel type e.g. Hydrogen.
    It is best practice to give a name that shows the case that's been
    chosen. Using a simply 'name' here would not give an intuitive hint
    of which case was being selected, since choice and case are omitted
    from the output
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
