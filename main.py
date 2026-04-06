import librosa
import numpy as np

def estimate_chords(file_path, beats_per_bar=4):
    """
    音声ファイルからコード進行を推定し、小節ごとに表示する
    :param file_path: 音声ファイルのパス
    :param beats_per_bar: 1小節あたりの拍数 (4/4なら4, 3/4なら3)
    """
    # 1. 音声ファイルの読み込み
    print(f"--- Analyzing: {file_path} ---")
    try:
        y, sr = librosa.load(file_path)
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    # 2. テンポとビートの検出
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    print(f"Estimated Tempo: {tempo:.2f} BPM")

    # 3. クロマグラムの計算 (CQTを使用)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)

    # 4. ビート同期 (ビートごとの平均的な音成分を抽出)
    beat_chroma = librosa.util.sync(chroma, beat_frames, aggregate=np.median)

    # 5. コード判定用のテンプレート準備
    pitches = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    
    # メジャーとマイナーの簡易テンプレート (1=構成音)
    # Major: Root, +4(3rd), +7(5th) / Minor: Root, +3(minor 3rd), +7(5th)
    major_template = np.array([1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0])
    minor_template = np.array([1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0])

    estimated_chords = []

    for i in range(beat_chroma.shape[1]):
        chroma_vec = beat_chroma[:, i]
        
        best_score = -1
        best_chord = "N.C." # No Chord

        for note_idx in range(12):
            # テンプレートをルート音に合わせて回転させる
            m_pattern = np.roll(major_template, note_idx)
            min_pattern = np.roll(minor_template, note_idx)

            # 相関（似ている度合い）を計算
            m_score = np.dot(chroma_vec, m_pattern)
            min_score = np.dot(chroma_vec, min_pattern)

            if m_score > best_score:
                best_score = m_score
                best_chord = pitches[note_idx]
            if min_score > best_score:
                best_score = min_score
                best_chord = pitches[note_idx] + "m"

        estimated_chords.append(best_chord)

    # 6. 結果の表示
    print(f"\n--- Estimated Chord Progression ({beats_per_bar}/4) ---")
    line = []
    for i, chord in enumerate(estimated_chords):
        line.append(f"{chord:5}")
        
        # 指定した拍数ごとに区切りを入れて表示
        if (i + 1) % beats_per_bar == 0:
            bar_num = int((i + 1) / beats_per_bar)
            print(f"| {' '.join(line)} | Bar {bar_num}")
            line = []

    # 最後の端数がある場合の処理
    if line:
        print(f"| {' '.join(line)}")

if __name__ == "__main__":
    # 使用例
    # target_file = "sample_music.mp3" 
    # estimate_chords(target_file, beats_per_bar=4) # 4/4拍子の場合
    # estimate_chords(target_file, beats_per_bar=3) # 3/4拍子の場合
    pass
