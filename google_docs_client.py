"""
Google Docs API クライアント
新しいドキュメントの作成とテキスト挿入を行う
"""

import os
import pickle
from typing import Optional, Dict, Any
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import logging

# ログ設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GoogleDocsClient:
    """Google Docs API クライアントクラス"""
    
    # Google Docs API のスコープ（権限）
    SCOPES = ['https://www.googleapis.com/auth/documents']
    
    def __init__(self, credentials_file: str = 'credentials.json', token_file: str = 'token.pickle'):
        """
        初期化
        
        Args:
            credentials_file (str): Google API認証情報ファイルのパス
            token_file (str): トークン保存ファイルのパス
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """
        Google API認証を実行
        初回実行時はブラウザで認証が必要
        """
        creds = None
        
        # 既存のトークンファイルがあるかチェック
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # 有効な認証情報がない場合、新しい認証フローを開始
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                # トークンを更新
                creds.refresh(Request())
                logger.info("認証トークンを更新しました")
            else:
                # 新しい認証フロー
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"認証情報ファイル '{self.credentials_file}' が見つかりません。\n"
                        "Google Cloud Consoleで認証情報をダウンロードしてください。"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, self.SCOPES)
                creds = flow.run_local_server(port=0)
                logger.info("新しい認証を完了しました")
            
            # トークンを保存
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)
                logger.info(f"認証トークンを '{self.token_file}' に保存しました")
        
        # Google Docs API サービスを構築
        try:
            self.service = build('docs', 'v1', credentials=creds)
            logger.info("Google Docs API サービスを初期化しました")
        except Exception as e:
            logger.error(f"Google Docs API サービスの初期化に失敗しました: {e}")
            raise
    
    def create_document(self, title: str = "新しいドキュメント") -> str:
        """
        新しいGoogle Docsドキュメントを作成
        
        Args:
            title (str): ドキュメントのタイトル
            
        Returns:
            str: 作成されたドキュメントのID
            
        Raises:
            HttpError: API呼び出しエラー
        """
        try:
            # 新しいドキュメントを作成
            document = {
                'title': title
            }
            
            doc = self.service.documents().create(body=document).execute()
            document_id = doc.get('documentId')
            
            logger.info(f"新しいドキュメントを作成しました: {title}")
            logger.info(f"ドキュメントID: {document_id}")
            logger.info(f"ドキュメントURL: https://docs.google.com/document/d/{document_id}/edit")
            
            return document_id
            
        except HttpError as error:
            logger.error(f"ドキュメント作成エラー: {error}")
            raise
    
    def insert_text(self, document_id: str, text: str, index: int = 1) -> bool:
        """
        ドキュメントにテキストを挿入
        
        Args:
            document_id (str): ドキュメントID
            text (str): 挿入するテキスト
            index (int): 挿入位置（デフォルト: 1 = ドキュメントの先頭）
            
        Returns:
            bool: 成功した場合True
            
        Raises:
            HttpError: API呼び出しエラー
        """
        try:
            # テキスト挿入のリクエスト
            requests = [
                {
                    'insertText': {
                        'location': {
                            'index': index
                        },
                        'text': text
                    }
                }
            ]
            
            # リクエストを実行
            result = self.service.documents().batchUpdate(
                documentId=document_id,
                body={'requests': requests}
            ).execute()
            
            logger.info(f"テキストを挿入しました: '{text}'")
            logger.info(f"挿入位置: {index}")
            
            return True
            
        except HttpError as error:
            logger.error(f"テキスト挿入エラー: {error}")
            raise
    
    def get_document_info(self, document_id: str) -> Dict[str, Any]:
        """
        ドキュメントの情報を取得
        
        Args:
            document_id (str): ドキュメントID
            
        Returns:
            Dict[str, Any]: ドキュメント情報
            
        Raises:
            HttpError: API呼び出しエラー
        """
        try:
            doc = self.service.documents().get(documentId=document_id).execute()
            
            info = {
                'title': doc.get('title', ''),
                'document_id': document_id,
                'url': f"https://docs.google.com/document/d/{document_id}/edit"
            }
            
            logger.info(f"ドキュメント情報を取得しました: {info['title']}")
            return info
            
        except HttpError as error:
            logger.error(f"ドキュメント情報取得エラー: {error}")
            raise
