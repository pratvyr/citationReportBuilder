"""CLI for Citation Report Builder. Mock/offline by default."""
import argparse
from citation_report_builder import run_demo

def main():
    ap=argparse.ArgumentParser(description="Citation Report Builder")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
