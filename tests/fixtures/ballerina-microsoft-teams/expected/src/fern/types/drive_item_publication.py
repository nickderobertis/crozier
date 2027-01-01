

import typing

from .publication_facet import PublicationFacet

DriveItemPublication = typing.Union[PublicationFacet, typing.Optional[typing.Dict[str, typing.Any]]]
