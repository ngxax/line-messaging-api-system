"""
対話型LINEメッセージ送信システム
"""
import os
import sys
from typing import Optional
from line_client import LineMessagingClient, create_text_message, create_sticker_message, create_image_message

class InteractiveLineSender:
    """対話型でLINEメッセージを送信するシステム"""
    
    def __init__(self):
        try:
            self.client = LineMessagingClient()
            self.user_id = os.getenv('LINE_USER_ID', 'YOUR_USER_ID_HERE')
        except ValueError as e:
            print(f"設定エラー: {e}")
            sys.exit(1)
    
    def display_menu(self):
        """メニューを表示"""
        print("\n" + "="*50)
        print("LINE Messaging API 対話型送信システム")
        print("="*50)
        print("1. テキストメッセージを送信")
        print("2. スタンプメッセージを送信")
        print("3. 画像メッセージを送信")
        print("4. 複数メッセージを送信")
        print("5. ユーザープロフィールを取得")
        print("6. 送信先ユーザーIDを変更")
        print("7. 設定を確認")
        print("0. 終了")
        print("="*50)
    
    def get_user_id(self) -> str:
        """ユーザーIDを取得"""
        if self.user_id == 'YOUR_USER_ID_HERE':
            user_id = input("送信先のユーザーIDを入力してください: ").strip()
            if not user_id:
                print("ユーザーIDが入力されていません。")
                return None
            return user_id
        return self.user_id
    
    def send_text_message_interactive(self):
        """テキストメッセージを対話的に送信"""
        print("\n--- テキストメッセージ送信 ---")
        user_id = self.get_user_id()
        if not user_id:
            return
        
        text = input("送信するテキストを入力してください: ").strip()
        if not text:
            print("テキストが入力されていません。")
            return
        
        print(f"送信中... (送信先: {user_id})")
        success = self.client.send_text_message(user_id, text)
        
        if success:
            print("✅ メッセージ送信が完了しました！")
        else:
            print("❌ メッセージ送信に失敗しました。")
    
    def send_sticker_message_interactive(self):
        """スタンプメッセージを対話的に送信"""
        print("\n--- スタンプメッセージ送信 ---")
        user_id = self.get_user_id()
        if not user_id:
            return
        
        try:
            package_id = input("パッケージIDを入力してください: ").strip()
            sticker_id = input("スタンプIDを入力してください: ").strip()
            
            if not package_id or not sticker_id:
                print("パッケージIDまたはスタンプIDが入力されていません。")
                return
            
            print(f"送信中... (送信先: {user_id})")
            success = self.client.send_multiple_messages(
                user_id, 
                [create_sticker_message(package_id, sticker_id)]
            )
            
            if success:
                print("✅ スタンプメッセージ送信が完了しました！")
            else:
                print("❌ スタンプメッセージ送信に失敗しました。")
                
        except ValueError:
            print("❌ 無効なIDが入力されました。")
    
    def send_image_message_interactive(self):
        """画像メッセージを対話的に送信"""
        print("\n--- 画像メッセージ送信 ---")
        user_id = self.get_user_id()
        if not user_id:
            return
        
        original_url = input("画像のURLを入力してください: ").strip()
        preview_url = input("プレビュー画像のURLを入力してください（同じURLでも可）: ").strip()
        
        if not original_url:
            print("画像URLが入力されていません。")
            return
        
        if not preview_url:
            preview_url = original_url
        
        print(f"送信中... (送信先: {user_id})")
        success = self.client.send_multiple_messages(
            user_id,
            [create_image_message(original_url, preview_url)]
        )
        
        if success:
            print("✅ 画像メッセージ送信が完了しました！")
        else:
            print("❌ 画像メッセージ送信に失敗しました。")
    
    def send_multiple_messages_interactive(self):
        """複数メッセージを対話的に送信"""
        print("\n--- 複数メッセージ送信 ---")
        user_id = self.get_user_id()
        if not user_id:
            return
        
        messages = []
        print("送信するメッセージを入力してください（空行で終了）:")
        
        while True:
            text = input(f"メッセージ {len(messages) + 1}: ").strip()
            if not text:
                break
            messages.append(create_text_message(text))
        
        if not messages:
            print("メッセージが入力されていません。")
            return
        
        print(f"送信中... (送信先: {user_id}, メッセージ数: {len(messages)})")
        success = self.client.send_multiple_messages(user_id, messages)
        
        if success:
            print("✅ 複数メッセージ送信が完了しました！")
        else:
            print("❌ 複数メッセージ送信に失敗しました。")
    
    def get_profile_interactive(self):
        """ユーザープロフィールを対話的に取得"""
        print("\n--- ユーザープロフィール取得 ---")
        user_id = self.get_user_id()
        if not user_id:
            return
        
        print(f"プロフィール取得中... (ユーザーID: {user_id})")
        profile = self.client.get_profile(user_id)
        
        if profile:
            print("✅ プロフィール取得成功！")
            print(f"表示名: {profile.get('displayName', 'N/A')}")
            print(f"ユーザーID: {profile.get('userId', 'N/A')}")
            print(f"画像URL: {profile.get('pictureUrl', 'N/A')}")
            print(f"ステータスメッセージ: {profile.get('statusMessage', 'N/A')}")
        else:
            print("❌ プロフィール取得に失敗しました。")
    
    def change_user_id(self):
        """送信先ユーザーIDを変更"""
        print("\n--- 送信先ユーザーID変更 ---")
        new_user_id = input("新しいユーザーIDを入力してください: ").strip()
        
        if not new_user_id:
            print("ユーザーIDが入力されていません。")
            return
        
        self.user_id = new_user_id
        print(f"✅ 送信先ユーザーIDを '{new_user_id}' に変更しました。")
    
    def show_config(self):
        """現在の設定を表示"""
        print("\n--- 現在の設定 ---")
        print(f"送信先ユーザーID: {self.user_id}")
        print(f"チャンネルアクセストークン: {'設定済み' if os.getenv('LINE_CHANNEL_ACCESS_TOKEN') else '未設定'}")
        print(f"チャンネルシークレット: {'設定済み' if os.getenv('LINE_CHANNEL_SECRET') else '未設定'}")
    
    def run(self):
        """メインループを実行"""
        print("LINE Messaging API 対話型送信システムを開始します...")
        
        while True:
            try:
                self.display_menu()
                choice = input("選択してください (0-7): ").strip()
                
                if choice == '0':
                    print("システムを終了します。")
                    break
                elif choice == '1':
                    self.send_text_message_interactive()
                elif choice == '2':
                    self.send_sticker_message_interactive()
                elif choice == '3':
                    self.send_image_message_interactive()
                elif choice == '4':
                    self.send_multiple_messages_interactive()
                elif choice == '5':
                    self.get_profile_interactive()
                elif choice == '6':
                    self.change_user_id()
                elif choice == '7':
                    self.show_config()
                else:
                    print("❌ 無効な選択です。0-7の数字を入力してください。")
                
                input("\nEnterキーを押して続行...")
                
            except KeyboardInterrupt:
                print("\n\nシステムを終了します。")
                break
            except Exception as e:
                print(f"❌ エラーが発生しました: {e}")
                input("Enterキーを押して続行...")

def main():
    """メイン関数"""
    sender = InteractiveLineSender()
    sender.run()

if __name__ == "__main__":
    main()
