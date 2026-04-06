## Audio_Chord_Estimator
音声ファイル（WAVやMP3）を読み込み、テンポ解析とビート同期クロマグラムを用いて、コード進行を推定するPythonツールです。

## 概要
このプロジェクトは、Librosaライブラリを使用して楽曲のコード進行を自動推定します。

4/4拍子だけでなく、3/4拍子などの異なる拍子にも対応しており、小節ごとのコード進行をコンソールに分かりやすく表示します。

## 主な機能
テンポ・ビート検出: 曲のテンポ（BPM）と拍のタイミングを自動で解析します。

コード推定: 各拍の音響成分を分析し、メジャー（長三和音）およびマイナー（短三和音）を判定します。

柔軟な拍子設定: 4/4拍子、3/4拍子など、楽曲に合わせて小節の区切りを変更可能です。

視覚的な出力: DAWや楽譜のように小節ごとの進行を表示します。

必要条件

実行には以下のライブラリが必要です。

Python 3.8+

librosa

numpy

インストール

bash


pip install librosa numpy

※ MP3ファイルの読み込みには、バックエンドとして ffmpeg のインストールが必要な場合があります。


## 使い方
estimate_chords 関数の引数に解析したいファイルのパスと、1小節あたりの拍数を指定してください。


python

from chord_estimator import estimate_chords

# 4/4拍子の曲を解析する場合
estimate_chords("path/to/your/music.wav", beats_per_bar=4)

# 3/4拍子の曲を解析する場合
estimate_chords("path/to/your/music.wav", beats_per_bar=3)
出力例
実行すると、以下のようにコンソールに出力されます。

text


--- Analyzing: sample_music.mp3 ---
Estimated Tempo: 120.00 BPM

--- Estimated Chord Progression (4/4) ---
| C     G     Am    F     | Bar 1
| C     G     F     G     | Bar 2
| Am    Em    F     C     | Bar 3
仕組み
Constant-Q変換 (CQT) を用いて、音声を12半音のエネルギー（クロマグラム）に変換します。
ビート同期 (Beat Synchronous) により、1拍ごとの平均的な響きを抽出します。
事前に定義した コードテンプレート（メジャー/マイナー） との相関を計算し、最も近いコードを特定します。
ライセンス
MIT License
