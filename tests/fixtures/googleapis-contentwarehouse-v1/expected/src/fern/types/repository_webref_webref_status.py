

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .util_status_proto import UtilStatusProto


class RepositoryWebrefWebrefStatus(UniversalBaseModel):
    data_epoch: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataEpoch"),
        pydantic.Field(
            alias="dataEpoch",
            description="The epoch of the Webref static data (the name-filter.data file). As of Dec 2020 in prod Goldmine (in webref_daily_full_model_static_data) this value is over from the alpha model static data, since this is where most of the parts come from. I.e. the value does not correspond to the actual model being used.",
        ),
    ] = None
    """
    The epoch of the Webref static data (the name-filter.data file). As of Dec 2020 in prod Goldmine (in webref_daily_full_model_static_data) this value is over from the alpha model static data, since this is where most of the parts come from. I.e. the value does not correspond to the actual model being used.
    """

    util_status: typing_extensions.Annotated[
        typing.Optional[UtilStatusProto],
        FieldMetadata(alias="utilStatus"),
        pydantic.Field(
            alias="utilStatus",
            description="Error that occurred during the annotation. This field is only populated by QRef (i.e. under QueryJoin.status) and never by WebRef (i.e. under WebrefEntities.status) anymore, which instead reports errors (and soon also taints) through standard Goldmine mechanisms.",
        ),
    ] = None
    """
    Error that occurred during the annotation. This field is only populated by QRef (i.e. under QueryJoin.status) and never by WebRef (i.e. under WebrefEntities.status) anymore, which instead reports errors (and soon also taints) through standard Goldmine mechanisms.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The version number of the annotator (the cl the binary was built from). Must be enabled via a command line flag. See also the Goldmine's indexing::annotations::AnnotationMeta proto.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
