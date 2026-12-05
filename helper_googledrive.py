
# import os.path

import datetime
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
import googleapiclient.discovery
import googleapiclient.http

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
MIMETYPE_FOLDER = "application/vnd.google-apps.folder"

def auth(filepath_token="token.json", filepath_secret="client_secret.json"):
	try:
		cred = Credentials.from_authorized_user_file(filepath_token, SCOPES)
		if not cred.valid:
			if cred.expired and cred.refresh_token:
				cred.refresh(Request())
	except:
		flow = InstalledAppFlow.from_client_secrets_file(filepath_secret, SCOPES)
		cred = flow.run_local_server(port=0)
		with open(filepath_token, "w") as f:
			f.write(cred.to_json())
	service = googleapiclient.discovery.build("drive", "v3", credentials=cred)
	return service
class Path:
	def __init__(self, service, file=None, file_id=None):
		self.service = service
		self.file = file
		self.file_id = file_id
		self.name = None
		if file is not None:
			self.file_id = file.get("id")
			self.name = file.get("name")
	def __str__(self):
		return f"googledrive:{self.file_id}"
	def _ensure_file(self):
		if self.file is None:
			self.file = self.service.files().get(fileId=self.file_id, fields="id, name, mimeType, size, modifiedTime").execute()
	def is_dir(self):
		self._ensure_file()
		return self.file.get("mimeType") == MIMETYPE_FOLDER
	def is_file(self):
		self._ensure_file()
		return self.file.get("mimeType") != MIMETYPE_FOLDER
	def stat(self):
		self._ensure_file()
		size = int(self.file.get("size"))
		mtime = datetime.datetime.fromisoformat(self.file.get("modifiedTime")).timestamp()
		return os.stat_result((0, 0, 0, 0, 0, 0, size, 0, mtime, 0))
	def iterdir(self):
		page_token = None
		while True:
			query = f"'{self.file_id}' in parents and trashed=false"
			response = self.service.files().list(q=query, spaces="drive", fields="nextPageToken, files(id, name, mimeType, size, modifiedTime)", pageToken=page_token).execute()
			for file in response.get("files", []):
				yield Path(self.service, file=file)
			page_token = response.get("nextPageToken", None)
			if page_token is None:
				break
	def copy(self, dst):
		request = self.service.files().get_media(fileId=self.file_id)
		with open(dst, "wb") as f:
			downloader = googleapiclient.http.MediaIoBaseDownload(f, request)
			done = False
			while not done:
				_status, done = downloader.next_chunk()

if __name__ == "__main__":
	from sync import sync
	import pathlib
	filepath_token = "test/credentials/token_googledrive.json"
	filepath_secret = "test/credentials/client_secret_googledrive.json"
	folder_id = "1B3nN47AYcagLV3W0Sp-PM4jB2jtPKtrB"
	dirpath_dst = "test/dst/"
	service = auth(filepath_token, filepath_secret)
	sync(Path(service, file_id=folder_id), pathlib.Path(dirpath_dst))

