# Clock

デスクトップ向けデジタル時計アプリケーション。

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## 機能

- 現在時刻をリアルタイム表示（24時間表記）
- 日付・曜日の表示
- ダークテーマUI

## スクリーンショット

```
┌──────────────────────────┐
│                          │
│       22:04:35           │
│    2026-03-13  Friday    │
│                          │
└──────────────────────────┘
```

## 実行方法

### Python から実行

```bash
python clock.py
```

### EXE をビルドして実行

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name Clock clock.py
dist/Clock.exe
```

## 動作環境

| 項目 | 内容 |
|------|------|
| OS | Windows 10 / 11 |
| Python | 3.x（EXE版は不要） |
| 依存ライブラリ | tkinter（Python標準） |
