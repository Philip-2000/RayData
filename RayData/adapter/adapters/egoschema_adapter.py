from typing import Iterable
import json
from .base_adapter import BaseAdapter
from ...core.video_qa import VideoQA as VQA


class EgoschemaAdapter(BaseAdapter):
    def __repr__(self):
        return f"EgoschemaAdapter(info_content={self.info_content})"
    
    def __str__(self):
        return self.__repr__()

    def warm_up(self) -> None:
        self.json_content = json.load(open(self.info_content["info_json_path"], "r"))
        self.json_content = { item["q_uid"]: item for item in self.json_content }

    def __call__(self, vid) -> dict:
        if self.json_content is None: self.warm_up()

        vid_content = self.json_content[vid]
        return {
            "video_path": str(self.info_content["video_dir"] / f"{vid}.mp4"),
            "question_text": vid_content["question"],
            "answer_text": vid_content[f"option {vid_content['answer']}"],
            "metadata": {} #vid_content
        }

    def build_all(self, vids: list[str] = None) -> list[VQA]:
        if self.json_content is None: self.warm_up()
        if vids is None: vids = list(self.json_content.keys())
        return [VQA("Egoschema", vid) for vid in vids]
        
        