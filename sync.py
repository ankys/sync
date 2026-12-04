
import queue
from tqdm import tqdm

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
	entries = find(dir_src, dir_dst)
	print("find %d files" % len(entries))
	entries2 = [(src, dst) for (src, dst) in entries if check(src, dst)]
	if len(entries2) == 0:
		print("find no updated files")
	else:
		print("find %d updated files" % len(entries2))
		for (src, dst) in tqdm(entries2, leave=False):
			tqdm.write(f"output {dst} from {src}")
			copy(src, dst)

if __name__ == "__main__":
	import pathlib
	path_src = "test/src/"
	path_dst = "test/dst/"
	sync(pathlib.Path(path_src), pathlib.Path(path_dst))
