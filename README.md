# Google Docs API 実装プロジェクト

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://python.org)
[![Google API](https://img.shields.io/badge/Google%20API-Docs%20API-green.svg)](https://developers.google.com/docs/api)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 プロジェクト概要

このプロジェクトは、Google Docs APIを使用して新しいドキュメントを作成し、テキストを挿入するPythonプログラムです。初心者でも理解できるよう、ステップごとの詳細な説明と豊富なカスタマイズ例を提供しています。

## ✨ 主な機能

- 🆕 **新規ドキュメント作成** - Google Docsで新しいドキュメントを自動作成
- 🆔 **ドキュメントID取得** - 作成されたドキュメントの一意識別子を取得
- 📝 **テキスト挿入** - 指定したテキストをドキュメントに挿入
- 🔐 **OAuth 2.0認証** - 安全な認証フローでGoogleアカウントにアクセス
- 🛡️ **エラーハンドリング** - 包括的なエラー処理と解決方法の提示
- 📚 **豊富な例** - 複数の実行パターンとカスタマイズ例

## 🚀 クイックスタート

### 1. 事前準備

#### Google Cloud Console での設定
1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. 新しいプロジェクトを作成または選択
3. **Google Docs API** を有効化
4. **OAuth 2.0認証情報** を作成（デスクトップアプリケーション）
5. 認証情報をダウンロードして `credentials.json` として保存

#### 必要なライブラリのインストール
```bash
pip install -r requirements.txt
```

### 2. 実行方法

#### 基本版（推奨）
```bash
python google_docs_example.py
```

#### シンプル版
```bash
python 簡単GoogleDocs作成.py
```

#### カスタマイズ例
```bash
python カスタマイズ例_テキスト変更.py
```

### 3. 初回実行時の認証
1. プログラムを実行するとブラウザが自動で開きます
2. Googleアカウントでログイン
3. アプリケーションの権限を許可
4. 認証完了後、プログラムが続行されます

## 📁 プロジェクト構成

```
GoogleDocs_API/
├── README.md                           # このファイル
├── requirements.txt                    # 必要なライブラリ
├── .gitignore                         # Git除外設定
├── google_docs_client.py              # メインAPIクライアント
├── google_docs_example.py             # 詳細版実行ファイル
├── 簡単GoogleDocs作成.py              # シンプル版実行ファイル
├── カスタマイズ例_テキスト変更.py      # カスタマイズ例集
├── Google_Docs_API_使用方法.md        # 詳細な使用方法ガイド
└── 課題提出_Google_Docs_API実装.md    # 課題提出書
```

## 🔧 使用技術

- **Python 3.x** - メイン言語
- **Google API Python Client** - Google API連携
- **OAuth 2.0** - 認証フロー
- **Google Docs API** - ドキュメント操作

## 📖 詳細な使用方法

詳細な使用方法については、[Google_Docs_API_使用方法.md](Google_Docs_API_使用方法.md) をご参照ください。

## 🎯 使用例

### 基本的な使用例
```python
from google_docs_client import GoogleDocsClient

# クライアント初期化
client = GoogleDocsClient()

# ドキュメント作成
doc_id = client.create_document("テストドキュメント")

# テキスト挿入
client.insert_text(doc_id, "Hello! World!", 1)

# ドキュメント情報取得
info = client.get_document_info(doc_id)
print(f"URL: {info['url']}")
```

### カスタマイズ例
```python
# 日本語テキストの挿入
client.insert_text(doc_id, "こんにちは！世界！", 1)

# 複数行テキストの挿入
multiline_text = """これは複数行のテキストです。
2行目です。
3行目です。"""
client.insert_text(doc_id, multiline_text, -1)

# 複数のテキストを順次挿入
texts = ["第1章", "第2章", "第3章"]
for i, text in enumerate(texts, 1):
    client.insert_text(doc_id, f"{text}\n", i)
```

## 🛡️ セキュリティ

- **機密情報の保護** - `credentials.json` と `token.pickle` は `.gitignore` で除外
- **OAuth 2.0認証** - 安全な認証フロー
- **トークン管理** - 自動的なトークン更新

## 🐛 トラブルシューティング

### よくあるエラーと解決方法

#### `FileNotFoundError: credentials.json が見つからない`
**解決方法:**
1. Google Cloud Consoleで認証情報をダウンロード
2. `credentials.json` としてプロジェクトフォルダに保存

#### `HttpError: 403 Forbidden`
**解決方法:**
1. Google Cloud ConsoleでGoogle Docs APIを有効化
2. 認証情報の権限を確認

#### `HttpError: 401 Unauthorized`
**解決方法:**
1. `token.pickle` ファイルを削除
2. プログラムを再実行して再認証

## 🤝 コントリビューション

このプロジェクトへの貢献を歓迎します！

1. このリポジトリをフォーク
2. フィーチャーブランチを作成 (`git checkout -b feature/AmazingFeature`)
3. 変更をコミット (`git commit -m 'Add some AmazingFeature'`)
4. ブランチにプッシュ (`git push origin feature/AmazingFeature`)
5. プルリクエストを作成

## 📝 ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は [LICENSE](LICENSE) ファイルをご参照ください。

## 👨‍💻 作者

**yamagataai**
- GitHub: [@aiyamagata](https://github.com/aiyamagata)

## 🙏 謝辞

- [Google Docs API](https://developers.google.com/docs/api) - 公式ドキュメント
- [Google API Python Client](https://github.com/googleapis/google-api-python-client) - Python クライアントライブラリ

## 📊 プロジェクト統計

- **実装機能数:** 7個
- **サンプルコード数:** 4種類
- **ドキュメントページ数:** 2ページ
- **対応言語:** 日本語、英語

## 🔮 今後の予定

- [ ] テキストの書式設定機能（太字、斜体、色変更）
- [ ] 画像の挿入機能
- [ ] 表の作成機能
- [ ] 既存ドキュメントの編集機能
- [ ] Webアプリケーション化（Flask/Django）
- [ ] リアルタイム協働編集機能

---

⭐ このプロジェクトが役に立ったら、スターを付けてください！

## 📞 サポート

質問や問題がございましたら、[Issues](https://github.com/aiyamagata/GoogleDocs_API/issues) でお知らせください。
