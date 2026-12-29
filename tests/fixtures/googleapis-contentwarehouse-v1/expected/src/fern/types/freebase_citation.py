

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FreebaseCitation(UniversalBaseModel):
    """
    Citation contains the information needed to correctly attribute the source of data.
    """

    dataset: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mid of the dataset.
    """

    is_attribution_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAttributionRequired"),
        pydantic.Field(
            alias="isAttributionRequired",
            description="If set to true, the citation is required to be displayed when the data is used.",
        ),
    ] = None
    """
    If set to true, the citation is required to be displayed when the data is used.
    """

    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the project of the data's origin.
    """

    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the provider of this information.
    """

    statement: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human readable statement of attribution.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Uri link associated with this data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
