import argparse
try:
    import pygame
    HAS_PYGAME = True
except Exception:
    HAS_PYGAME = False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--smoketest', action='store_true')
    parser.add_argument('--city', type=str, default='Mumbai', choices=['NewDelhi','Mumbai','Varanasi','Hyderabad','Chennai','Bangalore','Kolkata','Punjab'])
    args = parser.parse_args()
    if HAS_PYGAME:
        from src.run_pygame import run as run_pg
        run_pg(smoketest=args.smoketest, city=args.city)
    else:
        from src.run_tk import run as run_tk
        run_tk(smoketest=args.smoketest, city=args.city)

if __name__ == '__main__':
    main()
