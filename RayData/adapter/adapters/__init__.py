
class Adapters(dict):
    
    def __init__(self):
        super().__init__()
        from importlib import import_module
        
        from ... import infos
        for dataset_name, dataset_info in infos.items():
            adapter_class_name = dataset_name + "Adapter"
            # try:
            adapter_module = import_module(f".{dataset_name.lower()}_adapter", package=__package__)
            adapter_class = getattr(adapter_module, adapter_class_name)
            self[dataset_name] = adapter_class(dataset_name=dataset_name, info_content=dataset_info)
            # except ImportError:
                # print(f"Adapter for dataset {dataset_name} not found. Please make sure the adapter is implemented and placed in the adapters directory.")
