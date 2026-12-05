
import queue
from tqdm import tqdm
from tqdm.contrib.logging import logging_redirect_tqdm

import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",)
logger = logging.getLogger(__name__)

def find(dir_src, dir_dst):
	entries = []
	queue_dir = queue.Queue()
	queue_dir.put((dir_src, dir_dst))
	while not queue_dir.empty():
		(dir_src, dir_dst) = queue_dir.get()
		for src in dir_src.iterdir():
			dst = dir_dst / src.name
			if src.is_dir():
				queue_dir.put((src, dst))
			if src.is_file():
				entries.append((src, dst))
	return entries
def check(src, dst):
	if not dst.exists():
		return True
	stat_src = src.stat()
	stat_dst = dst.stat()
	if stat_src.st_mtime > stat_dst.st_mtime:
		return True
	if stat_src.st_size != stat_dst.st_size:
		return True
	return False
def copy(src, dst):
	dst.parent.mkdir(parents=True, exist_ok=True)
	src.copy(dst)

def sync(dir_src, dir_dst):
	logger.info(f"start sync {dir_src} to {dir_dst}")
	entries = find(dir_src, dir_dst)
	logger.info(f"find {len(entries)} files")
	entries2 = [(src, dst) for (src, dst) in entries if check(src, dst)]
	if len(entries2) == 0:
		logger.info("find no updated files")
		return
	logger.info(f"find {len(entries2)} updated files")
	entries2.sort(key=lambda entry: entry[1])
	with logging_redirect_tqdm():
		for (src, dst) in tqdm(entries2, leave=False):
			logger.info(f"output {dst} from {src}")
			copy(src, dst)

if __name__ == "__main__":
	import pathlib
	path_src = "test/src/"
	path_dst = "test/dst/"
	sync(pathlib.Path(path_src), pathlib.Path(path_dst))
