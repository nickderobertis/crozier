

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMdvcMetadataPerVerticalVerticalName(enum.StrEnum):
    """
    Name of the vertical this message is about.
    """

    UNKNOWN = "UNKNOWN"
    CARS = "CARS"
    CVG = "CVG"
    PRODUCTS = "PRODUCTS"
    CHAINS = "CHAINS"
    MOVIES = "MOVIES"
    SPORTS_TEAM = "SPORTS_TEAM"
    EXAMS = "EXAMS"
    MOTORCYCLES = "MOTORCYCLES"
    SONGS = "SONGS"
    EDUCATION = "EDUCATION"
    EVENTS = "EVENTS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        cars: typing.Callable[[], T_Result],
        cvg: typing.Callable[[], T_Result],
        products: typing.Callable[[], T_Result],
        chains: typing.Callable[[], T_Result],
        movies: typing.Callable[[], T_Result],
        sports_team: typing.Callable[[], T_Result],
        exams: typing.Callable[[], T_Result],
        motorcycles: typing.Callable[[], T_Result],
        songs: typing.Callable[[], T_Result],
        education: typing.Callable[[], T_Result],
        events: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.UNKNOWN:
            return unknown()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.CARS:
            return cars()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.CVG:
            return cvg()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.PRODUCTS:
            return products()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.CHAINS:
            return chains()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.MOVIES:
            return movies()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.SPORTS_TEAM:
            return sports_team()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.EXAMS:
            return exams()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.MOTORCYCLES:
            return motorcycles()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.SONGS:
            return songs()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.EDUCATION:
            return education()
        if self is RepositoryWebrefMdvcMetadataPerVerticalVerticalName.EVENTS:
            return events()
