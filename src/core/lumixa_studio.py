from models import Project

from .director import Director
from .supervisor import Supervisor


class LumixaStudio:

    def __init__(
        self,
        gemini_api_key: str,
    ):

        self.director = Director(
            gemini_api_key
        )

        self.supervisor = Supervisor()

    def create_project(
        self,
        title: str,
        lyrics: str,
        studio_review: bool = False,
    ) -> Project:

        project = Project(
            title=title,
            lyrics=lyrics,
        )

        # ----------------------------------------
        # Director
        # ----------------------------------------

        storyboard = self.director.generate_storyboard(
            lyrics
        )

        self.director.save_storyboard(
            storyboard
        )

        project.storyboard = storyboard

        # ----------------------------------------
        # Optional Studio Review
        # ----------------------------------------

        if studio_review:

            validation = self.supervisor.review_storyboard(
                storyboard
            )

            project.validation = validation

        return project