"""Run only the new 400-allocation shelter-loss analysis; preserve the main study.

Usage: python run_shelter_loss.py --node /path/to/node --output-dir /fresh/result/directory
The default output is code/results/shelter_loss; existing results are never overwritten.
"""
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'code'))
runpy.run_path(str(ROOT/'code/shelter_loss.py'), run_name='__main__')
