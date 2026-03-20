from dataclasses import dataclass, field
from typing import Dict, Any
import os

@dataclass
class VideoQA:
    def __init__(self, source: str="", vid: str="", video_path: str = "", question_text: str = "", answer_text: str = "", metadata: Dict[str, Any] = None):
        if source and vid:
            #the more common way to initialize, from the source dataset, and id to uniquely identify the sample
            #we then utilize the adapter to load the video_path, question_text, answer_text and other metadata information
            #in such case, the user never needs to directly interact with the UnifiedSample class, which is more user-friendly
            self.source = source
            self.vid = vid
            
            from .. import adapters

            sample = adapters[source](vid)
            self.video_path = sample["video_path"]
            self.question_text = sample["question_text"]
            self.answer_text = sample["answer_text"]
            self.metadata = sample.get("metadata", {})
            
        else:
            #the less common way to initialize, directly provide the video_path, question_text, answer_text and other metadata information
            #when sometimes the user already has the video_path, question_text, answer_text and other metadata information, they can directly initialize the sample in this way, which is more convenient
            self.video_path = video_path
            self.question_text = question_text
            self.answer_text = answer_text
            self.metadata = metadata or {}

            self.source = "unknown"
            self.vid = "unknown"
        
    def validate(self) -> None:
        assert isinstance(self.video_path, str) and os.path.exists(self.video_path), f"video_path should be a valid path to a video file, but got {self.video_path}"
        assert isinstance(self.question_text, str), f"question_text should be a string, but got {type(self.question_text)}"
        assert isinstance(self.answer_text, str), f"answer_text should be a string, but got {type(self.answer_text)}"
    
    def load_video(self):
        from torchvision.io import read_video
        video, _, _ = read_video(self.video_path)
        return video