# LINE Messaging API 対話型送信システム

LINE Messaging APIを使用して、指定した相手にメッセージを送信するPythonシステムです。対話型インターフェースで簡単にメッセージを送信できます。

## 🔒 セキュリティ対応

このプロジェクトは以下のセキュリティ対策を実装しています：

- ✅ 機密情報の環境変数化
- ✅ .gitignoreによる機密ファイルの除外
- ✅ ハードコードされた認証情報の排除
- ✅ 包括的なセキュリティ設定

## 機能

- 📝 テキストメッセージの送信
- 🎭 スタンプメッセージの送信
- 🖼️ 画像メッセージの送信
- 📦 複数メッセージの一括送信
- 👤 ユーザープロフィールの取得
- 🔧 送信先ユーザーIDの変更
- ⚙️ 設定の確認

## 必要な準備

### 1. LINE Developers Consoleでの設定

1. [LINE Developers Console](https://developers.line.biz/)にアクセス
2. 新しいプロバイダーを作成（初回のみ）
3. 新しいチャンネルを作成
4. チャンネルタイプで「Messaging API」を選択
5. チャンネル基本設定で以下を取得：
   - チャンネルアクセストークン
   - チャンネルシークレット

### 2. ユーザーIDの取得

送信先のユーザーIDを取得する方法：

1. **Webhookを使用する方法（推奨）**
   - Webhook URLを設定
   - ユーザーがボットにメッセージを送信
   - WebhookでユーザーIDを取得

2. **QRコードを使用する方法**
   - チャンネル設定でQRコードを生成
   - ユーザーにQRコードをスキャンしてもらう
   - 友達追加時にユーザーIDを取得

## 🚀 セットアップ手順

### 1. リポジトリのクローン

```bash
git clone https://github.com/your-username/line-messaging-system.git
cd line-messaging-system
```

### 2. 仮想環境の作成（推奨）

```bash
# Python仮想環境を作成
python -m venv venv

# 仮想環境をアクティベート
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 4. 環境変数の設定

**⚠️ 重要: 機密情報は絶対にコードに直接書かないでください**

```bash
# 環境変数テンプレートをコピー
cp env.example .env
```

`.env`ファイルを編集して、実際の値を設定：

```env
# LINE Messaging API設定
LINE_CHANNEL_ACCESS_TOKEN=実際のチャンネルアクセストークン
LINE_CHANNEL_SECRET=実際のチャンネルシークレット
LINE_CHANNEL_ID=実際のチャンネルID
LINE_USER_ID=送信先のユーザーID（オプション）

# その他の設定
DEBUG=False
LOG_LEVEL=INFO
```

### 5. セキュリティ確認

```bash
# 設定が正しく読み込まれているか確認
python -c "from config import config; print('設定有効:', config.validate())"
```

## 使用方法

### 対話型システムの実行

```bash
python interactive_sender.py
```

### プログラムから直接使用

```python
from line_client import LineMessagingClient

# クライアントの初期化
client = LineMessagingClient()

# テキストメッセージを送信
success = client.send_text_message("ユーザーID", "こんにちは！")

# 複数メッセージを送信
from line_client import create_text_message, create_sticker_message

messages = [
    create_text_message("メッセージ1"),
    create_text_message("メッセージ2"),
    create_sticker_message("パッケージID", "スタンプID")
]

success = client.send_multiple_messages("ユーザーID", messages)
```

## ファイル構成

```
line_messaging_system/
├── config.py              # 設定管理
├── line_client.py         # LINE Messaging APIクライアント
├── interactive_sender.py  # 対話型送信システム
├── requirements.txt       # 依存関係
├── env.example           # 環境変数テンプレート
└── README.md             # このファイル
```

## APIリファレンス

### LineMessagingClient

#### メソッド

- `send_text_message(user_id, text)` - テキストメッセージを送信
- `send_flex_message(user_id, alt_text, contents)` - Flexメッセージを送信
- `send_template_message(user_id, alt_text, template)` - テンプレートメッセージを送信
- `send_multiple_messages(user_id, messages)` - 複数メッセージを送信
- `get_profile(user_id)` - ユーザープロフィールを取得

#### ヘルパー関数

- `create_text_message(text)` - テキストメッセージオブジェクトを作成
- `create_sticker_message(package_id, sticker_id)` - スタンプメッセージオブジェクトを作成
- `create_image_message(original_url, preview_url)` - 画像メッセージオブジェクトを作成

## トラブルシューティング

### よくあるエラー

1. **設定エラー**
   - 環境変数が正しく設定されているか確認
   - チャンネルアクセストークンが有効か確認

2. **送信エラー**
   - ユーザーIDが正しいか確認
   - ユーザーがボットを友達追加しているか確認
   - メッセージの形式が正しいか確認

3. **認証エラー**
   - チャンネルアクセストークンの権限を確認
   - トークンの有効期限を確認

### ログの確認

エラーが発生した場合は、コンソールに表示されるエラーメッセージを確認してください。

## ⚠️ セキュリティ注意事項

### 機密情報の管理
- **絶対に**APIキー、トークン、パスワードをコードに直接書かないでください
- `.env`ファイルは`.gitignore`に含まれていますが、誤ってコミットしないよう注意してください
- 本番環境では環境変数を使用してください

### 推奨事項
- 定期的にAPIトークンを更新してください
- 不要な権限は付与しないでください
- ログに機密情報が出力されないよう注意してください

## 注意事項

- LINE Messaging APIには送信制限があります
- ユーザーがボットを友達追加していない場合、メッセージを送信できません
- 画像URLはHTTPSである必要があります
- スタンプのパッケージIDとスタンプIDは有効なものを使用してください

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。

## サポート

問題が発生した場合は、以下を確認してください：

1. LINE Developers Consoleの設定
2. 環境変数の設定
3. ネットワーク接続
4. APIの制限事項

詳細な情報は[LINE Messaging API公式ドキュメント](https://developers.line.biz/ja/reference/messaging-api/)を参照してください。
