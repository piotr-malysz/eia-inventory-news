from __future__ import annotations

import argparse
from pathlib import Path

from . import data, report


def main(argv=None):
    ap = argparse.ArgumentParser(prog="eianews", description="What the weekly EIA inventory reports say about energy futures prices.")
    ap.add_argument("--prices", default=str(data.PRICE_PATH))
    ap.add_argument("--eia", default=str(data.EIA_DIR))
    ap.add_argument("--out", default="results")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("download", help="download the pinned futures prices (EIA data ship with the repository)")
    run = sub.add_parser("run", help="nowcasts, event study, release-day returns, predictability, figures")
    run.add_argument("--cost-bp", type=float, default=2.0, help="cost per side of the release-day strategy")
    run.add_argument("--end", default=None, help="last date of the price sample")
    args = ap.parse_args(argv)
    if args.command == "download":
        print(data.download_prices(Path(args.prices)))
        return
    eia = data.load_eia(Path(args.eia))
    returns = data.load_returns(data.download_prices(Path(args.prices)), Path(args.eia))
    report.run(eia, returns, Path(args.out), cost_bp=args.cost_bp, end=args.end)
    print(f"results written to {args.out}")


if __name__ == "__main__":
    main()
