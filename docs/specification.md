# Clock アプリケーション 仕様書

## 1. 概要

デスクトップ向けのデジタル時計アプリケーション。現在時刻と日付をリアルタイムで表示する。

## 2. 動作環境

| 項目 | 内容 |
|------|------|
| OS | Windows 10 / 11 |
| ランタイム | Python 3.x（EXE版は不要） |
| 依存ライブラリ | tkinter（Python標準） |

## 3. 機能仕様

### 3.1 時刻表示

- 形式: `HH:MM:SS`（24時間表記）
- 更新間隔: 200ミリ秒
- フォント: Consolas 72pt Bold
- 文字色: #e94560（赤）

### 3.2 日付表示

- 形式: `YYYY-MM-DD  曜日（英語）`
- フォント: Consolas 20pt
- 文字色: #0f3460（紺）

### 3.3 ウィンドウ

- タイトル: "Clock"
- 背景色: #1a1a2e（ダークネイビー）
- リサイズ: 可

## 4. ビルド

PyInstaller を使用して単一EXEファイルを生成する。

```
pyinstaller --onefile --windowed --name Clock clock.py
```

- 出力先: `dist/Clock.exe`
- コンソールウィンドウ: 非表示

## 5. ファイル構成

```
my-project/
├── clock.py              # アプリケーション本体
├── docs/
│   └── specification.md  # 本仕様書
└── dist/
    └── Clock.exe         # ビルド済み実行ファイル
```
