
from src.sync import sync

if __name__ == "__main__":
	import pathlib
	path_src = "test/src/"
	path_dst = "test/dst/"
	sync(pathlib.Path(path_src), pathlib.Path(path_dst))

if __name__ == "__main__":
	import pathlib
	import src.helper.googledrive as googledrive
	filepath_token = "test/credentials/token_googledrive.json"
	filepath_secret = "test/credentials/client_secret_googledrive.json"
	folder_id = "1B3nN47AYcagLV3W0Sp-PM4jB2jtPKtrB"
	dirpath_dst = "test/dst/"
	service = googledrive.auth(filepath_token, filepath_secret)
	sync(googledrive.Path(service, file_id=folder_id), pathlib.Path(dirpath_dst))
