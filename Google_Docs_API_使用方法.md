# Google Docs API 使用方法ガイド

## 概要
このガイドでは、Google Docs APIを使って新しいドキュメントを作成し、テキストを挿入する方法を詳しく説明します。

## 作成されるプログラムの機能
1. **新しいGoogle Docsドキュメントの作成**
2. **ドキュメントIDの取得**
3. **指定したテキスト（"Hello! World!"）の挿入**

## 事前準備

### 1. Google Cloud Console での設定

#### ステップ1: プロジェクトの作成
1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. 新しいプロジェクトを作成するか、既存のプロジェクトを選択
3. プロジェクト名を記録しておく

#### ステップ2: Google Docs API の有効化
1. 左側のメニューから「APIとサービス」→「ライブラリ」を選択
2. 検索ボックスに「Google Docs API」と入力
3. 「Google Docs API」を選択
4. 「有効にする」ボタンをクリック

#### ステップ3: 認証情報の作成
1. 左側のメニューから「APIとサービス」→「認証情報」を選択
2. 「認証情報を作成」→「OAuth 2.0 クライアント ID」を選択
3. アプリケーションの種類で「デスクトップアプリケーション」を選択
4. 名前を入力（例：「Google Docs API クライアント」）
5. 「作成」ボタンをクリック
6. 認証情報をダウンロード（JSONファイル）
7. ダウンロードしたファイルを `credentials.json` としてプロジェクトフォルダに保存

### 2. 必要なライブラリのインストール

```bash
pip install -r requirements.txt
```

## プログラムの構成

### ファイル構成
```
API連携実践課題/
├── src/
│   └── google_docs_client.py    # Google Docs API クライアント
├── google_docs_example.py       # メイン実行ファイル
├── credentials.json             # 認証情報（手動で配置）
├── token.pickle                 # 認証トークン（自動生成）
└── requirements.txt             # 必要なライブラリ
```

### 主要なクラスとメソッド

#### GoogleDocsClient クラス
- `__init__(credentials_file, token_file)`: 初期化と認証
- `create_document(title)`: 新しいドキュメントを作成
- `insert_text(document_id, text, index)`: テキストを挿入
- `get_document_info(document_id)`: ドキュメント情報を取得

## 実行手順

### 1. プログラムの実行
```bash
python google_docs_example.py
```

### 2. 初回実行時の認証
1. プログラムを実行すると、ブラウザが自動で開きます
2. Googleアカウントでログイン
3. アプリケーションの権限を許可
4. 認証完了後、プログラムが続行されます

### 3. 実行結果の確認
プログラムが正常に実行されると、以下の情報が表示されます：
- 作成されたドキュメントのタイトル
- ドキュメントID
- ドキュメントのURL
- 挿入されたテキスト

## プログラムの動作フロー

### ステップ1: 初期化
```python
docs_client = GoogleDocsClient(credentials_file="credentials.json")
```
- 認証情報を読み込み
- Google Docs API サービスを初期化

### ステップ2: ドキュメント作成
```python
document_id = docs_client.create_document(title="Hello World ドキュメント")
```
- 新しいGoogle Docsドキュメントを作成
- ドキュメントIDを取得

### ステップ3: テキスト挿入
```python
docs_client.insert_text(document_id=document_id, text="Hello! World!", index=1)
```
- ドキュメントの先頭にテキストを挿入

### ステップ4: 結果確認
```python
doc_info = docs_client.get_document_info(document_id)
```
- 作成されたドキュメントの情報を取得
- URLを表示

## エラーハンドリング

### よくあるエラーと解決方法

#### 1. FileNotFoundError: credentials.json が見つからない
**原因**: 認証情報ファイルが配置されていない
**解決方法**: Google Cloud Consoleから認証情報をダウンロードして配置

#### 2. HttpError: 403 Forbidden
**原因**: APIが有効化されていない、または権限が不足
**解決方法**: Google Cloud ConsoleでGoogle Docs APIを有効化

#### 3. HttpError: 401 Unauthorized
**原因**: 認証情報が無効
**解決方法**: token.pickleを削除して再認証

## カスタマイズ例

### テキストの変更
```python
# 異なるテキストを挿入
docs_client.insert_text(document_id, "こんにちは！世界！", 1)
```

### 挿入位置の変更
```python
# ドキュメントの末尾に挿入
docs_client.insert_text(document_id, "追加のテキスト", -1)
```

### 複数テキストの挿入
```python
# 複数のテキストを挿入
texts = ["最初のテキスト", "2番目のテキスト", "3番目のテキスト"]
for i, text in enumerate(texts, 1):
    docs_client.insert_text(document_id, text + "\n", i)
```

## セキュリティの注意事項

1. **credentials.json**: 機密情報のため、Gitにコミットしない
2. **token.pickle**: 認証トークンのため、同様に機密情報
3. **.gitignore**: 以下のファイルを除外設定に追加
   ```
   credentials.json
   token.pickle
   *.json
   ```

## トラブルシューティング

### 認証エラーが発生する場合
1. token.pickleファイルを削除
2. プログラムを再実行
3. ブラウザで再認証

### API制限に達した場合
- Google Cloud Consoleでクォータを確認
- 必要に応じて制限を増加

### ネットワークエラーの場合
- インターネット接続を確認
- ファイアウォール設定を確認

## 次のステップ

この基本的なプログラムを拡張して、以下の機能を追加できます：

1. **テキストの書式設定**（太字、斜体、色など）
2. **画像の挿入**
3. **表の作成**
4. **既存ドキュメントの編集**
5. **ドキュメントの共有設定**

## 参考リンク

- [Google Docs API 公式ドキュメント](https://developers.google.com/docs/api)
- [Google Cloud Console](https://console.cloud.google.com/)
- [OAuth 2.0 認証フロー](https://developers.google.com/identity/protocols/oauth2)
