"""Lokaler Schnitt einer Kameraaufnahme mit vier geprüften Standbildern."""
import argparse
import json
import math
from pathlib import Path
import subprocess


def schnitt(dauer, wechsel):
    punkte = [0, *wechsel, dauer]
    if len(wechsel) != 3 or not math.isfinite(dauer) or not 180 <= dauer <= 300.5:
        raise ValueError('Erwartet eine Aufnahme von 3 bis 5 Minuten und drei Übergänge.')
    if not all(a < b for a, b in zip(punkte, punkte[1:])):
        raise ValueError('Die drei Übergänge müssen innerhalb des Films liegen und aufeinander folgen.')
    return [b-a for a, b in zip(punkte, punkte[1:])]


def render(kamera, bilder, ausgabe, wechsel):
    if ausgabe.suffix.lower() != '.mp4' or ausgabe.exists() or ausgabe.is_symlink():
        raise ValueError('Freien MP4-Dateinamen wählen.')
    if any(p.is_symlink() or not p.is_file() for p in [kamera, *bilder]):
        raise ValueError('Nur reguläre lokale Dateien verwenden.')
    if kamera.suffix.lower() not in {'.mov', '.mp4'} or any(p.suffix.lower() != '.png' for p in bilder):
        raise ValueError('MOV oder MP4 und vier PNG-Dateien erforderlich.')
    eingang = ['-protocol_whitelist', 'file', '-f', 'mov', '-i', str(kamera.resolve())]
    info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-of', 'json', '-show_entries', 'format=duration:stream=codec_type', *eingang]))
    if not {'video', 'audio'} <= {s['codec_type'] for s in info['streams']}:
        raise ValueError('Kamera und Tonspur erforderlich.')
    dauer = float(info['format']['duration'])
    zeiten = schnitt(dauer, wechsel)
    befehl = ['ffmpeg', '-v', 'error', '-nostdin', '-n', *eingang]
    filterteile = []
    for i, (bild, zeit) in enumerate(zip(bilder, zeiten), 1):
        befehl += ['-protocol_whitelist', 'file', '-f', 'image2', '-pattern_type', 'none', '-loop', '1', '-framerate', '25', '-t', str(zeit), '-i', str(bild.resolve())]
        filterteile.append(f'[{i}:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:white,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[b{i}]')
    filterteile += ['[b1][b2][b3][b4]concat=n=4:v=1:a=0[bg]',
                   '[0:v]scale=300:190:force_original_aspect_ratio=decrease,setsar=1,setpts=PTS-STARTPTS[cam]',
                   '[bg][cam]overlay=20:H-h-20:eof_action=repeat[out]']
    befehl += ['-filter_complex', ';'.join(filterteile), '-map', '[out]', '-map', '0:a:0', '-map_metadata', '-1', '-map_chapters', '-1', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-movflags', '+faststart', '-t', str(dauer), str(ausgabe.absolute())]
    subprocess.run(befehl, check=True)
    print('Lokal gerendert. Bild, Ton und alle Übergänge noch prüfen.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kamera', type=Path)
    parser.add_argument('bilder', nargs=4, type=Path)
    parser.add_argument('ausgabe', type=Path)
    parser.add_argument('--wechsel', type=float, nargs=3, required=True)
    try:
        render(**vars(parser.parse_args()))
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as fehler:
        parser.error(f'Keine bestätigte Ausgabe. Teildatei nicht verwenden: {fehler}')
