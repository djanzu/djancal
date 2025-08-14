# Django Calendar (djancal)

Django + Vue3を使用したカレンダーアプリケーションです。

## 機能

- 月別カレンダー表示
- 日付クリックで予定の追加・編集・削除
- 予定の種類（情報・すべきこと）の管理
- 前月・次月への移動

## 技術スタック

- バックエンド: Python 3 + Django + Django REST Framework
- フロントエンド: Vue 3 + Axios
- データベース: SQLite
- 仮想環境: venv

## セットアップ

### バックエンド（Django）

1. 仮想環境を有効化
```bash
source .venv/bin/activate
```

2. 依存関係のインストール
```bash
pip install -r requirements.txt
```

3. データベースのマイグレーション
```bash
python manage.py migrate
```

### フロントエンド（Vue.js）

1. フロントエンドディレクトリに移動
```bash
cd frontend
```

2. 依存関係のインストール
```bash
npm install
```

3. 開発用ビルド
```bash
npm run dev
```

4. 本番用ビルド
```bash
npm run build
```

### 開発サーバーの起動

1. Djangoサーバーを起動
```bash
source .venv/bin/activate
python manage.py runserver
```

2. フロントエンド開発サーバーを起動（別ターミナル）
```bash
cd frontend
npm run dev
```

3. ブラウザでアクセス
   - Django: http://localhost:8000
   - フロントエンド開発: http://localhost:3000

## API エンドポイント

- `GET /api/contents/monthly/?year=2024&month=1` - 指定月のコンテンツ取得
- `POST /api/contents/create_for_date/` - 指定日付のコンテンツ作成
- `GET /api/contents/` - 全コンテンツ取得
- `PUT /api/contents/{id}/` - コンテンツ更新
- `DELETE /api/contents/{id}/` - コンテンツ削除

## モデル

### Content
- `datetime`: 日時
- `naiyou`: 内容（最大300文字）
- `property`: 種類（info: 情報, todo: すべきこと）
