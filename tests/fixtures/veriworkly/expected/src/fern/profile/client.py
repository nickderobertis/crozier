

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.master_profile_content import MasterProfileContent
from ..types.master_profile_response import MasterProfileResponse
from ..types.master_profile_update_response import MasterProfileUpdateResponse
from .raw_client import AsyncRawProfileClient, RawProfileClient


OMIT = typing.cast(typing.Any, ...)


class ProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileClient
        """
        return self._raw_client

    def get_master_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> MasterProfileResponse:
        """
        Retrieves the authenticated user's master profile along with an account summary. Requires the
        `resume:read` scope when called with an API key.

        When the user has never saved a profile, this still returns `200` with a placeholder whose
        `id` is an empty string and whose `content` is `{}` — it does not return `404`. Cached for
        1 hour and invalidated on write.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MasterProfileResponse
            Master profile fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile.get_master_profile()
        """
        _response = self._raw_client.get_master_profile(request_options=request_options)
        return _response.data

    def update_master_profile(
        self,
        *,
        profile: MasterProfileContent,
        expected_updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MasterProfileUpdateResponse:
        """
        Replaces the authenticated user's master profile. Requires the `resume:write` scope when
        called with an API key.

        **This is a full replacement, not a patch.** `profile` is validated strictly: every property
        of `MasterProfileContent` must be present, and any key not in the schema is rejected. Send
        empty arrays for sections you have no data for. Read the profile first, modify the object you
        got back, and send the whole thing.

        Pass the `updatedAt` you last read as `expectedUpdatedAt` for optimistic concurrency; omit it
        only when creating the profile for the first time. The example below is a complete minimal
        payload that validates.

        Parameters
        ----------
        profile : MasterProfileContent

        expected_updated_at : typing.Optional[dt.datetime]
            Pass the `updatedAt` value from your last read. Omit only when creating the profile for the first time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MasterProfileUpdateResponse
            Master profile updated successfully

        Examples
        --------
        import datetime

        from fern import (
            FernApi,
            MasterProfileAchievementItem,
            MasterProfileAwardItem,
            MasterProfileBasics,
            MasterProfileCertificateItem,
            MasterProfileContent,
            MasterProfileContentLinks,
            MasterProfileContentLinksDisplayMode,
            MasterProfileCustomization,
            MasterProfileCustomSection,
            MasterProfileEducationItem,
            MasterProfileExperienceItem,
            MasterProfileInterestItem,
            MasterProfileLanguageItem,
            MasterProfileLink,
            MasterProfileProjectItem,
            MasterProfilePublicationItem,
            MasterProfileReferenceItem,
            MasterProfileSectionItem,
            MasterProfileSkillItem,
            MasterProfileVolunteerItem,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile.update_master_profile(
            expected_updated_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            profile=MasterProfileContent(
                template_id="modern",
                basics=MasterProfileBasics(
                    full_name="John Doe",
                    role="Software Engineer",
                    headline="Building scalable systems",
                    email="john@example.com",
                    phone="9876543210",
                    location="India",
                    link_email=True,
                    link_phone=False,
                    link_location=False,
                ),
                links=MasterProfileContentLinks(
                    display_mode=MasterProfileContentLinksDisplayMode.ICON,
                    items=[MasterProfileLink()],
                ),
                summary="Backend engineer focused on distributed systems.",
                experience=[MasterProfileExperienceItem()],
                education=[MasterProfileEducationItem()],
                projects=[MasterProfileProjectItem()],
                skills=[MasterProfileSkillItem()],
                languages=[MasterProfileLanguageItem()],
                interests=[MasterProfileInterestItem()],
                awards=[MasterProfileAwardItem()],
                certificates=[MasterProfileCertificateItem()],
                publications=[MasterProfilePublicationItem()],
                volunteer=[MasterProfileVolunteerItem()],
                references=[MasterProfileReferenceItem()],
                achievements=[MasterProfileAchievementItem()],
                custom_sections=[MasterProfileCustomSection()],
                sections=[MasterProfileSectionItem()],
                customization=MasterProfileCustomization(
                    accent_color="#2563eb",
                    text_color="#111827",
                    muted_text_color="#6b7280",
                    page_background_color="#ffffff",
                    section_background_color="#ffffff",
                    border_color="#e5e7eb",
                    section_heading_color="#111827",
                    font_family="Inter",
                    section_spacing=16.0,
                    page_padding=40.0,
                    body_line_height=1.5,
                    heading_line_height=1.2,
                ),
            ),
        )
        """
        _response = self._raw_client.update_master_profile(
            profile=profile, expected_updated_at=expected_updated_at, request_options=request_options
        )
        return _response.data


class AsyncProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileClient
        """
        return self._raw_client

    async def get_master_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MasterProfileResponse:
        """
        Retrieves the authenticated user's master profile along with an account summary. Requires the
        `resume:read` scope when called with an API key.

        When the user has never saved a profile, this still returns `200` with a placeholder whose
        `id` is an empty string and whose `content` is `{}` — it does not return `404`. Cached for
        1 hour and invalidated on write.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MasterProfileResponse
            Master profile fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile.get_master_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_master_profile(request_options=request_options)
        return _response.data

    async def update_master_profile(
        self,
        *,
        profile: MasterProfileContent,
        expected_updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MasterProfileUpdateResponse:
        """
        Replaces the authenticated user's master profile. Requires the `resume:write` scope when
        called with an API key.

        **This is a full replacement, not a patch.** `profile` is validated strictly: every property
        of `MasterProfileContent` must be present, and any key not in the schema is rejected. Send
        empty arrays for sections you have no data for. Read the profile first, modify the object you
        got back, and send the whole thing.

        Pass the `updatedAt` you last read as `expectedUpdatedAt` for optimistic concurrency; omit it
        only when creating the profile for the first time. The example below is a complete minimal
        payload that validates.

        Parameters
        ----------
        profile : MasterProfileContent

        expected_updated_at : typing.Optional[dt.datetime]
            Pass the `updatedAt` value from your last read. Omit only when creating the profile for the first time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MasterProfileUpdateResponse
            Master profile updated successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            MasterProfileAchievementItem,
            MasterProfileAwardItem,
            MasterProfileBasics,
            MasterProfileCertificateItem,
            MasterProfileContent,
            MasterProfileContentLinks,
            MasterProfileContentLinksDisplayMode,
            MasterProfileCustomization,
            MasterProfileCustomSection,
            MasterProfileEducationItem,
            MasterProfileExperienceItem,
            MasterProfileInterestItem,
            MasterProfileLanguageItem,
            MasterProfileLink,
            MasterProfileProjectItem,
            MasterProfilePublicationItem,
            MasterProfileReferenceItem,
            MasterProfileSectionItem,
            MasterProfileSkillItem,
            MasterProfileVolunteerItem,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile.update_master_profile(
                expected_updated_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                profile=MasterProfileContent(
                    template_id="modern",
                    basics=MasterProfileBasics(
                        full_name="John Doe",
                        role="Software Engineer",
                        headline="Building scalable systems",
                        email="john@example.com",
                        phone="9876543210",
                        location="India",
                        link_email=True,
                        link_phone=False,
                        link_location=False,
                    ),
                    links=MasterProfileContentLinks(
                        display_mode=MasterProfileContentLinksDisplayMode.ICON,
                        items=[MasterProfileLink()],
                    ),
                    summary="Backend engineer focused on distributed systems.",
                    experience=[MasterProfileExperienceItem()],
                    education=[MasterProfileEducationItem()],
                    projects=[MasterProfileProjectItem()],
                    skills=[MasterProfileSkillItem()],
                    languages=[MasterProfileLanguageItem()],
                    interests=[MasterProfileInterestItem()],
                    awards=[MasterProfileAwardItem()],
                    certificates=[MasterProfileCertificateItem()],
                    publications=[MasterProfilePublicationItem()],
                    volunteer=[MasterProfileVolunteerItem()],
                    references=[MasterProfileReferenceItem()],
                    achievements=[MasterProfileAchievementItem()],
                    custom_sections=[MasterProfileCustomSection()],
                    sections=[MasterProfileSectionItem()],
                    customization=MasterProfileCustomization(
                        accent_color="#2563eb",
                        text_color="#111827",
                        muted_text_color="#6b7280",
                        page_background_color="#ffffff",
                        section_background_color="#ffffff",
                        border_color="#e5e7eb",
                        section_heading_color="#111827",
                        font_family="Inter",
                        section_spacing=16.0,
                        page_padding=40.0,
                        body_line_height=1.5,
                        heading_line_height=1.2,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_master_profile(
            profile=profile, expected_updated_at=expected_updated_at, request_options=request_options
        )
        return _response.data
