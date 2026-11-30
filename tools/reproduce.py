"""Mechanical notebook reproduction, not a replacement model implementation.

The notebook stays unchanged. The live Colab-only HTML invocation is skipped;
Python dashboard definitions and verification cells are still executed.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='runs/reproduced',
                        help='New output directory, relative to the current directory')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    work = Path(args.output).resolve()
    work.mkdir(parents=True, exist_ok=False)
    shutil.copy2(root / '01_Data/BioAge_Final_399.csv', work / 'BioAge_Final_399.csv')
    notebook = json.loads((root / '02_Notebook/BioAge_DS170_Final.ipynb').read_text(encoding='utf-8'))
    os.environ['MPLBACKEND'] = 'Agg'
    from IPython.core.interactiveshell import InteractiveShell
    from IPython import display as idisplay
    import matplotlib.pyplot as plt
    os.chdir(work)
    idisplay.display = lambda *args, **kwargs: None
    plt.show = lambda *args, **kwargs: None
    shell = InteractiveShell.instance()
    shell.user_ns['display'] = idisplay.display
    for i, cell in enumerate(notebook['cells']):
        if cell['cell_type'] != 'code':
            continue
        source = ''.join(cell['source'])
        if cell.get('metadata', {}).get('id') == 'bioage_visual_dashboard':
            invocation = 'show_bioage_dashboard()'
            assert source.rstrip().endswith(invocation), 'Dashboard source changed; inspect before running.'
            source = source.rstrip()[:-len(invocation)]
        print(f'RUN_CELL {i}', flush=True)
        start = time.monotonic()
        result = shell.run_cell(source, store_history=False)
        if result.error_before_exec or result.error_in_exec:
            raise SystemExit(f'Cell {i} failed. Inspect the traceback above.')
        plt.close('all')
        print(f'DONE_CELL {i} {time.monotonic() - start:.2f}', flush=True)
    print(f'FINISHED. Generated outputs: {work}', flush=True)


if __name__ == '__main__':
    main()
