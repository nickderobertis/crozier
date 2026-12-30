

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OceanDocTagContributor(UniversalBaseModel):
    """
    The composite descriptor of the contributors that should be known to search and front end. Both fields are required. Replaces authors and editors strings.
    """

    name: typing.Optional[str] = None
    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    ContributionType enum from ocean/metadata/metadata_enums.proto Note that we pick only the "highest-ranking" contribution (i.e. writer and editor would collapse to "writer".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
