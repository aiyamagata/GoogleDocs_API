"""
カスタマイズ例: テキストの変更
異なるテキストを挿入する例
"""

import sys
import os
from pathlib import Path

# プロジェクトのルートディレクトリをPythonパスに追加
project_root = Path(__file__).parent
sys.path.append(str(project_root))

from src.google_docs_client import GoogleDocsClient

def custom_text_example():
    """
    カスタマイズ例: 異なるテキストを挿入
    """
    print("🎨 カスタマイズ例: テキストの変更")
    print("=" * 50)
    
    try:
        # クライアント初期化
        client = GoogleDocsClient()
        
        # ドキュメント作成
        doc_id = client.create_document("カスタマイズ例ドキュメント")
        print(f"✅ ドキュメント作成完了！ID: {doc_id}")
        
        # カスタマイズ例1: 日本語テキスト
        print("\n📝 カスタマイズ例1: 日本語テキストを挿入")
        client.insert_text(doc_id, "こんにちは！世界！", 1)
        print("✅ 日本語テキストを挿入しました")
        
        # カスタマイズ例2: 複数行テキスト
        print("\n📝 カスタマイズ例2: 複数行テキストを挿入")
        multiline_text = """これは複数行のテキストです。
2行目です。
3行目です。"""
        client.insert_text(doc_id, multiline_text, -1)  # 末尾に挿入
        print("✅ 複数行テキストを挿入しました")
        
        # カスタマイズ例3: 特殊文字
        print("\n📝 カスタマイズ例3: 特殊文字を挿入")
        special_text = "🎉 絵文字と特殊文字: @#$%^&*()_+ 1234567890"
        client.insert_text(doc_id, "\n" + special_text, -1)
        print("✅ 特殊文字を挿入しました")
        
        # URL表示
        url = f"https://docs.google.com/document/d/{doc_id}/edit"
        print(f"\n📄 ドキュメントURL: {url}")
        print("ブラウザでURLを開いて、挿入されたテキストを確認してください。")
        
        return doc_id, url
        
    except Exception as e:
        print(f"❌ エラー: {e}")
        return None, None

def position_example():
    """
    カスタマイズ例: 挿入位置の変更
    """
    print("\n🎯 カスタマイズ例: 挿入位置の変更")
    print("=" * 50)
    
    try:
        # クライアント初期化
        client = GoogleDocsClient()
        
        # ドキュメント作成
        doc_id = client.create_document("挿入位置例ドキュメント")
        print(f"✅ ドキュメント作成完了！ID: {doc_id}")
        
        # 位置1: ドキュメントの先頭
        client.insert_text(doc_id, "1. これは先頭のテキストです。\n", 1)
        print("✅ 先頭にテキストを挿入")
        
        # 位置2: 中間
        client.insert_text(doc_id, "2. これは中間のテキストです。\n", 2)
        print("✅ 中間にテキストを挿入")
        
        # 位置3: 末尾（-1を使用）
        client.insert_text(doc_id, "3. これは末尾のテキストです。\n", -1)
        print("✅ 末尾にテキストを挿入")
        
        # URL表示
        url = f"https://docs.google.com/document/d/{doc_id}/edit"
        print(f"\n📄 ドキュメントURL: {url}")
        
        return doc_id, url
        
    except Exception as e:
        print(f"❌ エラー: {e}")
        return None, None

def multiple_texts_example():
    """
    カスタマイズ例: 複数テキストの挿入
    """
    print("\n📚 カスタマイズ例: 複数テキストの挿入")
    print("=" * 50)
    
    try:
        # クライアント初期化
        client = GoogleDocsClient()
        
        # ドキュメント作成
        doc_id = client.create_document("複数テキスト例ドキュメント")
        print(f"✅ ドキュメント作成完了！ID: {doc_id}")
        
        # 複数のテキストを挿入
        texts = [
            "📖 第1章: はじめに\n",
            "📖 第2章: 基本的な使い方\n",
            "📖 第3章: 応用編\n",
            "📖 第4章: まとめ\n"
        ]
        
        for i, text in enumerate(texts, 1):
            client.insert_text(doc_id, text, i)
            print(f"✅ 第{i}章を挿入しました")
        
        # URL表示
        url = f"https://docs.google.com/document/d/{doc_id}/edit"
        print(f"\n📄 ドキュメントURL: {url}")
        
        return doc_id, url
        
    except Exception as e:
        print(f"❌ エラー: {e}")
        return None, None

if __name__ == "__main__":
    print("🚀 Google Docs API カスタマイズ例を実行します")
    print("=" * 60)
    
    # ユーザーに実行する例を選択してもらう
    print("\n実行したいカスタマイズ例を選択してください:")
    print("1. テキストの変更")
    print("2. 挿入位置の変更")
    print("3. 複数テキストの挿入")
    print("4. すべて実行")
    
    choice = input("\n選択 (1-4): ").strip()
    
    if choice == "1":
        custom_text_example()
    elif choice == "2":
        position_example()
    elif choice == "3":
        multiple_texts_example()
    elif choice == "4":
        print("すべてのカスタマイズ例を実行します...")
        custom_text_example()
        position_example()
        multiple_texts_example()
    else:
        print("無効な選択です。1-4の数字を入力してください。")
    
    print("\n🎉 カスタマイズ例の実行が完了しました！")
