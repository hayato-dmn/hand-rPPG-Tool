# hand-rPPG-Tool

## 概要
hand-rPPG-Toolは、カメラからの映像を取得し、リモート光脈波測定（rPPG）信号を抽出・処理するためのツールです。このプロジェクトは、リアルタイムでの生体信号の取得と分析を目的としています。

## 機能
- カメラからの映像キャプチャ
- rPPG信号の抽出と処理
- 取得した映像と信号の可視化

## 必要条件
- Python 3.x
- 必要なパッケージは`requirements.txt`に記載されています。

## インストール
1. リポジトリをクローンします。
   ```bash
   git clone <repository-url>
   ```
2. 必要なパッケージをインストールします。
   ```bash
   pip install -r requirements.txt
   ```

## 使用方法
`src/main.py`を実行することで、アプリケーションを起動できます。
```bash
python src/main.py
```

## テスト
テストは`tests`ディレクトリ内にあります。ユニットテストを実行するには、以下のコマンドを使用します。
```bash
pytest tests/
```

## ライセンス
このプロジェクトはMITライセンスの下で提供されています。