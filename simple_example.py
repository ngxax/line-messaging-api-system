"""
LINE Messaging API 簡単な使用例
"""
import os
from line_client import LineMessagingClient, create_text_message, create_sticker_message

def main():
    """簡単な使用例"""
    print("LINE Messaging API 簡単な使用例")
    print("=" * 40)
    
    try:
        # クライアントの初期化
        client = LineMessagingClient()
        
        # 送信先のユーザーIDを取得
        user_id = os.getenv('LINE_USER_ID')
        if not user_id or user_id == 'YOUR_USER_ID_HERE':
            user_id = input("送信先のユーザーIDを入力してください: ").strip()
            if not user_id:
                print("ユーザーIDが入力されていません。")
                return
        
        print(f"送信先ユーザーID: {user_id}")
        
        # 1. テキストメッセージを送信
        print("\n1. テキストメッセージを送信中...")
        success = client.send_text_message(user_id, "こんにちは！LINE Messaging APIから送信しています。")
        
        if success:
            print("✅ テキストメッセージ送信成功！")
        else:
            print("❌ テキストメッセージ送信失敗")
        
        # 2. 複数メッセージを送信
        print("\n2. 複数メッセージを送信中...")
        messages = [
            create_text_message("メッセージ1: これは最初のメッセージです"),
            create_text_message("メッセージ2: これは2番目のメッセージです"),
            create_text_message("メッセージ3: これは最後のメッセージです")
        ]
        
        success = client.send_multiple_messages(user_id, messages)
        
        if success:
            print("✅ 複数メッセージ送信成功！")
        else:
            print("❌ 複数メッセージ送信失敗")
        
        # 3. ユーザープロフィールを取得
        print("\n3. ユーザープロフィールを取得中...")
        profile = client.get_profile(user_id)
        
        if profile:
            print("✅ プロフィール取得成功！")
            print(f"表示名: {profile.get('displayName', 'N/A')}")
            print(f"ユーザーID: {profile.get('userId', 'N/A')}")
        else:
            print("❌ プロフィール取得失敗")
        
        print("\n使用例が完了しました！")
        
    except ValueError as e:
        print(f"設定エラー: {e}")
        print("環境変数またはconfig.pyの設定を確認してください。")
    except Exception as e:
        print(f"エラーが発生しました: {e}")

if __name__ == "__main__":
    main()
