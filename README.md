# Flet A タグジェネレーター 環境構築手順

## 必要なもの

- Python 3.8 以上（推奨: 最新版）
- pip

## セットアップ手順

1. **リポジトリをクローンまたはダウンロード**

   ```
   git clone <このリポジトリのURL>
   cd html_tool/flet
   ```

2. **仮想環境の作成**

   ```
   # 仮想環境名はお好きなのを設定してください。
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **依存パッケージのインストール**

   ```
   pip install -r requirements.txt
   ```

4. **アプリの起動**

   通常起動:

   ```
   flet run main.py
   ```

   ホットリロード付き起動:

   ```
   flet run -d main.py
   ```

   または

   ```
   python main.py
   ```

## 補足

- Mac の場合、`source venv/bin/activate` で仮想環境を有効化します。
- Windows の場合は `venv\Scripts\activate` を使用してください。
