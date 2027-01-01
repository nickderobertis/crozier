

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StatusDefinition(UniversalBaseModel):
    """
    An allowed status for an errand type — the stored code plus its human-readable label.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The status code stored on the errand
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Human-readable label for the status"),
    ] = None
    """
    Human-readable label for the status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
