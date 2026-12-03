"""Prepare a development profile and coordinate local searches."""

import argparse
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def prepare():
    config = ROOT / 'config.json'
    if not config.exists():
        shutil.copy2(ROOT / 'config.example.json', config)
    references = ROOT / 'references.json'
    if not references.exists():
        references.write_text('[]\n', encoding='utf-8')
    (ROOT / 'data').mkdir(exist_ok=True)


def run_locked(base, notify=print):
    from engine import run

    # The operating system releases this lock if the process exits unexpectedly.
    lock = Path(base) / 'data/consulta.lock'
    lock.parent.mkdir(exist_ok=True)
    with lock.open('a+b') as handle:
        handle.seek(0)
        handle.write(b'0')
        handle.flush()
        handle.seek(0)
        try:
            if os.name == 'nt':
                import msvcrt

                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError('Outra consulta já está em execução.') from exc
        try:
            return run(base, notify)
        finally:
            if os.name == 'nt':
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle, fcntl.LOCK_UN)


def main():
    parser = argparse.ArgumentParser(description='Radar de Leilões — ambiente de desenvolvimento')
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--prepare', action='store_true', help='Criar configuração vazia sem abrir o programa')
    modes.add_argument('--once', action='store_true', help='Executar uma consulta')
    modes.add_argument('--export', action='store_true', help='Exportar os dados locais')
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    prepare()
    os.environ['RADAR_PORTABLE_EXCEL'] = '1'
    if args.prepare:
        return
    if args.once:
        run_locked(ROOT)
        return

    from engine import export

    if args.export:
        export(ROOT)
    else:
        from friendly_ui import launch

        if not (ROOT / 'exports/Radar-de-Leiloes.xlsx').exists():
            export(ROOT)
        launch(ROOT, open_browser=not args.no_browser)
