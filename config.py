"""
LINE Messaging API設定ファイル
"""
import os
from typing import Optional

class LineConfig:
    """LINE Messaging APIの設定を管理するクラス"""
    
    def __init__(self):
        # 環境変数から設定を読み込み
        self.channel_access_token: Optional[str] = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
        self.channel_secret: Optional[str] = os.getenv('LINE_CHANNEL_SECRET')
        self.user_id: Optional[str] = os.getenv('LINE_USER_ID')
        
        # Channel ID（公開情報）
        self.channel_id = os.getenv('LINE_CHANNEL_ID', 'YOUR_CHANNEL_ID_HERE')
        
        # 設定ファイルが存在しない場合のデフォルト値
        if not self.channel_access_token:
            self.channel_access_token = "YOUR_CHANNEL_ACCESS_TOKEN_HERE"
        if not self.channel_secret:
            self.channel_secret = "YOUR_CHANNEL_SECRET_HERE"
        if not self.user_id:
            self.user_id = "YOUR_USER_ID_HERE"
    
    def validate(self) -> bool:
        """設定が正しく設定されているかチェック"""
        required_fields = [
            self.channel_access_token,
            self.channel_secret,
            self.user_id
        ]
        
        # デフォルト値が残っている場合は設定が不完全
        if any(field in ["YOUR_CHANNEL_ACCESS_TOKEN_HERE", "YOUR_CHANNEL_SECRET_HERE", "YOUR_USER_ID_HERE", "YOUR_CHANNEL_ID_HERE"] 
               for field in required_fields + [self.channel_id]):
            return False
            
        return all(field for field in required_fields)
    
    def get_headers(self) -> dict:
        """APIリクエスト用のヘッダーを取得"""
        return {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.channel_access_token}'
        }

# 設定インスタンス
config = LineConfig()
