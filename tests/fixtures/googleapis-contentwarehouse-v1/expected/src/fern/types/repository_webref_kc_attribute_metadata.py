

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefKcAttributeMetadata(UniversalBaseModel):
    """
    Metadata related to KC attributes and Question & Answer triggering. Next available tag: 2.
    """

    equivalent_attribute_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="equivalentAttributeId"),
        pydantic.Field(
            alias="equivalentAttributeId",
            description="Equivalent kc attribute id for the given entity if applicable. E.g. for Daughter (/m/029wnx) this will be 'kc:/people/person:daughter'.",
        ),
    ] = None
    """
    Equivalent kc attribute id for the given entity if applicable. E.g. for Daughter (/m/029wnx) this will be 'kc:/people/person:daughter'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
