from pathlib import Path
data_root=Path("/mnt/data/raw_data/")
# Please change this path to the root directory of your raw data
# We assume that these datasets are placed side by side in the data_root directory, and each dataset has its own subdirectory under the data_root directory, which is named after the dataset name.
# And of course, you can change the path of each dataset in the infos dictionary below, if it does not follow this convention. The only requirement is that the adapter should be able to locate the raw data based on the path provided in the infos dictionary.


#BE CAUTION! Each dataset's name should be Capitalized, and the corresponding adapter class name should be the dataset name + "Adapter", and the adapter file name should be the dataset name in lowercase + "_adapter.py". For example, for the dataset "Egoschema", the adapter class name should be "EgoschemaAdapter", and the adapter file name should be "egoschema_adapter.py". This convention is important for the automatic loading of adapters in the Adapters class in adapters/__init__.py. If you do not follow this convention, you need to manually add the adapter to the Adapters class in adapters
infos = {
    "Egoschema": {
        "info_json_path": data_root / "egoschema" / "merged.json",
        "video_dir": data_root / "egoschema" / "videos",
        "base_dir": data_root / "egoschema",
    }
}


from .adapter import Adapters
adapters = Adapters()

from .core import VideoQA, VideoQADataset