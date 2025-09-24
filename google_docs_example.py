"""
Google Docs API 使用例
新しいドキュメントを作成し、テキストを挿入するプログラム
"""

import sys
import os
from pathlib import Path

# プロジェクトのルートディレクトリをPythonパスに追加
project_root = Path(__file__).parent
sys.path.append(str(project_root))

from src.google_docs_client import GoogleDocsClient
import logging

# ログ設定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """
    メイン処理
    1. Google Docs APIクライアントを初期化
    2. 新しいドキュメントを作成
    3. ドキュメントにテキストを挿入
    4. 結果を表示
    """
    try:
        print("=" * 60)
        print("Google Docs API 使用例")
        print("新しいドキュメントを作成し、テキストを挿入します")
        print("=" * 60)
        
        # ステップ1: Google Docs APIクライアントを初期化
        print("\n【ステップ1】Google Docs APIクライアントを初期化中...")
        
        # 認証情報ファイルのパスを設定
        credentials_file = "credentials.json"  # Google Cloud Consoleからダウンロードしたファイル
        
        # クライアントを初期化
        docs_client = GoogleDocsClient(credentials_file=credentials_file)
        print("✅ Google Docs APIクライアントの初期化が完了しました")
        
        # ステップ2: 新しいドキュメントを作成
        print("\n【ステップ2】新しいドキュメントを作成中...")
        
        document_title = "Hello World ドキュメント"
        document_id = docs_client.create_document(title=document_title)
        print(f"✅ 新しいドキュメントを作成しました")
        print(f"   タイトル: {document_title}")
        print(f"   ドキュメントID: {document_id}")
        print(f"   URL: https://docs.google.com/document/d/{document_id}/edit")
        
        # ステップ3: ドキュメントにテキストを挿入
        print("\n【ステップ3】ドキュメントにテキストを挿入中...")
        
        text_to_insert = "こんにちは、世界！"
        success = docs_client.insert_text(
            document_id=document_id,
            text=text_to_insert,
            index=1  # ドキュメントの先頭に挿入
        )
        
        if success:
            print(f"✅ テキストの挿入が完了しました")
            print(f"   挿入したテキスト: '{text_to_insert}'")
        else:
            print("❌ テキストの挿入に失敗しました")
            return
        
        # ステップ4: ドキュメント情報を取得して表示
        print("\n【ステップ4】ドキュメント情報を確認中...")
        
        doc_info = docs_client.get_document_info(document_id)
        print("✅ ドキュメント情報を取得しました")
        print(f"   タイトル: {doc_info['title']}")
        print(f"   ドキュメントID: {doc_info['document_id']}")
        print(f"   URL: {doc_info['url']}")
        
        # 完了メッセージ
        print("\n" + "=" * 60)
        print("🎉 処理が正常に完了しました！")
        print("=" * 60)
        print(f"作成されたドキュメント: {doc_info['url']}")
        print("ブラウザで上記のURLを開いて、作成されたドキュメントを確認してください。")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\n❌ エラー: {e}")
        print("\n【解決方法】")
        print("1. Google Cloud Console (https://console.cloud.google.com/) にアクセス")
        print("2. プロジェクトを作成または選択")
        print("3. 'APIとサービス' > 'ライブラリ' で 'Google Docs API' を有効化")
        print("4. 'APIとサービス' > '認証情報' で '認証情報を作成' > 'OAuth 2.0 クライアント ID'")
        print("5. アプリケーションの種類: 'デスクトップアプリケーション' を選択")
        print("6. 認証情報をダウンロードして 'credentials.json' として保存")
        
    except Exception as e:
        print(f"\n❌ 予期しないエラーが発生しました: {e}")
        logger.error(f"予期しないエラー: {e}", exc_info=True)

def show_usage_guide():
    """
    使用方法ガイドを表示
    """
    print("\n" + "=" * 60)
    print("📖 Google Docs API 使用方法ガイド")
    print("=" * 60)
    print("""
【事前準備】
1. Google Cloud Console でプロジェクトを作成
2. Google Docs API を有効化
3. OAuth 2.0 認証情報を作成
4. credentials.json ファイルをダウンロード

【実行手順】
1. このプログラムを実行: python google_docs_example.py
2. 初回実行時はブラウザで認証が必要
3. 認証完了後、新しいドキュメントが自動作成される

【作成されるファイル】
- token.pickle: 認証トークン（自動生成）
- credentials.json: 認証情報（手動で配置）

【注意事項】
- credentials.json は機密情報のため、Gitにコミットしないでください
- token.pickle も同様に機密情報です
""")

if __name__ == "__main__":
    # 使用方法ガイドを表示
    show_usage_guide()
    
    # ユーザーに実行確認
    response = input("\nプログラムを実行しますか？ (y/N): ").strip().lower()
    
    if response in ['y', 'yes', 'はい']:
        main()
    else:
        print("プログラムの実行をキャンセルしました。")
        print("実行したい場合は、再度このプログラムを起動してください。")
