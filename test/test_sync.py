
import queue

def dump_local(dir):
	entries = []
	queue_dir = queue.Queue()
	queue_dir.put(dir)
	while not queue_dir.empty():
		dir = queue_dir.get()
		for entry in dir.iterdir():
			if entry.is_dir():
				queue_dir.put(entry)
			if entry.is_file():
				entries.append(entry)
	entries.sort()
	text = ""
	for entry in entries:
		text += f"{entry}\n"
	return text

def test_local():
	import pathlib
	from src.sync import sync
	path_src = "test/src/"
	path_dst = "test/dst/"
	sync(pathlib.Path(path_src), pathlib.Path(path_dst))
	filepath_correct = "test/correct/correct.txt"
	with open(filepath_correct) as f:
		text_correct = f.read()
	text = dump_local(pathlib.Path(path_dst))
	assert text == text_correct

def test_googledrive():
	import pathlib
	from src.sync import sync
	import src.sync.helper.googledrive as googledrive
	filepath_token = "test/credentials/token_googledrive.json"
	filepath_secret = "test/credentials/client_secret_googledrive.json"
	folder_id = "1B3nN47AYcagLV3W0Sp-PM4jB2jtPKtrB"
	dirpath_dst = "test/dst/"
	service = googledrive.auth(filepath_token, filepath_secret)
	sync(googledrive.Path(service, file_id=folder_id), pathlib.Path(dirpath_dst))
	filepath_correct = "test/correct/correct.txt"
	with open(filepath_correct) as f:
		text_correct = f.read()
	text = dump_local(pathlib.Path(dirpath_dst))
	assert text == text_correct
