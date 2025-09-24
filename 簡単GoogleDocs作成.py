"""
簡単Google Docs作成スクリプト
最小限のコードでGoogle Docsを作成し、テキストを挿入
"""

import sys
import os
from pathlib import Path

# プロジェクトのルートディレクトリをPythonパスに追加
project_root = Path(__file__).parent
sys.path.append(str(project_root))

from src.google_docs_client import GoogleDocsClient

def simple_create_doc():
    """
    シンプルなGoogle Docs作成
    """
    print("🚀 Google Docs作成を開始します...")
    
    try:
        # クライアント初期化
        client = GoogleDocsClient()
        
        # ドキュメント作成
        doc_id = client.create_document("Hello World ドキュメント")
        print(f"✅ ドキュメント作成完了！ID: {doc_id}")
        
        # テキスト挿入
        client.insert_text(doc_id, "Hello! World!")
        print("✅ テキスト挿入完了！")
        
        # URL表示
        url = f"https://docs.google.com/document/d/{doc_id}/edit"
        print(f"📄 ドキュメントURL: {url}")
        
        return doc_id, url
        
    except Exception as e:
        print(f"❌ エラー: {e}")
        return None, None

if __name__ == "__main__":
    doc_id, url = simple_create_doc()
    
    if doc_id:
        print("\n🎉 成功！ブラウザでドキュメントを確認してください。")
        print(f"URL: {url}")
    else:
        print("\n💡 解決方法:")
        print("1. credentials.jsonファイルを配置してください")
        print("2. Google Cloud ConsoleでGoogle Docs APIを有効化してください")
