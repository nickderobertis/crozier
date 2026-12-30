

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.charsuite import Charsuite
from ..types.image_source import ImageSource
from ..types.page_text_state import PageTextState
from ..types.project import Project
from ..types.project_artifacts import ProjectArtifacts
from ..types.project_comment_format import ProjectCommentFormat
from ..types.project_page import ProjectPage
from ..types.project_page_detail import ProjectPageDetail
from ..types.project_page_index import ProjectPageIndex
from ..types.project_transition import ProjectTransition
from ..types.proof_page import ProofPage
from ..types.special_day import SpecialDay
from ..types.wordlist import Wordlist
from .raw_client import AsyncRawProjectClient, RawProjectClient
from .types.get_projects_projectid_pickersets_response_item import GetProjectsProjectidPickersetsResponseItem
from .types.get_projects_projectid_wordlists_type_request_type import GetProjectsProjectidWordlistsTypeRequestType
from .types.put_projects_projectid_pages_pagename_reportbad_request_reason import (
    PutProjectsProjectidPagesPagenameReportbadRequestReason,
)
from .types.put_projects_projectid_pages_pagename_response import PutProjectsProjectidPagesPagenameResponse
from .types.put_projects_projectid_validatetext_response import PutProjectsProjectidValidatetextResponse
from .types.put_projects_projectid_wordcheck_response import PutProjectsProjectidWordcheckResponse
from .types.put_projects_projectid_wordlists_type_request_type import PutProjectsProjectidWordlistsTypeRequestType


OMIT = typing.cast(typing.Any, ...)


class ProjectClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectClient
        """
        return self._raw_client

    def get_projects(
        self,
        *,
        projectid: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        languages: typing.Optional[str] = None,
        genre: typing.Optional[str] = None,
        difficulty: typing.Optional[str] = None,
        special_day: typing.Optional[str] = None,
        project_manager: typing.Optional[str] = None,
        pg_ebook_number: typing.Optional[int] = None,
        state: typing.Optional[str] = None,
        in_smoothreading: typing.Optional[bool] = None,
        field: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Project]:
        """
        Search for projects. <br><br> If different parameters are included they are ANDed together. To send multiple values of the same parameter to OR together, append the name with [] (e.g. projectid[]). <br><br> Results are paginated with a default page size of 20 and can be controlled with the `page` and `per_page` query parameters. See also the `X-Results-Total` and `Links` headers in the response.

        Parameters
        ----------
        projectid : typing.Optional[str]

        title : typing.Optional[str]
            Title is treated as a subsearch

        author : typing.Optional[str]
            Author is treated as a subsearch

        languages : typing.Optional[str]
            Languages is treated as a subsearch

        genre : typing.Optional[str]

        difficulty : typing.Optional[str]

        special_day : typing.Optional[str]

        project_manager : typing.Optional[str]

        pg_ebook_number : typing.Optional[int]

        state : typing.Optional[str]

        in_smoothreading : typing.Optional[bool]

        field : typing.Optional[str]
            Field to return, if not set all fields are returned. To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        page : typing.Optional[int]
            Page of results to return

        per_page : typing.Optional[int]
            Number of entries per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Project]
            List of projects found in search

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects()
        """
        _response = self._raw_client.get_projects(
            projectid=projectid,
            title=title,
            author=author,
            languages=languages,
            genre=genre,
            difficulty=difficulty,
            special_day=special_day,
            project_manager=project_manager,
            pg_ebook_number=pg_ebook_number,
            state=state,
            in_smoothreading=in_smoothreading,
            field=field,
            page=page,
            per_page=per_page,
            request_options=request_options,
        )
        return _response.data

    def post_projects(
        self,
        *,
        title: str,
        author: str,
        languages: typing.Sequence[str],
        genre: str,
        difficulty: str,
        project_manager: str,
        image_source: str,
        character_suites: typing.Sequence[str],
        projectid: typing.Optional[str] = OMIT,
        special_day: typing.Optional[str] = OMIT,
        post_processor: typing.Optional[str] = OMIT,
        post_process_verifier: typing.Optional[str] = OMIT,
        image_preparer: typing.Optional[str] = OMIT,
        text_preparer: typing.Optional[str] = OMIT,
        pg_ebook_number: typing.Optional[int] = OMIT,
        comments: typing.Optional[str] = OMIT,
        comment_format: typing.Optional[ProjectCommentFormat] = OMIT,
        clearance: typing.Optional[str] = OMIT,
        custom_characters: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        pages_available: typing.Optional[int] = OMIT,
        pages_total: typing.Optional[int] = OMIT,
        last_state_change_time: typing.Optional[str] = OMIT,
        last_page_done_time: typing.Optional[str] = OMIT,
        last_edit_time: typing.Optional[str] = OMIT,
        smoothread_deadline: typing.Optional[str] = OMIT,
        forum_url: typing.Optional[str] = OMIT,
        round_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Create a new project.

        Parameters
        ----------
        title : str

        author : str

        languages : typing.Sequence[str]

        genre : str

        difficulty : str

        project_manager : str

        image_source : str

        character_suites : typing.Sequence[str]

        projectid : typing.Optional[str]

        special_day : typing.Optional[str]

        post_processor : typing.Optional[str]

        post_process_verifier : typing.Optional[str]

        image_preparer : typing.Optional[str]

        text_preparer : typing.Optional[str]

        pg_ebook_number : typing.Optional[int]

        comments : typing.Optional[str]

        comment_format : typing.Optional[ProjectCommentFormat]

        clearance : typing.Optional[str]
            This field will not be included if the requestor is not authorized to see it

        custom_characters : typing.Optional[str]

        state : typing.Optional[str]

        pages_available : typing.Optional[int]

        pages_total : typing.Optional[int]

        last_state_change_time : typing.Optional[str]

        last_page_done_time : typing.Optional[str]

        last_edit_time : typing.Optional[str]

        smoothread_deadline : typing.Optional[str]

        forum_url : typing.Optional[str]

        round_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Created project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.post_projects(
            title="title",
            author="author",
            languages=["languages"],
            genre="genre",
            difficulty="difficulty",
            project_manager="project_manager",
            image_source="image_source",
            character_suites=["character_suites"],
        )
        """
        _response = self._raw_client.post_projects(
            title=title,
            author=author,
            languages=languages,
            genre=genre,
            difficulty=difficulty,
            project_manager=project_manager,
            image_source=image_source,
            character_suites=character_suites,
            projectid=projectid,
            special_day=special_day,
            post_processor=post_processor,
            post_process_verifier=post_process_verifier,
            image_preparer=image_preparer,
            text_preparer=text_preparer,
            pg_ebook_number=pg_ebook_number,
            comments=comments,
            comment_format=comment_format,
            clearance=clearance,
            custom_characters=custom_characters,
            state=state,
            pages_available=pages_available,
            pages_total=pages_total,
            last_state_change_time=last_state_change_time,
            last_page_done_time=last_page_done_time,
            last_edit_time=last_edit_time,
            smoothread_deadline=smoothread_deadline,
            forum_url=forum_url,
            round_type=round_type,
            request_options=request_options,
        )
        return _response.data

    def get_projects_charsuites(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Charsuite]:
        """
        Returns a list of valid project character suites

        Parameters
        ----------
        enabled : typing.Optional[bool]
            Only return enabled character suites

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Charsuite]
            List of valid character suites

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_charsuites()
        """
        _response = self._raw_client.get_projects_charsuites(enabled=enabled, request_options=request_options)
        return _response.data

    def get_projects_difficulties(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid project difficulties

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of difficulties

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_difficulties()
        """
        _response = self._raw_client.get_projects_difficulties(request_options=request_options)
        return _response.data

    def get_projects_genres(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid project genres

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of genres

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_genres()
        """
        _response = self._raw_client.get_projects_genres(request_options=request_options)
        return _response.data

    def get_projects_imagesources(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ImageSource]:
        """
        Returns a list of valid project image sources

        Parameters
        ----------
        enabled : typing.Optional[bool]
            Only return enabled image sources

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImageSource]
            List of valid image sources

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_imagesources()
        """
        _response = self._raw_client.get_projects_imagesources(enabled=enabled, request_options=request_options)
        return _response.data

    def get_projects_languages(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid project languages

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of languages

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_languages()
        """
        _response = self._raw_client.get_projects_languages(request_options=request_options)
        return _response.data

    def get_projects_pagerounds(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid page rounds

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of page rounds

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_pagerounds()
        """
        _response = self._raw_client.get_projects_pagerounds(request_options=request_options)
        return _response.data

    def get_projects_specialdays(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SpecialDay]:
        """
        Returns a list of valid special days

        Parameters
        ----------
        enabled : typing.Optional[bool]
            Only return enabled special days

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpecialDay]
            List of special days

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_specialdays()
        """
        _response = self._raw_client.get_projects_specialdays(enabled=enabled, request_options=request_options)
        return _response.data

    def get_projects_states(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid project states

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of states

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_states()
        """
        _response = self._raw_client.get_projects_states(request_options=request_options)
        return _response.data

    def get_projects_holdstates(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of holdable project states

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of holdable states

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_holdstates()
        """
        _response = self._raw_client.get_projects_holdstates(request_options=request_options)
        return _response.data

    def get_projects_projectid(
        self,
        projectid: str,
        *,
        field: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Returns details about a project

        Parameters
        ----------
        projectid : str
            ID of project to return

        field : typing.Optional[str]
            Field to return, if not set all fields are returned. To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            project response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid(
            projectid="projectid",
        )
        """
        _response = self._raw_client.get_projects_projectid(projectid, field=field, request_options=request_options)
        return _response.data

    def put_projects_projectid(
        self,
        projectid_: str,
        *,
        title: str,
        author: str,
        languages: typing.Sequence[str],
        genre: str,
        difficulty: str,
        project_manager: str,
        image_source: str,
        character_suites: typing.Sequence[str],
        projectid: typing.Optional[str] = OMIT,
        special_day: typing.Optional[str] = OMIT,
        post_processor: typing.Optional[str] = OMIT,
        post_process_verifier: typing.Optional[str] = OMIT,
        image_preparer: typing.Optional[str] = OMIT,
        text_preparer: typing.Optional[str] = OMIT,
        pg_ebook_number: typing.Optional[int] = OMIT,
        comments: typing.Optional[str] = OMIT,
        comment_format: typing.Optional[ProjectCommentFormat] = OMIT,
        clearance: typing.Optional[str] = OMIT,
        custom_characters: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        pages_available: typing.Optional[int] = OMIT,
        pages_total: typing.Optional[int] = OMIT,
        last_state_change_time: typing.Optional[str] = OMIT,
        last_page_done_time: typing.Optional[str] = OMIT,
        last_edit_time: typing.Optional[str] = OMIT,
        smoothread_deadline: typing.Optional[str] = OMIT,
        forum_url: typing.Optional[str] = OMIT,
        round_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Update an existing project. A partial object can be sent and only those fields included will be updated.

        Parameters
        ----------
        projectid_ : str
            ID of project to update

        title : str

        author : str

        languages : typing.Sequence[str]

        genre : str

        difficulty : str

        project_manager : str

        image_source : str

        character_suites : typing.Sequence[str]

        projectid : typing.Optional[str]

        special_day : typing.Optional[str]

        post_processor : typing.Optional[str]

        post_process_verifier : typing.Optional[str]

        image_preparer : typing.Optional[str]

        text_preparer : typing.Optional[str]

        pg_ebook_number : typing.Optional[int]

        comments : typing.Optional[str]

        comment_format : typing.Optional[ProjectCommentFormat]

        clearance : typing.Optional[str]
            This field will not be included if the requestor is not authorized to see it

        custom_characters : typing.Optional[str]

        state : typing.Optional[str]

        pages_available : typing.Optional[int]

        pages_total : typing.Optional[int]

        last_state_change_time : typing.Optional[str]

        last_page_done_time : typing.Optional[str]

        last_edit_time : typing.Optional[str]

        smoothread_deadline : typing.Optional[str]

        forum_url : typing.Optional[str]

        round_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Updated project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid(
            projectid_="projectid",
            title="title",
            author="author",
            languages=["languages"],
            genre="genre",
            difficulty="difficulty",
            project_manager="project_manager",
            image_source="image_source",
            character_suites=["character_suites"],
        )
        """
        _response = self._raw_client.put_projects_projectid(
            projectid_,
            title=title,
            author=author,
            languages=languages,
            genre=genre,
            difficulty=difficulty,
            project_manager=project_manager,
            image_source=image_source,
            character_suites=character_suites,
            projectid=projectid,
            special_day=special_day,
            post_processor=post_processor,
            post_process_verifier=post_process_verifier,
            image_preparer=image_preparer,
            text_preparer=text_preparer,
            pg_ebook_number=pg_ebook_number,
            comments=comments,
            comment_format=comment_format,
            clearance=clearance,
            custom_characters=custom_characters,
            state=state,
            pages_available=pages_available,
            pages_total=pages_total,
            last_state_change_time=last_state_change_time,
            last_page_done_time=last_page_done_time,
            last_edit_time=last_edit_time,
            smoothread_deadline=smoothread_deadline,
            forum_url=forum_url,
            round_type=round_type,
            request_options=request_options,
        )
        return _response.data

    def get_projects_projectid_artifacts_stage(
        self, projectid: str, stage: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectArtifacts:
        """
        Gets the project artifacts for the given stage.

        Parameters
        ----------
        projectid : str
            ID of project

        stage : str
            Project stage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectArtifacts
            Requested project artifacts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_artifacts_stage(
            projectid="projectid",
            stage="stage",
        )
        """
        _response = self._raw_client.get_projects_projectid_artifacts_stage(
            projectid, stage, request_options=request_options
        )
        return _response.data

    def get_projects_projectid_holdstates(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Returns a list of hold states for the project

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of current project hold states

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_holdstates(
            projectid="projectid",
        )
        """
        _response = self._raw_client.get_projects_projectid_holdstates(projectid, request_options=request_options)
        return _response.data

    def put_projects_projectid_holdstates(
        self, projectid: str, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Sets the holdable states for a project

        Parameters
        ----------
        projectid : str
            ID of project

        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of current project hold states

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_holdstates(
            projectid="projectid",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.put_projects_projectid_holdstates(
            projectid, request=request, request_options=request_options
        )
        return _response.data

    def get_projects_projectid_wordlists_type(
        self,
        projectid: str,
        type: GetProjectsProjectidWordlistsTypeRequestType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Wordlist:
        """
        Gets a project's word list

        Parameters
        ----------
        projectid : str
            ID of project

        type : GetProjectsProjectidWordlistsTypeRequestType
            Word list type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Wordlist
            Requested project word list

        Examples
        --------
        from fern.project import GetProjectsProjectidWordlistsTypeRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_wordlists_type(
            projectid="projectid",
            type=GetProjectsProjectidWordlistsTypeRequestType.GOOD,
        )
        """
        _response = self._raw_client.get_projects_projectid_wordlists_type(
            projectid, type, request_options=request_options
        )
        return _response.data

    def put_projects_projectid_wordlists_type(
        self,
        projectid: str,
        type: PutProjectsProjectidWordlistsTypeRequestType,
        *,
        request: Wordlist,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replaces a project's word list

        Parameters
        ----------
        projectid : str
            ID of project

        type : PutProjectsProjectidWordlistsTypeRequestType
            Word list type

        request : Wordlist

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.project import PutProjectsProjectidWordlistsTypeRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_wordlists_type(
            projectid="projectid",
            type=PutProjectsProjectidWordlistsTypeRequestType.GOOD,
            request=["string"],
        )
        """
        _response = self._raw_client.put_projects_projectid_wordlists_type(
            projectid, type, request=request, request_options=request_options
        )
        return _response.data

    def get_projects_projectid_pages(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectPageIndex]:
        """
        Gets a list of project pages

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectPageIndex]
            List of a project's page names

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_pages(
            projectid="projectid",
        )
        """
        _response = self._raw_client.get_projects_projectid_pages(projectid, request_options=request_options)
        return _response.data

    def get_projects_projectid_pagedetails(
        self,
        projectid: str,
        *,
        pageroundid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ProjectPageDetail]:
        """
        Gets all details about a project's pages

        Parameters
        ----------
        projectid : str
            ID of project

        pageroundid : typing.Optional[str]
            Page round IDs to return, if not set all page rounds are returned. To request multiple page rounds, append with [] and pass one per desired page round (e.g. pageroundid[]=OCR&pageroundid[]=P3).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectPageDetail]
            Page details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_pagedetails(
            projectid="projectid",
        )
        """
        _response = self._raw_client.get_projects_projectid_pagedetails(
            projectid, pageroundid=pageroundid, request_options=request_options
        )
        return _response.data

    def get_projects_projectid_pages_pagename_pagerounds_pageroundid(
        self,
        projectid: str,
        pagename: str,
        pageroundid: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectPage:
        """
        Gets a project page text in a given pageround

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        pageroundid : str
            Page round ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectPage
            Project page information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_pages_pagename_pagerounds_pageroundid(
            projectid="projectid",
            pagename="pagename",
            pageroundid="pageroundid",
        )
        """
        _response = self._raw_client.get_projects_projectid_pages_pagename_pagerounds_pageroundid(
            projectid, pagename, pageroundid, request_options=request_options
        )
        return _response.data

    def get_projects_projectid_transitions(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectTransition]:
        """
        Gets a list of a project's transitions

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectTransition]
            List of a project's transitions, ordered by ascending time

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_transitions(
            projectid="projectid",
        )
        """
        _response = self._raw_client.get_projects_projectid_transitions(projectid, request_options=request_options)
        return _response.data

    def put_projects_projectid_checkout(
        self, projectid: str, *, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ProofPage:
        """
        Check out a page for proofreading and return page-level details (current text, image name, etc).

        Parameters
        ----------
        projectid : str
            ID of project

        state : str
            Project state

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProofPage
            page data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_checkout(
            projectid="projectid",
            state="state",
        )
        """
        _response = self._raw_client.put_projects_projectid_checkout(
            projectid, state=state, request_options=request_options
        )
        return _response.data

    def put_projects_projectid_validatetext(
        self,
        projectid: str,
        *,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutProjectsProjectidValidatetextResponse:
        """
        Checks the given text for invalid characters and returns any found with their names

        Parameters
        ----------
        projectid : str
            ID of project

        text : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutProjectsProjectidValidatetextResponse
            invalid characters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_validatetext(
            projectid="projectid",
        )
        """
        _response = self._raw_client.put_projects_projectid_validatetext(
            projectid, text=text, request_options=request_options
        )
        return _response.data

    def put_projects_projectid_wordcheck(
        self,
        projectid: str,
        *,
        text: typing.Optional[str] = OMIT,
        accepted_words: typing.Optional[typing.Sequence[str]] = OMIT,
        languages: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutProjectsProjectidWordcheckResponse:
        """
        Checks the given text for bad words, returns an array of bad words with their type and an array of messages

        Parameters
        ----------
        projectid : str
            ID of project

        text : typing.Optional[str]

        accepted_words : typing.Optional[typing.Sequence[str]]

        languages : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutProjectsProjectidWordcheckResponse
            wordcheck data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_wordcheck(
            projectid="projectid",
        )
        """
        _response = self._raw_client.put_projects_projectid_wordcheck(
            projectid, text=text, accepted_words=accepted_words, languages=languages, request_options=request_options
        )
        return _response.data

    def get_projects_projectid_pickersets(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetProjectsProjectidPickersetsResponseItem]:
        """
        Gets pickersets for the project including utf8 character names

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetProjectsProjectidPickersetsResponseItem]
            picker data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_pickersets(
            projectid="projectid",
        )
        """
        _response = self._raw_client.get_projects_projectid_pickersets(projectid, request_options=request_options)
        return _response.data

    def get_projects_projectid_pages_pagename(
        self, projectid: str, pagename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PageTextState:
        """
        Get page text and state

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageTextState
            Page data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.get_projects_projectid_pages_pagename(
            projectid="projectid",
            pagename="pagename",
        )
        """
        _response = self._raw_client.get_projects_projectid_pages_pagename(
            projectid, pagename, request_options=request_options
        )
        return _response.data

    def put_projects_projectid_pages_pagename(
        self,
        projectid: str,
        pagename: str,
        *,
        state: str,
        pagestate: str,
        pageaction: str,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutProjectsProjectidPagesPagenameResponse:
        """
        Various operations on the page as determined by the 'pageaction' parameter

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        state : str
            Project state

        pagestate : str
            Page state

        pageaction : str
            Action to perform on the page. <br><br> resume - The page state can be 'out', 'temp' or 'saved'. If the state is 'saved' it is changed to 'temp'. Returns page-level details (current text, image name, etc). Response:- proof_page object. <br><br> checkin - Checks the page for invalid characters and if valid, saves it as done. Response:- checkin_response object. <br><br> save - Checks the page for invalid characters and if valid, saves it as in progress. Response:- page_text_state object. <br><br> revert - Checks the page for invalid characters and if valid, saves it as in progress. Response:- page_text_state object. <br><br> abandon - Returns the page to the round, response:- none.

        text : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutProjectsProjectidPagesPagenameResponse
            Page data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_pages_pagename(
            projectid="projectid",
            pagename="pagename",
            state="state",
            pagestate="pagestate",
            pageaction="pageaction",
        )
        """
        _response = self._raw_client.put_projects_projectid_pages_pagename(
            projectid,
            pagename,
            state=state,
            pagestate=pagestate,
            pageaction=pageaction,
            text=text,
            request_options=request_options,
        )
        return _response.data

    def put_projects_projectid_pages_pagename_formatpreview(
        self, projectid: str, pagename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Report Format Preview usage

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_pages_pagename_formatpreview(
            projectid="projectid",
            pagename="pagename",
        )
        """
        _response = self._raw_client.put_projects_projectid_pages_pagename_formatpreview(
            projectid, pagename, request_options=request_options
        )
        return _response.data

    def put_projects_projectid_pages_pagename_wordcheck(
        self,
        projectid: str,
        pagename: str,
        *,
        accepted_words: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Report WordCheck usage and results

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        accepted_words : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_pages_pagename_wordcheck(
            projectid="projectid",
            pagename="pagename",
        )
        """
        _response = self._raw_client.put_projects_projectid_pages_pagename_wordcheck(
            projectid, pagename, accepted_words=accepted_words, request_options=request_options
        )
        return _response.data

    def put_projects_projectid_pages_pagename_reportbad(
        self,
        projectid: str,
        pagename: str,
        *,
        reason: typing.Optional[PutProjectsProjectidPagesPagenameReportbadRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Mark a page as bad

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        reason : typing.Optional[PutProjectsProjectidPagesPagenameReportbadRequestReason]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.put_projects_projectid_pages_pagename_reportbad(
            projectid="projectid",
            pagename="pagename",
        )
        """
        _response = self._raw_client.put_projects_projectid_pages_pagename_reportbad(
            projectid, pagename, reason=reason, request_options=request_options
        )
        return _response.data


class AsyncProjectClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectClient
        """
        return self._raw_client

    async def get_projects(
        self,
        *,
        projectid: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        author: typing.Optional[str] = None,
        languages: typing.Optional[str] = None,
        genre: typing.Optional[str] = None,
        difficulty: typing.Optional[str] = None,
        special_day: typing.Optional[str] = None,
        project_manager: typing.Optional[str] = None,
        pg_ebook_number: typing.Optional[int] = None,
        state: typing.Optional[str] = None,
        in_smoothreading: typing.Optional[bool] = None,
        field: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Project]:
        """
        Search for projects. <br><br> If different parameters are included they are ANDed together. To send multiple values of the same parameter to OR together, append the name with [] (e.g. projectid[]). <br><br> Results are paginated with a default page size of 20 and can be controlled with the `page` and `per_page` query parameters. See also the `X-Results-Total` and `Links` headers in the response.

        Parameters
        ----------
        projectid : typing.Optional[str]

        title : typing.Optional[str]
            Title is treated as a subsearch

        author : typing.Optional[str]
            Author is treated as a subsearch

        languages : typing.Optional[str]
            Languages is treated as a subsearch

        genre : typing.Optional[str]

        difficulty : typing.Optional[str]

        special_day : typing.Optional[str]

        project_manager : typing.Optional[str]

        pg_ebook_number : typing.Optional[int]

        state : typing.Optional[str]

        in_smoothreading : typing.Optional[bool]

        field : typing.Optional[str]
            Field to return, if not set all fields are returned. To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        page : typing.Optional[int]
            Page of results to return

        per_page : typing.Optional[int]
            Number of entries per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Project]
            List of projects found in search

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects(
            projectid=projectid,
            title=title,
            author=author,
            languages=languages,
            genre=genre,
            difficulty=difficulty,
            special_day=special_day,
            project_manager=project_manager,
            pg_ebook_number=pg_ebook_number,
            state=state,
            in_smoothreading=in_smoothreading,
            field=field,
            page=page,
            per_page=per_page,
            request_options=request_options,
        )
        return _response.data

    async def post_projects(
        self,
        *,
        title: str,
        author: str,
        languages: typing.Sequence[str],
        genre: str,
        difficulty: str,
        project_manager: str,
        image_source: str,
        character_suites: typing.Sequence[str],
        projectid: typing.Optional[str] = OMIT,
        special_day: typing.Optional[str] = OMIT,
        post_processor: typing.Optional[str] = OMIT,
        post_process_verifier: typing.Optional[str] = OMIT,
        image_preparer: typing.Optional[str] = OMIT,
        text_preparer: typing.Optional[str] = OMIT,
        pg_ebook_number: typing.Optional[int] = OMIT,
        comments: typing.Optional[str] = OMIT,
        comment_format: typing.Optional[ProjectCommentFormat] = OMIT,
        clearance: typing.Optional[str] = OMIT,
        custom_characters: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        pages_available: typing.Optional[int] = OMIT,
        pages_total: typing.Optional[int] = OMIT,
        last_state_change_time: typing.Optional[str] = OMIT,
        last_page_done_time: typing.Optional[str] = OMIT,
        last_edit_time: typing.Optional[str] = OMIT,
        smoothread_deadline: typing.Optional[str] = OMIT,
        forum_url: typing.Optional[str] = OMIT,
        round_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Create a new project.

        Parameters
        ----------
        title : str

        author : str

        languages : typing.Sequence[str]

        genre : str

        difficulty : str

        project_manager : str

        image_source : str

        character_suites : typing.Sequence[str]

        projectid : typing.Optional[str]

        special_day : typing.Optional[str]

        post_processor : typing.Optional[str]

        post_process_verifier : typing.Optional[str]

        image_preparer : typing.Optional[str]

        text_preparer : typing.Optional[str]

        pg_ebook_number : typing.Optional[int]

        comments : typing.Optional[str]

        comment_format : typing.Optional[ProjectCommentFormat]

        clearance : typing.Optional[str]
            This field will not be included if the requestor is not authorized to see it

        custom_characters : typing.Optional[str]

        state : typing.Optional[str]

        pages_available : typing.Optional[int]

        pages_total : typing.Optional[int]

        last_state_change_time : typing.Optional[str]

        last_page_done_time : typing.Optional[str]

        last_edit_time : typing.Optional[str]

        smoothread_deadline : typing.Optional[str]

        forum_url : typing.Optional[str]

        round_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Created project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.post_projects(
                title="title",
                author="author",
                languages=["languages"],
                genre="genre",
                difficulty="difficulty",
                project_manager="project_manager",
                image_source="image_source",
                character_suites=["character_suites"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_projects(
            title=title,
            author=author,
            languages=languages,
            genre=genre,
            difficulty=difficulty,
            project_manager=project_manager,
            image_source=image_source,
            character_suites=character_suites,
            projectid=projectid,
            special_day=special_day,
            post_processor=post_processor,
            post_process_verifier=post_process_verifier,
            image_preparer=image_preparer,
            text_preparer=text_preparer,
            pg_ebook_number=pg_ebook_number,
            comments=comments,
            comment_format=comment_format,
            clearance=clearance,
            custom_characters=custom_characters,
            state=state,
            pages_available=pages_available,
            pages_total=pages_total,
            last_state_change_time=last_state_change_time,
            last_page_done_time=last_page_done_time,
            last_edit_time=last_edit_time,
            smoothread_deadline=smoothread_deadline,
            forum_url=forum_url,
            round_type=round_type,
            request_options=request_options,
        )
        return _response.data

    async def get_projects_charsuites(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Charsuite]:
        """
        Returns a list of valid project character suites

        Parameters
        ----------
        enabled : typing.Optional[bool]
            Only return enabled character suites

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Charsuite]
            List of valid character suites

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_charsuites()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_charsuites(enabled=enabled, request_options=request_options)
        return _response.data

    async def get_projects_difficulties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Returns a list of valid project difficulties

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of difficulties

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_difficulties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_difficulties(request_options=request_options)
        return _response.data

    async def get_projects_genres(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid project genres

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of genres

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_genres()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_genres(request_options=request_options)
        return _response.data

    async def get_projects_imagesources(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ImageSource]:
        """
        Returns a list of valid project image sources

        Parameters
        ----------
        enabled : typing.Optional[bool]
            Only return enabled image sources

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImageSource]
            List of valid image sources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_imagesources()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_imagesources(enabled=enabled, request_options=request_options)
        return _response.data

    async def get_projects_languages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Returns a list of valid project languages

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of languages

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_languages()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_languages(request_options=request_options)
        return _response.data

    async def get_projects_pagerounds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Returns a list of valid page rounds

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of page rounds

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_pagerounds()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_pagerounds(request_options=request_options)
        return _response.data

    async def get_projects_specialdays(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SpecialDay]:
        """
        Returns a list of valid special days

        Parameters
        ----------
        enabled : typing.Optional[bool]
            Only return enabled special days

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpecialDay]
            List of special days

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_specialdays()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_specialdays(enabled=enabled, request_options=request_options)
        return _response.data

    async def get_projects_states(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Returns a list of valid project states

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of states

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_states()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_states(request_options=request_options)
        return _response.data

    async def get_projects_holdstates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Returns a list of holdable project states

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            List of holdable states

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_holdstates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_holdstates(request_options=request_options)
        return _response.data

    async def get_projects_projectid(
        self,
        projectid: str,
        *,
        field: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Returns details about a project

        Parameters
        ----------
        projectid : str
            ID of project to return

        field : typing.Optional[str]
            Field to return, if not set all fields are returned. To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            project response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid(
            projectid, field=field, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid(
        self,
        projectid_: str,
        *,
        title: str,
        author: str,
        languages: typing.Sequence[str],
        genre: str,
        difficulty: str,
        project_manager: str,
        image_source: str,
        character_suites: typing.Sequence[str],
        projectid: typing.Optional[str] = OMIT,
        special_day: typing.Optional[str] = OMIT,
        post_processor: typing.Optional[str] = OMIT,
        post_process_verifier: typing.Optional[str] = OMIT,
        image_preparer: typing.Optional[str] = OMIT,
        text_preparer: typing.Optional[str] = OMIT,
        pg_ebook_number: typing.Optional[int] = OMIT,
        comments: typing.Optional[str] = OMIT,
        comment_format: typing.Optional[ProjectCommentFormat] = OMIT,
        clearance: typing.Optional[str] = OMIT,
        custom_characters: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        pages_available: typing.Optional[int] = OMIT,
        pages_total: typing.Optional[int] = OMIT,
        last_state_change_time: typing.Optional[str] = OMIT,
        last_page_done_time: typing.Optional[str] = OMIT,
        last_edit_time: typing.Optional[str] = OMIT,
        smoothread_deadline: typing.Optional[str] = OMIT,
        forum_url: typing.Optional[str] = OMIT,
        round_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Update an existing project. A partial object can be sent and only those fields included will be updated.

        Parameters
        ----------
        projectid_ : str
            ID of project to update

        title : str

        author : str

        languages : typing.Sequence[str]

        genre : str

        difficulty : str

        project_manager : str

        image_source : str

        character_suites : typing.Sequence[str]

        projectid : typing.Optional[str]

        special_day : typing.Optional[str]

        post_processor : typing.Optional[str]

        post_process_verifier : typing.Optional[str]

        image_preparer : typing.Optional[str]

        text_preparer : typing.Optional[str]

        pg_ebook_number : typing.Optional[int]

        comments : typing.Optional[str]

        comment_format : typing.Optional[ProjectCommentFormat]

        clearance : typing.Optional[str]
            This field will not be included if the requestor is not authorized to see it

        custom_characters : typing.Optional[str]

        state : typing.Optional[str]

        pages_available : typing.Optional[int]

        pages_total : typing.Optional[int]

        last_state_change_time : typing.Optional[str]

        last_page_done_time : typing.Optional[str]

        last_edit_time : typing.Optional[str]

        smoothread_deadline : typing.Optional[str]

        forum_url : typing.Optional[str]

        round_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Updated project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid(
                projectid_="projectid",
                title="title",
                author="author",
                languages=["languages"],
                genre="genre",
                difficulty="difficulty",
                project_manager="project_manager",
                image_source="image_source",
                character_suites=["character_suites"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid(
            projectid_,
            title=title,
            author=author,
            languages=languages,
            genre=genre,
            difficulty=difficulty,
            project_manager=project_manager,
            image_source=image_source,
            character_suites=character_suites,
            projectid=projectid,
            special_day=special_day,
            post_processor=post_processor,
            post_process_verifier=post_process_verifier,
            image_preparer=image_preparer,
            text_preparer=text_preparer,
            pg_ebook_number=pg_ebook_number,
            comments=comments,
            comment_format=comment_format,
            clearance=clearance,
            custom_characters=custom_characters,
            state=state,
            pages_available=pages_available,
            pages_total=pages_total,
            last_state_change_time=last_state_change_time,
            last_page_done_time=last_page_done_time,
            last_edit_time=last_edit_time,
            smoothread_deadline=smoothread_deadline,
            forum_url=forum_url,
            round_type=round_type,
            request_options=request_options,
        )
        return _response.data

    async def get_projects_projectid_artifacts_stage(
        self, projectid: str, stage: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectArtifacts:
        """
        Gets the project artifacts for the given stage.

        Parameters
        ----------
        projectid : str
            ID of project

        stage : str
            Project stage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectArtifacts
            Requested project artifacts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_artifacts_stage(
                projectid="projectid",
                stage="stage",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_artifacts_stage(
            projectid, stage, request_options=request_options
        )
        return _response.data

    async def get_projects_projectid_holdstates(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Returns a list of hold states for the project

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of current project hold states

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_holdstates(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_holdstates(projectid, request_options=request_options)
        return _response.data

    async def put_projects_projectid_holdstates(
        self, projectid: str, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Sets the holdable states for a project

        Parameters
        ----------
        projectid : str
            ID of project

        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of current project hold states

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_holdstates(
                projectid="projectid",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_holdstates(
            projectid, request=request, request_options=request_options
        )
        return _response.data

    async def get_projects_projectid_wordlists_type(
        self,
        projectid: str,
        type: GetProjectsProjectidWordlistsTypeRequestType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Wordlist:
        """
        Gets a project's word list

        Parameters
        ----------
        projectid : str
            ID of project

        type : GetProjectsProjectidWordlistsTypeRequestType
            Word list type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Wordlist
            Requested project word list

        Examples
        --------
        import asyncio

        from fern.project import GetProjectsProjectidWordlistsTypeRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_wordlists_type(
                projectid="projectid",
                type=GetProjectsProjectidWordlistsTypeRequestType.GOOD,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_wordlists_type(
            projectid, type, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_wordlists_type(
        self,
        projectid: str,
        type: PutProjectsProjectidWordlistsTypeRequestType,
        *,
        request: Wordlist,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replaces a project's word list

        Parameters
        ----------
        projectid : str
            ID of project

        type : PutProjectsProjectidWordlistsTypeRequestType
            Word list type

        request : Wordlist

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.project import PutProjectsProjectidWordlistsTypeRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_wordlists_type(
                projectid="projectid",
                type=PutProjectsProjectidWordlistsTypeRequestType.GOOD,
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_wordlists_type(
            projectid, type, request=request, request_options=request_options
        )
        return _response.data

    async def get_projects_projectid_pages(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectPageIndex]:
        """
        Gets a list of project pages

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectPageIndex]
            List of a project's page names

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_pages(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_pages(projectid, request_options=request_options)
        return _response.data

    async def get_projects_projectid_pagedetails(
        self,
        projectid: str,
        *,
        pageroundid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ProjectPageDetail]:
        """
        Gets all details about a project's pages

        Parameters
        ----------
        projectid : str
            ID of project

        pageroundid : typing.Optional[str]
            Page round IDs to return, if not set all page rounds are returned. To request multiple page rounds, append with [] and pass one per desired page round (e.g. pageroundid[]=OCR&pageroundid[]=P3).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectPageDetail]
            Page details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_pagedetails(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_pagedetails(
            projectid, pageroundid=pageroundid, request_options=request_options
        )
        return _response.data

    async def get_projects_projectid_pages_pagename_pagerounds_pageroundid(
        self,
        projectid: str,
        pagename: str,
        pageroundid: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectPage:
        """
        Gets a project page text in a given pageround

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        pageroundid : str
            Page round ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectPage
            Project page information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_pages_pagename_pagerounds_pageroundid(
                projectid="projectid",
                pagename="pagename",
                pageroundid="pageroundid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_pages_pagename_pagerounds_pageroundid(
            projectid, pagename, pageroundid, request_options=request_options
        )
        return _response.data

    async def get_projects_projectid_transitions(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectTransition]:
        """
        Gets a list of a project's transitions

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectTransition]
            List of a project's transitions, ordered by ascending time

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_transitions(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_transitions(
            projectid, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_checkout(
        self, projectid: str, *, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ProofPage:
        """
        Check out a page for proofreading and return page-level details (current text, image name, etc).

        Parameters
        ----------
        projectid : str
            ID of project

        state : str
            Project state

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProofPage
            page data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_checkout(
                projectid="projectid",
                state="state",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_checkout(
            projectid, state=state, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_validatetext(
        self,
        projectid: str,
        *,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutProjectsProjectidValidatetextResponse:
        """
        Checks the given text for invalid characters and returns any found with their names

        Parameters
        ----------
        projectid : str
            ID of project

        text : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutProjectsProjectidValidatetextResponse
            invalid characters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_validatetext(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_validatetext(
            projectid, text=text, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_wordcheck(
        self,
        projectid: str,
        *,
        text: typing.Optional[str] = OMIT,
        accepted_words: typing.Optional[typing.Sequence[str]] = OMIT,
        languages: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutProjectsProjectidWordcheckResponse:
        """
        Checks the given text for bad words, returns an array of bad words with their type and an array of messages

        Parameters
        ----------
        projectid : str
            ID of project

        text : typing.Optional[str]

        accepted_words : typing.Optional[typing.Sequence[str]]

        languages : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutProjectsProjectidWordcheckResponse
            wordcheck data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_wordcheck(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_wordcheck(
            projectid, text=text, accepted_words=accepted_words, languages=languages, request_options=request_options
        )
        return _response.data

    async def get_projects_projectid_pickersets(
        self, projectid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetProjectsProjectidPickersetsResponseItem]:
        """
        Gets pickersets for the project including utf8 character names

        Parameters
        ----------
        projectid : str
            ID of project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetProjectsProjectidPickersetsResponseItem]
            picker data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_pickersets(
                projectid="projectid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_pickersets(projectid, request_options=request_options)
        return _response.data

    async def get_projects_projectid_pages_pagename(
        self, projectid: str, pagename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PageTextState:
        """
        Get page text and state

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageTextState
            Page data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.get_projects_projectid_pages_pagename(
                projectid="projectid",
                pagename="pagename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_projectid_pages_pagename(
            projectid, pagename, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_pages_pagename(
        self,
        projectid: str,
        pagename: str,
        *,
        state: str,
        pagestate: str,
        pageaction: str,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutProjectsProjectidPagesPagenameResponse:
        """
        Various operations on the page as determined by the 'pageaction' parameter

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        state : str
            Project state

        pagestate : str
            Page state

        pageaction : str
            Action to perform on the page. <br><br> resume - The page state can be 'out', 'temp' or 'saved'. If the state is 'saved' it is changed to 'temp'. Returns page-level details (current text, image name, etc). Response:- proof_page object. <br><br> checkin - Checks the page for invalid characters and if valid, saves it as done. Response:- checkin_response object. <br><br> save - Checks the page for invalid characters and if valid, saves it as in progress. Response:- page_text_state object. <br><br> revert - Checks the page for invalid characters and if valid, saves it as in progress. Response:- page_text_state object. <br><br> abandon - Returns the page to the round, response:- none.

        text : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutProjectsProjectidPagesPagenameResponse
            Page data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_pages_pagename(
                projectid="projectid",
                pagename="pagename",
                state="state",
                pagestate="pagestate",
                pageaction="pageaction",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_pages_pagename(
            projectid,
            pagename,
            state=state,
            pagestate=pagestate,
            pageaction=pageaction,
            text=text,
            request_options=request_options,
        )
        return _response.data

    async def put_projects_projectid_pages_pagename_formatpreview(
        self, projectid: str, pagename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Report Format Preview usage

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_pages_pagename_formatpreview(
                projectid="projectid",
                pagename="pagename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_pages_pagename_formatpreview(
            projectid, pagename, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_pages_pagename_wordcheck(
        self,
        projectid: str,
        pagename: str,
        *,
        accepted_words: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Report WordCheck usage and results

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        accepted_words : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_pages_pagename_wordcheck(
                projectid="projectid",
                pagename="pagename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_pages_pagename_wordcheck(
            projectid, pagename, accepted_words=accepted_words, request_options=request_options
        )
        return _response.data

    async def put_projects_projectid_pages_pagename_reportbad(
        self,
        projectid: str,
        pagename: str,
        *,
        reason: typing.Optional[PutProjectsProjectidPagesPagenameReportbadRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Mark a page as bad

        Parameters
        ----------
        projectid : str
            ID of project

        pagename : str
            Name of page

        reason : typing.Optional[PutProjectsProjectidPagesPagenameReportbadRequestReason]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.put_projects_projectid_pages_pagename_reportbad(
                projectid="projectid",
                pagename="pagename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_projects_projectid_pages_pagename_reportbad(
            projectid, pagename, reason=reason, request_options=request_options
        )
        return _response.data
