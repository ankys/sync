
from src.sync import sync

if __name__ == "__main__":
	import pathlib
	path_src = "test/src/"
	path_dst = "test/dst/"
	sync(pathlib.Path(path_src), pathlib.Path(path_dst), dry_run=True)
