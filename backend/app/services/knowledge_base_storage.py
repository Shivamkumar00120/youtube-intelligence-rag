
import json
import uuid

from pathlib import Path
from datetime import datetime, timezone
from typing import Optional


class KnowledgeBaseStorage:
    """
    Manages knowledge-base metadata and video records
    using JSON-based local storage.
    """

    def __init__(self):

        project_root = Path(__file__).resolve().parents[3]

        self.storage_directory = (
            project_root / "data" / "knowledge_bases"
        )

        self.storage_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def _get_knowledge_base_directory(
        self,
        knowledge_base_id: str
    ) -> Path:

        # Validate UUID to prevent unsafe filesystem paths.
        try:
            uuid.UUID(knowledge_base_id)
        except (ValueError, TypeError, AttributeError) as exc:
            raise ValueError(
                "Invalid knowledge base ID."
            ) from exc

        directory = self.storage_directory / knowledge_base_id

        if not directory.is_dir():
            raise FileNotFoundError(
                "Knowledge base not found."
            )

        return directory

    def _write_json(
        self,
        file_path: Path,
        data: dict
    ) -> None:

        temporary_path = file_path.with_suffix(".tmp")

        with open(
            temporary_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        temporary_path.replace(file_path)

    def _read_json(self, file_path: Path) -> dict:

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Storage file not found: {file_path.name}"
            )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def create_knowledge_base(
        self,
        name: str,
        description: Optional[str] = None
    ) -> dict:

        knowledge_base_id = str(uuid.uuid4())

        directory = (
            self.storage_directory / knowledge_base_id
        )

        directory.mkdir(
            parents=True,
            exist_ok=False
        )

        now = datetime.now(
            timezone.utc
        ).isoformat()

        metadata = {
            "knowledge_base_id": knowledge_base_id,
            "name": name.strip(),
            "description": description,
            "total_videos": 0,
            "status": "created",
            "created_at": now,
            "updated_at": now
        }

        try:
            self._write_json(
                directory / "metadata.json",
                metadata
            )

            self._write_json(
                directory / "videos.json",
                {"videos": []}
            )

        except Exception:
            # Avoid leaving an incomplete knowledge base.
            import shutil
            shutil.rmtree(directory, ignore_errors=True)
            raise

        return metadata

    def get_knowledge_base(
        self,
        knowledge_base_id: str
    ) -> dict:

        directory = self._get_knowledge_base_directory(
            knowledge_base_id
        )

        return self._read_json(
            directory / "metadata.json"
        )
    def list_knowledge_bases(self) -> list:
        """
        Return metadata for all valid knowledge bases.
        """

        knowledge_bases = []

        for directory in self.storage_directory.iterdir():

            if not directory.is_dir():
                continue

            metadata_path = directory / "metadata.json"

            if not metadata_path.is_file():
                continue

            try:
                metadata = self._read_json(metadata_path)

                if metadata.get("knowledge_base_id"):
                    knowledge_bases.append(metadata)

            except (json.JSONDecodeError, OSError) as error:
                print(
                    f"Skipping invalid knowledge base "
                    f"{directory.name}: {error}"
                )

        knowledge_bases.sort(
            key=lambda item: item.get("created_at", ""),
            reverse=True
        )

        return knowledge_bases
    def get_videos(
        self,
        knowledge_base_id: str
    ) -> list:

        directory = self._get_knowledge_base_directory(
            knowledge_base_id
        )

        data = self._read_json(
            directory / "videos.json"
        )

        return data.get("videos", [])

    def add_video(
        self,
        knowledge_base_id: str,
        video_data: dict
    ) -> dict:

        directory = self._get_knowledge_base_directory(
            knowledge_base_id
        )

        if not video_data.get("video_id"):
            raise ValueError(
                "Video ID is required."
            )

        videos_path = directory / "videos.json"

        videos_data = self._read_json(
            videos_path
        )

        videos = videos_data.get("videos", [])

        video_id = video_data["video_id"]

        if any(
            video["video_id"] == video_id
            for video in videos
        ):
            raise ValueError(
                "This video already exists in the knowledge base."
            )

        videos.append(video_data)

        self._write_json(
            videos_path,
            {"videos": videos}
        )

        metadata_path = directory / "metadata.json"

        metadata = self._read_json(
            metadata_path
        )

        metadata["total_videos"] = len(videos)

        metadata["updated_at"] = datetime.now(
            timezone.utc
        ).isoformat()

        self._write_json(
            metadata_path,
            metadata
        )

        return video_data

    def remove_video(
        self,
        knowledge_base_id: str,
        video_id: str
    ) -> dict:

        directory = self._get_knowledge_base_directory(
            knowledge_base_id
        )

        videos_path = directory / "videos.json"

        videos_data = self._read_json(
            videos_path
        )

        videos = videos_data.get("videos", [])

        updated_videos = [
            video for video in videos
            if video["video_id"] != video_id
        ]

        if len(updated_videos) == len(videos):
            raise FileNotFoundError(
                "Video not found in this knowledge base."
            )

        self._write_json(
            videos_path,
            {"videos": updated_videos}
        )

        metadata_path = directory / "metadata.json"

        metadata = self._read_json(
            metadata_path
        )

        metadata["total_videos"] = len(updated_videos)

        metadata["updated_at"] = datetime.now(
            timezone.utc
        ).isoformat()

        self._write_json(
            metadata_path,
            metadata
        )

        return {
            "knowledge_base_id": knowledge_base_id,
            "video_id": video_id,
            "total_videos": len(updated_videos),
            "status": "removed"
        }

    def update_video_title(
        self,
        knowledge_base_id: str,
        video_id: str,
        video_title: str
    ) -> dict:
        """
        Update the title of an existing video in a knowledge base.
        """

        if not video_title or not video_title.strip():
            raise ValueError("Video title cannot be empty.")

        directory = self._get_knowledge_base_directory(
            knowledge_base_id
        )

        videos_path = directory / "videos.json"

        videos_data = self._read_json(videos_path)

        videos = videos_data.get("videos", [])

        video_found = False

        for video in videos:
            if video.get("video_id") == video_id:
                video["video_title"] = video_title.strip()
                video_found = True
                break

        if not video_found:
            raise FileNotFoundError(
                "Video not found in this knowledge base."
            )

        self._write_json(
            videos_path,
            {"videos": videos}
        )

        metadata_path = directory / "metadata.json"

        metadata = self._read_json(metadata_path)

        metadata["updated_at"] = datetime.now(
            timezone.utc
        ).isoformat()

        self._write_json(
            metadata_path,
            metadata
        )

        return {
            "knowledge_base_id": knowledge_base_id,
            "video_id": video_id,
            "video_title": video_title.strip(),
            "status": "updated"
        }

