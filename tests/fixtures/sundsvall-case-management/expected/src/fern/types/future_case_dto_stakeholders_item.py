

import typing

from .organization_dto import OrganizationDto
from .person_dto import PersonDto

FutureCaseDtoStakeholdersItem = typing.Union[OrganizationDto, PersonDto]
